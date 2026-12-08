"""Reproduce the case-matched P79 MedQA exploratory audit from the deposited runs."""

import argparse
import hashlib
import json
import math
import re
from pathlib import Path
from statistics import mean
from urllib.parse import quote
from urllib.request import urlopen


COMMIT = "024edd9d0062bbdef5bda01c0717bafbcb771d08"
RAW_ROOT = f"https://raw.githubusercontent.com/NCCYUNSONG/AgentBenchMedicine_source/{COMMIT}"
INPUTS = {
    "Llama-4": ("Llama4_MedQA_Ext.json", 51.4, 14576, 32.2),
    "Original OpenManus": ("original_openmanus_MedQA_Ext.json", 48.1, 92954, 39.0),
    "OpenManus MedAssist": ("openmanus_MedAssist_MedQA_Ext.json", 56.5, 142316, 54.6),
    "OpenManus MedAssist Tool": ("openmanus_MedAssist_Tool+_MedQA_Ext.json", 60.3, 168957, 68.9),
}
BLOB_IDS = {
    "Llama4_MedQA_Ext.json": "8c09c7a07c1f891b31c9e887eb67113e8f87f8d2",
    "original_openmanus_MedQA_Ext.json": "38e0c740a659b3ab72470688b3ca5fbc43ab88fb",
    "openmanus_MedAssist_MedQA_Ext.json": "0128401090ae3e2d831a9c37880c71f22109170e",
    "openmanus_MedAssist_Tool+_MedQA_Ext.json": "ae7b1f31afcc07f73be85c59cd18e3e69cb0663e",
}
DISPOSITIONS = ("correct", "incorrect_with_declaration", "no_declaration")
DECLARATION = re.compile(r"\bDIAGNOSIS READY\s*\**\s*:\s*\**\s*\w", re.IGNORECASE)
CUTOFF_SECONDS = (30, 60, 90, 120)


def input_url(filename):
    return f"{RAW_ROOT}/agentclinic/results/{quote(filename)}"


def load_cases(cache, filename):
    path = cache / filename
    if path.is_file():
        data = path.read_bytes()
    else:
        with urlopen(input_url(filename), timeout=30) as response:
            data = response.read()
    git_blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if git_blob != BLOB_IDS[filename]:
        raise ValueError(f"{filename} does not match the pinned Git blob")
    doc = json.loads(data)
    if not path.is_file():
        path.write_bytes(data)
    rows = {row["scenario_id"]: row for row in doc["results"]}
    if set(rows) != set(range(214)) or len(doc["results"]) != len(rows):
        raise ValueError(f"{filename} does not contain 214 distinct matching case IDs")
    return rows, doc["summary"]["total_time_seconds"]


def declares_diagnosis(row):
    return any(
        turn["role"] == "Doctor" and DECLARATION.search(turn["text"])
        for turn in row["dialogue"]
    )


def disposition(row):
    if row["is_correct"] is True:
        return "correct"
    if declares_diagnosis(row):
        return "incorrect_with_declaration"
    return "no_declaration"


def has_time(row):
    return row.get("time_consumption") is not None


def summarize(rows, baseline, elapsed_total):
    values = list(rows.values())
    if not all(rows[i]["correct_diagnosis"] == baseline[i]["correct_diagnosis"] for i in rows):
        raise ValueError("Case IDs do not match the baseline's diagnosis references")
    timed = [r for r in values if has_time(r)]
    if not all(math.isfinite(r["time_consumption"]) and r["time_consumption"] > 0 for r in timed):
        raise ValueError("Invalid stored elapsed time")

    matrix = {before: dict.fromkeys(DISPOSITIONS, 0) for before in DISPOSITIONS}
    for case_id, row in rows.items():
        matrix[disposition(baseline[case_id])][disposition(row)] += 1
    counts = {
        category: sum(matrix[before][category] for before in DISPOSITIONS)
        for category in DISPOSITIONS
    }
    correct_without_marker = sum(
        row["is_correct"] is True and not declares_diagnosis(row) for row in values
    )
    correct_without_structured = sum(
        row["is_correct"] is True and not row["doctor_diagnosis"] for row in values
    )
    return {
        "attempts": len(values),
        "disposition": counts,
        "transitions_from_llama4": matrix,
        "wrong_to_correct_including_no_declaration": sum(matrix[stage]["correct"] for stage in DISPOSITIONS[1:]),
        "correct_to_wrong_including_no_declaration": sum(matrix["correct"][stage] for stage in DISPOSITIONS[1:]),
        "correct_without_doctor_marker": correct_without_marker,
        "correct_without_structured_diagnosis": correct_without_structured,
        "measurement_turn_present": sum(any(t["role"] == "Measurement" for t in r["dialogue"]) for r in values),
        "timed_attempts": len(timed),
        "missing_time_cases": len(values) - len(timed),
        "correct_but_missing_time": sum(r["is_correct"] is True for r in values if not has_time(r)),
        "deposited_mean_elapsed_seconds_in_timed_attempts": round(mean(r["time_consumption"] for r in timed), 3),
        "deposited_batch_duration_seconds_per_attempt": round(elapsed_total / len(values), 3),
        "deposited_mean_total_token_field": round(mean(r["token_usage"]["total"]["total_tokens"] for r in values), 3),
        "observed_completion_by_seconds": {
            str(limit): {
                "runs_returned": sum(r["time_consumption"] <= limit for r in timed),
                "correct_runs_returned": sum(
                    r["is_correct"] is True and r["time_consumption"] <= limit for r in timed
                ),
            }
            for limit in CUTOFF_SECONDS
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.cache_dir.mkdir(exist_ok=True, parents=True)

    source = {
        "article": "https://link.springer.com/article/10.1038/s41746-026-02443-6",
        "repository_commit": COMMIT,
        "unit": "AgentClinic–MedQA scenario, four configurations on the same 214 IDs and exact reference diagnoses",
        "diagnosis_rule": DECLARATION.pattern,
        "classification": "Author correctness flag first. For other results require an affirmative diagnosis marker followed by content in a Doctor dialogue turn to count a diagnostic declaration.",
        "benchmark_scope": "Simulated conversations. The marker measures a visible diagnostic declaration. Author hallucination labels and raw internal tool events are unavailable in these result files.",
        "timing_scope": "Post hoc observed completion windows on stored scenario wall-clock times. Counts exclude cases with missing times, tracked separately. Benchmarks did not enforce these limits. Published batch means from PDF p. 5 Table 1.",
        "token_scope": "The deposited JSON token field does not reproduce the article's token means. The publication-level comparisons use the labeled Table 1 token figures.",
        "arms": {},
    }
    baseline, baseline_duration = load_cases(args.cache_dir, INPUTS["Llama-4"][0])
    for arm, (filename, accuracy, tokens, seconds) in INPUTS.items():
        rows, elapsed_total = (baseline, baseline_duration) if arm == "Llama-4" else load_cases(args.cache_dir, filename)
        result = summarize(rows, baseline, elapsed_total)
        result["source"] = input_url(filename)
        result["source_git_blob_sha1"] = BLOB_IDS[filename]
        result["published_table_1"] = {"accuracy_percent": accuracy, "mean_tokens": tokens, "mean_seconds": seconds}
        if round(100 * result["disposition"]["correct"] / result["attempts"], 1) != accuracy:
            raise ValueError(f"{arm}: observed accuracy does not reproduce Table 1")
        if round(result["deposited_batch_duration_seconds_per_attempt"], 1) != seconds:
            raise ValueError(f"{arm}: observed batch duration does not reproduce Table 1")
        source["arms"][arm] = result
    args.output.write_text(json.dumps(source, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
