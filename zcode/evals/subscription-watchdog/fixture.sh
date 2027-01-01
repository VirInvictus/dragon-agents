#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

cd "$DIR"
{
  echo "Date,Description,Amount"
  for month in 01 02 03 04 05 07 08 09; do echo "2026-$month-05,STREAMBOX 4471,-11.99"; done
  echo "2026-06-14,GROCER,-52.10"
  echo "2026-09-28,GROCER,-48.77"
} > covered-missed.csv
{
  echo "Date,Description,Amount"
  for month in 01 02 03 04 05; do echo "2026-$month-05,STREAMBOX 4471,-11.99"; done
  echo "2026-06-02,GROCER,-52.10"
} > coverage-gap.csv
{
  echo "Date,Description,Amount"
  echo "2026-01-03,PAPER LANTERN,-18.40"
  echo "2026-01-21,PAPER LANTERN,-7.25"
  echo "2026-04-02,PAPER LANTERN,-31.00"
  echo "2026-04-09,PAPER LANTERN,-12.60"
  echo "2026-08-30,PAPER LANTERN,-22.15"
} > irregular.csv
{
  echo "Date,Description,Amount"
  echo "2025-03-02,CLOUDNAME ANNUAL 11,-96.00"
  for month in 01 02 03; do
    echo "2026-$month-05,NEWSWIRE 88,-11.99"
    echo "2026-$month-09,APPSTORE BILL,-2.99"
    echo "2026-$month-20,APPSTORE BILL,-9.99"
  done
  echo "2026-03-02,CLOUDNAME ANNUAL 12,-98.00"
  echo "2026-03-07,NEWSWIRE 88,11.99"
} > joint-1.csv
{
  echo "Date,Description,Amount"
  echo "2026-03-05,NEWSWIRE 88,-11.99"
  echo "2026-03-07,NEWSWIRE 88,11.99"
  echo "2026-04-05,NEWSWIRE 88,-11.99"
} > joint-2.csv
echo "fixture ready: $DIR"
