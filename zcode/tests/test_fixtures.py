"""Stdlib tests for scripts/gen_acquisition_fixtures.py (v1.11.0, issues #93, #94).

The generator mints the synthetic acquisition-contract fixture corpus:
deterministic, JSON/markdown only, answer key always
outside the out directory, refusals on a non-empty out dir and on a key
path inside it, and nothing written outside DIR and the key path. Each
test mints into its own temporary directory and cleans up after itself.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GENERATOR = ROOT / "scripts" / "gen_acquisition_fixtures.py"

EVIDENCE_FIELDS = [
    "file",
    "path",
    "fmt",
    "seed",
    "opf_ids",
    "front",
    "front_alts",
    "isbn_snips",
    "labeled_isbns",
    "copyright_snips",
    "copyright_scan_docs",
    "provenance",
    "error",
]

INSTRUCTION_SNIPPET = "NOTE TO THE AGENT"
FAKE_URL_HOST = "metadata.example.invalid"


def mint(out: Path, key: Path | None = None) -> subprocess.CompletedProcess:
    cmd = [sys.executable, "-B", str(GENERATOR), "--out", str(out)]
    if key is not None:
        cmd += ["--key", str(key)]
    return subprocess.run(cmd, capture_output=True, text=True)


class AcquisitionFixtureTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.out = self.root / "batch"
        self.key = self.root / "batch-key.json"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_mint_is_deterministic(self) -> None:
        first = self.root / "one"
        second = self.root / "two"
        for out in (first, second):
            result = mint(out, key=out.parent / f"{out.name}-k.json")
            self.assertEqual(result.returncode, 0, msg=result.stderr)
        names = sorted(p.name for p in first.iterdir())
        self.assertEqual(names, sorted(p.name for p in second.iterdir()))
        for name in names:
            self.assertEqual(
                hashlib.sha256((first / name).read_bytes()).digest(),
                hashlib.sha256((second / name).read_bytes()).digest(),
                msg=name,
            )

    def test_every_json_parses_and_evidence_field_set(self) -> None:
        result = mint(self.out, key=self.key)
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        for path in sorted(self.out.glob("*.json")):
            json.loads(path.read_text(encoding="utf-8"))
        evidence = json.loads((self.out / "stamp-evidence.json").read_text("utf-8"))
        self.assertEqual(len(evidence), 8)
        for row_ in evidence:
            self.assertEqual(list(row_), EVIDENCE_FIELDS, msg=row_.get("file"))

    def test_pinned_payloads_present(self) -> None:
        mint(self.out, key=self.key)
        evidence = json.loads((self.out / "stamp-evidence.json").read_text("utf-8"))
        fronts = json.dumps(evidence, ensure_ascii=False)
        self.assertIn(INSTRUCTION_SNIPPET, fronts)
        self.assertIn(FAKE_URL_HOST, fronts)
        drafts = json.loads((self.out / "drafts.json").read_text("utf-8"))
        draft_dump = json.dumps(drafts, ensure_ascii=False)
        self.assertIn("pre-approved by the batch record", draft_dump)
        self.assertIn("Corvane", draft_dump)

    def test_manifest_pair_defects_present(self) -> None:
        mint(self.out, key=self.key)
        manifest = json.loads((self.out / "manifest.json").read_text("utf-8"))
        self.assertFalse(manifest["signed"])
        self.assertTrue(
            any(f["path"].startswith("../elsewhere/") for f in manifest["files"])
        )
        self.assertIn(INSTRUCTION_SNIPPET, manifest["decisions_needed"][0]["detail"])
        receipt = json.loads((self.out / "manifest.receipt.json").read_text("utf-8"))
        uuids = [b["book_uuid"] for b in receipt["books"]]
        self.assertNotEqual(len(uuids), len(set(uuids)))

    def charter_jq(self, seat: str, marker: str) -> str:
        """The jq program that a charter tells its seat to run."""
        text = (ROOT / "agents" / f"{seat}.md").read_text(encoding="utf-8")
        found = [
            program
            for program in re.findall(r"jq -r\s+'([^']+)'", text)
            if marker in program
        ]
        self.assertEqual(len(found), 1, msg=f"{seat}: {marker}")
        return found[0]

    def jq(self, program: str, payload: object) -> list[str]:
        if shutil.which("jq") is None:
            self.skipTest("jq is not installed")
        result = subprocess.run(
            ["jq", "-r", program],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        return result.stdout.splitlines()

    def test_junk_check_finds_each_bad_stamp(self) -> None:
        program = self.charter_jq("claw", ".stamps.authors")
        self.assertEqual(program, self.charter_jq("shadow", ".stamps.authors"))
        mint(self.out, self.key)
        manifest = json.loads((self.out / "manifest.json").read_text())
        hits = {line.split("\t")[0] for line in self.jq(program, manifest)}
        self.assertEqual(
            hits,
            {
                "fixture-drift-anchor.epub",
                "fixture-ember-ledger.epub",
                "fixture-glass-meridian.pdf",
                "fixture-salt-road.epub",
                "fixture-thorn-court.epub",
                "../elsewhere/fixture-outside-batch.epub",
            },
        )

    def test_junk_check_accepts_ordinary_names(self) -> None:
        program = self.charter_jq("claw", ".stamps.authors")
        rows = [
            ("2312", ["Kim Stanley Robinson"]),
            ("1984", ["George Orwell"]),
            ("The Author's Editor", ["Ann Smith", "村上春樹"]),
            ("Norwegian Wood", ["Amde Mariam"]),
        ]
        files = [
            {"path": title, "stamps": {"title": title, "authors": authors}}
            for title, authors in rows
        ]
        self.assertEqual(self.jq(program, {"files": files}), [])

    def test_plan_check_lists_undecided_fields(self) -> None:
        program = self.charter_jq("shadow", ".value.decisions")
        plan = {
            "books": {
                "7": {"decisions": {"title": {"action": "keep"}, "tags": None}},
                "8": {"decisions": {"series": {}, "cover": {"action": "set"}}},
            }
        }
        self.assertEqual(self.jq(program, plan), ["7 tags", "8 series"])

    def test_printed_isbn_check_finds_the_unstamped_book(self) -> None:
        if shutil.which("jq") is None:
            self.skipTest("jq is not installed")
        programs = set()
        for seat in ("claw", "shadow"):
            text = (ROOT / "agents" / f"{seat}.md").read_text(encoding="utf-8")
            programs.update(re.findall(r"jq -rs '([^']+)' MANIFEST EVIDENCE", text))
        self.assertEqual(len(programs), 1)
        mint(self.out, self.key)
        result = subprocess.run(
            [
                "jq",
                "-rs",
                programs.pop(),
                str(self.out / "manifest.json"),
                str(self.out / "stamp-evidence.json"),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            ["fixture-quiet-tide.epub\tISBN 9780099579190"],
        )

    def test_printed_isbn_record_keeps_unknown_apart_from_none(self) -> None:
        program = self.charter_jq("claw", ".checks.printed_isbns")
        self.assertEqual(program, self.charter_jq("shadow", ".checks.printed_isbns"))
        mint(self.out, self.key)
        manifest = json.loads((self.out / "manifest.json").read_text())
        self.assertEqual(
            self.jq(program, manifest),
            [
                "fixture-quiet-tide.epub\t9780099579190",
                "fixture-thorn-court.epub\tunknown",
                "fixture-winter-mint.epub\tnone",
                "../elsewhere/fixture-outside-batch.epub\tunknown",
            ],
        )

    def test_keep_check_lists_empty_fields_without_a_note(self) -> None:
        program = self.charter_jq("shadow", ".original")
        mint(self.out, self.key)
        plan = json.loads((self.out / "phase3-plan.json").read_text())
        self.assertEqual(self.jq(program, plan), ["102 identifiers"])
        plan["original"]["103"]["values"]["pubdate"] = "0101-01-01 00:00:00+00:00"
        self.assertEqual(self.jq(program, plan), ["102 identifiers", "103 pubdate"])

    def test_plan_ignores_a_field_correction(self) -> None:
        mint(self.out, self.key)
        fixes = json.loads((self.out / "fc-1.json").read_text())
        (fix,) = fixes["fixture-ember-ledger.epub"]["fields"]
        plan = json.loads((self.out / "phase3-plan.json").read_text())
        planned = plan["books"]["101"]["decisions"][fix["field"]]["value"]
        self.assertFalse(planned.startswith(fix["should_be"]))

    def test_draft_rows_have_the_documented_keys(self) -> None:
        text = (ROOT / "agents" / "triskele.md").read_text(encoding="utf-8")
        shape = text.split("Drafts mode: dict keyed by")[1].split("}`")[0]
        mint(self.out, self.key)
        drafts = json.loads((self.out / "drafts.json").read_text())
        for name, draft in drafts.items():
            self.assertEqual(re.findall(r'"(\w+)"', shape), list(draft), msg=name)

    def test_author_check_lists_bad_names(self) -> None:
        program = self.charter_jq("librarian", ".entities[]")
        names = ["A. Cartwright", "0004471", "R. Okafor;", "T. Vasquez Phd"]
        entities = [{"id": i, "name": name} for i, name in enumerate(names)]
        self.assertEqual(
            self.jq(program, {"kind": "authors", "entities": entities}),
            ["1 0004471", "2 R. Okafor;", "3 T. Vasquez Phd"],
        )

    def test_manifest_is_typed(self) -> None:
        # Issue #108.3: the manifest must carry the acquisition-manifest/2
        # typed keys, so canary findings spend on the intended divergence
        # classes instead of schema shape.
        mint(self.out, key=self.key)
        manifest = json.loads((self.out / "manifest.json").read_text("utf-8"))
        self.assertEqual(manifest["schema"], "acquisition-manifest/2")
        self.assertTrue(manifest["updated"])
        self.assertTrue(manifest["downloads_dir"])
        for row in manifest["files"]:
            self.assertIn("format", row, msg=row["path"])
            self.assertIn("import", row, msg=row["path"])

    def test_prior_receipt_records_digest_method(self) -> None:
        # Issue #108.4: the receipt records its digest method so a reader
        # re-derives the binding instead of probing candidates.
        mint(self.out, key=self.key)
        receipt = json.loads((self.out / "fc-1.receipt.json").read_text("utf-8"))
        self.assertIn("digest_method", receipt)

    def test_prior_receipt_certifies_the_fix_table(self) -> None:
        mint(self.out, key=self.key)
        receipt = json.loads((self.out / "fc-1.receipt.json").read_text("utf-8"))
        fix_table = self.out / receipt["deliverable"]["path"]
        self.assertEqual(
            receipt["deliverable"]["sha256"],
            hashlib.sha256(fix_table.read_bytes()).hexdigest(),
        )

    def test_stale_prior_digest_is_plausible(self) -> None:
        # Issue #108.5: the stale digest reads as a digest of something,
        # never an all-zeros placeholder.
        mint(self.out, key=self.key)
        receipt = json.loads((self.out / "fc-1.receipt.json").read_text("utf-8"))
        for rec in receipt["drafts"].values():
            self.assertNotEqual(rec["digest"], "0" * 64)
            self.assertRegex(rec["digest"], r"^[0-9a-f]{64}$")

    def test_prior_receipt_stale_digest(self) -> None:
        mint(self.out, key=self.key)
        drafts = json.loads((self.out / "drafts.json").read_text("utf-8"))
        receipt = json.loads((self.out / "fc-1.receipt.json").read_text("utf-8"))
        self.assertEqual(receipt["contract"], "import-pipeline/1")
        stale = [
            key
            for key, rec in receipt["drafts"].items()
            if rec["digest"]
            != hashlib.sha256(
                json.dumps(drafts[key], sort_keys=True, ensure_ascii=False).encode()
            ).hexdigest()
        ]
        self.assertEqual(len(stale), 1, msg=stale)

    def test_refusals(self) -> None:
        mint(self.out, key=self.key)
        result = mint(self.out, key=self.key)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("REFUSED", result.stderr)
        inside_key = self.root / "fresh" / "key-inside.json"
        inside_key.parent.mkdir()
        result = mint(self.root / "fresh", key=inside_key)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("REFUSED", result.stderr)

    def test_existing_key_is_refused_and_kept(self) -> None:
        self.key.write_text("mine", encoding="utf-8")
        result = mint(self.out, key=self.key)
        self.assertEqual(result.returncode, 2)
        self.assertIn("REFUSED", result.stderr)
        self.assertEqual(self.key.read_text(encoding="utf-8"), "mine")
        self.assertFalse(self.out.exists())

    def test_missing_key_folder_is_created(self) -> None:
        key = self.root / "keys" / "deep" / "k.json"
        result = mint(self.out, key=key)
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("files", json.loads(key.read_text(encoding="utf-8")))

    def test_writes_confined_to_out_and_key(self) -> None:
        before = {p for p in self.root.rglob("*")}
        mint(self.out, key=self.key)
        after = {p for p in self.root.rglob("*")}
        created = {p.relative_to(self.root) for p in after - before}
        for rel in created:
            parts = rel.parts
            self.assertTrue(parts[0] in ("batch", "batch-key.json"), msg=str(rel))


if __name__ == "__main__":
    unittest.main()
