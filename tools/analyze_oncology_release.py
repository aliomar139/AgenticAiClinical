"""Join tool omissions to completeness scores in Ferber et al.'s public workbook."""

import argparse
import json
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


SOURCE = (
    "https://rcastoragev2.blob.core.windows.net/c6dd6520de5d41a6ad1b2a76630ea2ac/"
    "43018_2025_991_MOESM4_ESM.xlsx"
)
MISSED_TOOL = r"\qmark"
PASS = r"\cmark"
FAIL = r"\xmark"
MIXED = r"\cmark \xmark"


def analyze(workbook_path):
    workbook = load_workbook(workbook_path, data_only=True, read_only=True)
    try:
        tools = workbook["Suppl Table 1"]
        headers = next(tools.iter_rows(min_row=2, max_row=2, values_only=True))
        missing = {}
        for case, *statuses in tools.iter_rows(min_row=3, values_only=True):
            assert case and case not in missing and len(statuses) == 7
            missing[case] = [name for name, status in zip(headers[1:], statuses) if status == MISSED_TOOL]

        decisions = {case: Counter() for case in missing}
        case = None
        for row in workbook["Suppl Table 5"].iter_rows(min_row=3, values_only=True):
            case_id, expected, _, _, _, _, majority = row
            case = case_id or case
            assert case in decisions and expected and majority in {PASS, FAIL, MIXED}
            decisions[case][majority] += 1
    finally:
        workbook.close()

    assert len(missing) == 20 and sum(map(len, missing.values())) == 8
    assert all(decisions.values())
    assert sum(sum(decision.values()) for decision in decisions.values()) == 109
    cases = [{
        "case": case, "required_tools_unused": missing[case],
        "expected_decisions": sum(decisions[case].values()),
        "strict_passes": decisions[case][PASS], "mixed_ratings": decisions[case][MIXED],
    } for case in missing]
    groups = {}
    for flag, name in [(True, "one_or_more_omissions"), (False, "no_tabulated_omission")]:
        group = [case for case in cases if bool(case["required_tools_unused"]) == flag]
        groups[name] = {
            "cases": len(group),
            "expected_decisions": sum(case["expected_decisions"] for case in group),
            "strict_passes": sum(case["strict_passes"] for case in group),
            "mixed_ratings": sum(case["mixed_ratings"] for case in group),
            "cases_with_every_decision_strict_pass": sum(
                case["strict_passes"] == case["expected_decisions"] for case in group
            ),
        }
    return {
        "source": SOURCE, "article": "https://doi.org/10.1038/s43018-025-00991-6",
        "unit": "Expected decision items in simulated cases within the published GPT-4 arm",
        "join": "Case code in Supplementary Table 1 and forward-filled case code in Supplementary Table 5",
        "groups": groups, "cases": cases,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_workbook", type=Path)
    parser.add_argument("output_json", type=Path)
    args = parser.parse_args()
    args.output_json.write_text(json.dumps(analyze(args.source_workbook), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
