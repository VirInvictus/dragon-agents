"""What the read-only hook lets a seat run, and what it stops."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from bash_guard import Blocked, check

ALLOWED = r"""
git status --porcelain
git -C /repo log --oneline -5 v1.0.0..HEAD
git -C /repo --no-pager show 'HEAD^{commit}'
git -C /repo tag -l --sort=-v:refname
git -C /repo tag
git branch -a
git branch --list 'feature/*'
git branch --show-current
git branch --list -vv --sort=-committerdate
git branch --list --merged main --format='%(refname)'
git branch -l -r --no-contains v1.0.0
git tag -l -n3 --points-at HEAD 'v*'
git stash list
git stash list --format=%gd -3
git worktree list --porcelain
git remote -v
git remote get-url origin
git worktree list
git ls-remote --tags origin
git cat-file tag v1.0.0
git grep -n 'foo(' -- src
git diff --stat main...HEAD
gh issue list -R o/r --state open --limit 1000 --json number,title
gh issue view 4 -R o/r --json comments --jq '.comments[-1] | [.createdAt] | @tsv'
gh run view 123 -R o/r --log-failed
gh run list -R o/r -w ci.yml
gh api 'repos/o/r/issues?state=open&per_page=100' --paginate --jq '.[] | {number}'
gh api -X GET repos/o/r/tags
gh api -H 'Accept: application/vnd.github+json' repos/o/r/tags
gh search issues 'crash on start' --repo o/r --json number
rg -n 'def (foo|bar)\(' /repo/src
rg --hidden -c pattern /repo; echo exit=$?
rg -n pattern src | head -20
fd -e py . /repo
find /repo -name '*.toml' -type f
sed -n '10,20p' file.py
sed -n '1p;5,9p' file.py
sort -u names.txt | uniq -c
jq -r '.version' package.json
cat file 2>/dev/null
git status 2>&1 | head
ls ./*.md src/*.py
ls $HOME/project "$PWD"
date +%Y-%m-%d
echo '$(touch x) > y'
echo "price is 5$"
""".strip().splitlines()

REFUSED = r"""
touch x
rm -rf x
python3 -c 'print(1)'
bash -c 'ls'
env ls
xargs rm
tee x
awk 'BEGIN{system("id")}'
curl https://example.com
cd /repo
./git status
/usr/bin/git status
'git' status
g\it status
FOO=1 git status
echo hi > x
echo hi >> x
echo hi >x
echo hi >| x
echo hi 2>x
echo hi &> x
echo hi >&x
echo hi > /dev/nullx
echo hi > /dev/null/../../tmp/x
cat < x
cat <<EOF
echo $(touch x)
echo `touch x`
echo "$(touch x)"
echo "`touch x`"
echo ${x:=1}
echo $_
echo "$FOO"
echo $'a'
diff <(ls) <(ls)
ls *(e:'touch x':)
ls {a,b}
ls *
rg foo *
ls -*
ls ''*
ls ""*
ls '-'*
ls & touch x
ls &
ls && touch x
ls || touch x
ls | tee x
ls ; touch x
echo ok # ' ; touch x '
echo 'unclosed
if true; then ls; fi
for f in a b; do ls; done
! ls
time ls
git push
git commit -m x
git fetch origin
git checkout main
git -c core.pager=evil log
git --exec-path=/tmp log
git --git-dir=/tmp/x log
git -p log
git tag v9
git tag --sort=x v9
git tag -l -d v1
git tag -l --del v1
git tag --sort -l v9
git tag -m -l v9
git branch new
git branch -v new
git branch --list -D x
git branch -d x
git branch --list --no-list x
git branch --list --no-list --delete-merged origin/main
git branch --list --delete-merged x
git branch --list --no-lis x
git branch -l --set-upstream-to=x
git tag --list --no-list v9
git tag -l -n3x
git remote add x y
git worktree add x
git stash
git stash pop
git stash list --output=x -p
git stash list --outp x
git stash list --ext-diff
git stash list --textconv
git diff --output=x
git diff --outp=x
git log --output x
git diff --ext-diff
git show --textconv
git cat-file --filters HEAD:x
git grep -O foo
git grep -Oless foo
git grep --open-files foo
git ls-remote --upload-pack=evil origin
git ls-remote --exec=evil origin
git ls-remote 'ext::sh -c id'
git config user.name x
gh issue close 4
gh issue comment 4 -b x
gh issue view 4 --web
gh issue view 4 -w
gh pr merge 4
gh run rerun 1
gh run download 1
gh release create v1
gh auth token
gh alias set x y
gh api -X DELETE repos/o/r
gh api -XDELETE repos/o/r
gh api --method=POST repos/o/r/issues
gh api --method GET --method POST repos/o/r/issues
gh api -iXPOST repos/o/r/issues
gh api repos/o/r/issues -f title=x
gh api repos/o/r/issues -ftitle=x
gh api repos/o/r/issues --raw-field title=x
gh api repos/o/r/issues --input x
gh api graphql
gh api /graphql
gh api -H 'X-HTTP-Method-Override: DELETE' repos/o/r
gh api https://evil.example/x
gh api --hostname evil.example x
fd foo -x rm
fd foo -Hx rm
fd foo --exec rm
fd foo --exec-batch rm
find . -delete
find . -exec rm x +
find . -execdir rm x +
find . -ok rm x +
find . -fprint x
find . -fprintf x y
rg --pre evil x
rg --pre=evil x
rg --hostname-bin=evil x
sed -i s/a/b/ x
sed -n 'w x' y
sed -n '1e touch x' y
sed 's/a/b/' x
sed -n 1p x -i
sort -o x y
sort -uo x y
sort --output=x y
sort --o=x y
sort --compress-prog=evil y
uniq in out
date -s tomorrow
""".strip().splitlines()


class GuardTests(unittest.TestCase):
    def test_reads_are_allowed(self):
        for command in ALLOWED:
            with self.subTest(command=command):
                check(command)

    def test_everything_else_is_refused(self):
        for command in REFUSED:
            with self.subTest(command=command), self.assertRaises(Blocked):
                check(command)

    def test_newlines_separate_commands(self):
        check("git status\ngit log -1")
        check("git log \\\n  -1")
        with self.assertRaises(Blocked):
            check("git status\ntouch x")
        with self.assertRaises(Blocked):
            check("echo ok # '\ntouch x '")

    def test_control_characters_and_long_commands_are_refused(self):
        for command in ("ls\r", "ls\x00", "echo " + "a" * 10_001):
            with self.subTest(command=command[:8]), self.assertRaises(Blocked):
                check(command)


class HookTests(unittest.TestCase):
    """Run the hook the way hooks.json does."""

    def hook(self, payload: str) -> subprocess.CompletedProcess:
        entry = json.loads((ROOT / "hooks/hooks.json").read_text())
        hook = entry["hooks"]["PreToolUse"][0]["hooks"][0]
        args = [a.replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT)) for a in hook["args"]]
        return subprocess.run(
            [sys.executable, *args],
            input=payload,
            capture_output=True,
            text=True,
            check=False,
        )

    def call(self, command: str, **extra) -> subprocess.CompletedProcess:
        return self.hook(json.dumps({"tool_input": {"command": command}, **extra}))

    def test_seat_write_is_blocked_with_a_reason(self):
        result = self.call("touch x", agent_type="dragon-agents:issue-census")
        self.assertEqual(result.returncode, 2)
        self.assertIn("read-only", result.stderr)

    def test_seat_read_passes(self):
        result = self.call("git status", agent_type="dragon-agents:issue-census")
        self.assertEqual((result.returncode, result.stderr), (0, ""))

    def test_main_session_and_other_agents_are_untouched(self):
        for extra in ({}, {"agent_type": None}, {"agent_type": "Explore"}):
            with self.subTest(extra=extra):
                self.assertEqual(self.call("touch x", **extra).returncode, 0)

    def test_ci_runs_the_oldest_python_the_readme_names(self):
        oldest = re.search(r"Needs Python (3\.\d+)", (ROOT / "README.md").read_text())
        workflow = (ROOT.parent / ".github/workflows/ci.yml").read_text()
        self.assertIn(f'python-version: "{oldest[1]}"', workflow)

    def test_a_malformed_seat_call_does_not_pass(self):
        payload = json.dumps({"agent_type": "dragon-agents:x", "tool_input": {}})
        self.assertNotEqual(self.hook(payload).returncode, 0)


if __name__ == "__main__":
    unittest.main()
