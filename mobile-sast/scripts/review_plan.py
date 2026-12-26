"""Print source-review decisions for a selected MASTG surface."""
import argparse
import csv
import json
from pathlib import Path

REFERENCES = Path(__file__).resolve().parents[1] / "references"


def read_table(name):
    with (REFERENCES / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", choices=["android", "ios"])
    parser.add_argument("--domain", help="MASVS domain, e.g. STORAGE")
    parser.add_argument("--test", help="Numeric suffix or full MASTG test ID")
    parser.add_argument("--checklist", action="store_true",
                        help="emit JSON coverage rows for the selected tests, or all tests without filters")
    parser.add_argument("--target", help="label the shipping target on each checklist row")
    args = parser.parse_args()
    if args.target and not args.checklist:
        parser.error("--target requires --checklist")
    if not any(vars(args).values()):
        parser.error("choose a platform, domain or test")
    decisions = {}
    for row in read_table("decisions.tsv"):
        for suffix in row["tests"].split():
            if suffix in decisions:
                raise ValueError(f"Duplicate decision for {suffix}")
            decisions[suffix] = row
    practices = {row["id"]: row["title"] for row in read_table("practices.tsv")}
    selected = []
    for row in read_table("static-tests.tsv"):
        suffix = row["test"].split("-")[-1]
        if args.platform and row["platform"] != args.platform:
            continue
        if args.domain and row["domain"].removeprefix("MASVS-") != args.domain.upper().removeprefix("MASVS-"):
            continue
        if args.test and suffix != args.test.upper().removeprefix("MASTG-TEST-").zfill(4):
            continue
        if args.checklist:
            selected.append({"target": args.target or "", "platform": row["platform"],
                             "domain": row["domain"], "test": row["test"], "title": row["title"],
                             "status": "pending", "evidence": [], "reason": "", "finding": ""})
            continue
        decision = decisions[suffix]
        parts = [f'{row["test"]} | {row["platform"]} | {row["domain"]} | {row["title"]}',
                 "Inspect: " + decision["Evidence to collect"],
                 "Decide: " + decision["Decision and static acceptance check"]]
        if row["API_search_terms"]:
            parts.append("Search terms: " + row["API_search_terms"])
        if row["MASWE"]:
            parts.append("Weakness mappings: " + row["MASWE"])
        for practice in filter(None, row["best_practices"].split(", ")):
            parts.append(f"Remediation: {practice} {practices.get(practice, '(upstream reference)')}")
        selected.append("\n".join(parts))
    if not selected:
        parser.exit(1, "No applicable static test in this selection. Check legacy.tsv for older IDs.\n")
    print(json.dumps(selected, indent=2) if args.checklist else "\n\n".join(selected))


if __name__ == "__main__":
    main()
