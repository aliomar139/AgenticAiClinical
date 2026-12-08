"""Recalculate aggregate red-flag results from the public Wu et al. release."""

import argparse
import csv
import io
import json
import random
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean


RELEASE = "b960fbd792bb7b33074c25e739b985c1ae58159a"
LABEL_PATTERNS = {
    "meningismus": r"meningismus",
    "systemic_illness": r"systemic illness",
    "focal_deficits": r"focal deficits?",
    "papilledema": r"papill?edema",
    "temporal_arteritis": r"temporal arteritis",
    "thunderclap": r"thunderclap",
    "first_worst_headache": r"first or worst headache",
}
MODELS = {"qwen_30b", "qwen_14b", "qwen_8b", "gpt_oss_20b", "llama_8b"}
PUBLISHED_CASE_F1 = {
    "qwen_30b": (0.495, 0.542, 0.605, 0.563),
    "qwen_14b": (0.556, 0.568, 0.603, 0.530),
    "qwen_8b": (0.520, 0.557, 0.594, 0.376),
    "gpt_oss_20b": (0.459, 0.474, 0.568, 0.469),
    "llama_8b": (0.508, 0.530, 0.519, 0.408),
}
F1_ORDER = [("baseline", "gprompt"), ("baseline", "qprompt"), ("multi_agent", "gprompt"), ("multi_agent", "qprompt")]


def gold_labels(value, annotation=False):
    value = " ".join(value.lower().split())
    labels = {label for label, pattern in LABEL_PATTERNS.items() if re.search(pattern, value)}
    if annotation:
        assert len(labels) == len(re.findall(r"\byes,", value))
    assert bool(labels) != ("none of the above" in value)
    return labels


def final_labels(row, multi_agent):
    raw = row["positive_findings"].strip()
    if multi_agent:
        outputs = json.loads(row["agent_outputs_json"] or "{}")
        recorded = set(outputs)
        assert recorded <= LABEL_PATTERNS.keys()
        assert all(isinstance(value, str) and value.strip() for value in outputs.values())
        predicted = set()
        for finding in json.loads(raw or "[]"):
            matches = {label for label, value in outputs.items() if value == finding}
            assert len(matches) == 1, "Published finding has no unique specialist output"
            predicted.update(matches)
        explicit_no = {label for label, value in outputs.items() if re.match(r'^[\s*"`#]*no\b', value, re.I)}
        assert not (explicit_no & predicted)
        return predicted, recorded, explicit_no

    values = json.loads(raw) if raw.startswith("[") else raw.split(",")
    predicted = {value.strip() for value in values} - {"", "None"}
    assert predicted <= LABEL_PATTERNS.keys()
    return predicted, set(), set()


def case_rows(archive, member, encoding, errors="strict"):
    source = archive.read(member).decode(encoding, errors)
    rows = list(csv.DictReader(io.StringIO(source)))
    keyed = {row["Case #"]: row for row in rows}
    assert len(rows) == len(keyed) == 90
    return keyed


def load_release(path):
    with zipfile.ZipFile(path) as archive:
        assert archive.comment.decode() == RELEASE
        members = [name for name in archive.namelist() if name.endswith(".csv")]
        gold_member, = [name for name in members if "/Gold_standard_annotation/" in name]
        gold = case_rows(archive, gold_member, "cp1252", "replace")
        truth = {case: gold_labels(row["Ground truth (DX)"], annotation=True) for case, row in gold.items()}
        clusters = defaultdict(list)
        for case, row in gold.items():
            clusters[row["PMID"].strip() or f"no PMID: {case}"].append(case)

        runs = {}
        for member in members:
            if member == gold_member:
                continue
            workflow, prompt, filename = member.lower().split("/")[-3:]
            model = re.search(r"(qwen_\d+b|llama_8b|gpt_oss(?:_20b)?)\.csv$", filename)[1]
            model = "gpt_oss_20b" if model == "gpt_oss" else model
            key = workflow, prompt, model
            assert key not in runs
            rows = case_rows(archive, member, "utf-8-sig")
            assert rows.keys() == gold.keys()
            for case, row in rows.items():
                assert gold_labels(row["Ground truth (DX)"]) == truth[case]
                assert row["patient_uid"] == gold[case]["patient_uid"]
                assert row["PMID"].strip().removesuffix(".0") == gold[case]["PMID"].strip()
                # The annotation CSV uses mixed encoding for some punctuation.
                descriptions = [row["Description"], gold[case]["Description"]]
                result_text, annotation_text = [re.sub(r"[^a-z0-9]", "", value.lower()) for value in descriptions]
                assert result_text == annotation_text
            runs[key] = {
                case: final_labels(row, workflow == "multi_agent") for case, row in rows.items()
            }

    assert set(runs) == {
        (workflow, prompt, model)
        for workflow in ("baseline", "multi_agent")
        for prompt in ("gprompt", "qprompt")
        for model in MODELS
    }
    return truth, runs, list(clusters.values())


def describe(truth, runs):
    configurations = []
    stages = defaultdict(Counter)
    for (workflow, prompt, model), results in sorted(runs.items()):
        counts = Counter()
        f1 = []
        for case, (predicted, recorded, explicit_no) in results.items():
            expected = truth[case]
            true_positive = len(predicted & expected)
            counts["true_positive"] += true_positive
            counts["false_positive"] += len(predicted - expected)
            counts["false_negative"] += len(expected - predicted)
            counts["any_missed_cases"] += bool(expected - predicted)
            counts["all_missed_positive_cases"] += bool(expected and not (expected & predicted))
            counts["any_false_positive_cases"] += bool(predicted - expected)
            counts["exact_match_cases"] += predicted == expected
            denominator = len(predicted) + len(expected)
            f1.append(2 * true_positive / denominator if denominator else 1.0)
            if workflow != "multi_agent":
                continue
            counts["recorded_specialist_results"] += len(recorded)
            counts["missed_with_explicit_no_prefix"] += len((expected - predicted) & explicit_no)
            for label in expected:
                if label in predicted:
                    category = "detected"
                elif label in recorded:
                    category = "missed_with_result"
                else:
                    category = "missed_without_result"
                counts[category] += 1
                for scope in ("all", prompt, model):
                    stages[scope, label][category] += 1

        if workflow == "multi_agent":
            assert counts["detected"] == counts["true_positive"]
            assert counts["missed_with_result"] + counts["missed_without_result"] == counts["false_negative"]
        configurations.append({
            "workflow": workflow, "prompt": prompt, "model": model,
            **counts, "mean_case_f1_empty_exact_is_one": mean(f1),
            "published_case_f1": PUBLISHED_CASE_F1[model][F1_ORDER.index((workflow, prompt))],
        })
    stage_counts = [
        {"scope": scope, "label": label, **{key: counts[key] for key in
         ("detected", "missed_with_result", "missed_without_result")}}
        for (scope, label), counts in sorted(stages.items())
    ]
    return configurations, stage_counts


def paired_recalls(truth, runs, clusters):
    # Keep every model, prompt and case from the same source publication together.
    summaries = []
    for prompt in ("gprompt", "qprompt"):
        for model in ["all", *sorted(MODELS)]:
            models = sorted(MODELS) if model == "all" else [model]
            deltas = []
            for cluster in clusters:
                n, recovered, lost = 0, 0, 0
                for case in cluster:
                    for backbone in models:
                        expected = truth[case]
                        baseline, _, _ = runs["baseline", prompt, backbone][case]
                        multi, _, _ = runs["multi_agent", prompt, backbone][case]
                        n += len(expected)
                        recovered += len(expected & (multi - baseline))
                        lost += len(expected & (baseline - multi))
                deltas.append((n, recovered, lost))
            n, recovered, lost = map(sum, zip(*deltas))
            rng = random.Random(20261204)
            bootstrap = []
            for _ in range(10000):
                sample = rng.choices(deltas, k=len(deltas))
                denominator, gained, dropped = map(sum, zip(*sample))
                if denominator:
                    bootstrap.append((gained - dropped) / denominator)
            bootstrap.sort()
            summaries.append({
                "prompt": prompt, "model": model, "positive_opportunities": n,
                "multi_only_correct": recovered, "baseline_only_correct": lost,
                "recall_difference": (recovered - lost) / n,
                "cluster_percentile_95_interval": [
                    bootstrap[int(len(bootstrap) * 0.025)], bootstrap[int(len(bootstrap) * 0.975)]
                ],
            })
    return summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip", type=Path, help="GitHub ZIP archive at commit " + RELEASE)
    parser.add_argument("output_json", type=Path)
    args = parser.parse_args()
    truth, runs, clusters = load_release(args.source_zip)
    configurations, stage_counts = describe(truth, runs)
    output = {
        "release_commit": RELEASE, "unique_cases": len(truth),
        "positive_cases": sum(map(bool, truth.values())), "source_clusters": len(clusters),
        "gold_positives_by_label": dict(sorted(Counter(label for labels in truth.values() for label in labels).items())),
        "configurations": configurations, "stage_counts": stage_counts,
        "paired_recalls": paired_recalls(truth, runs, clusters),
    }
    args.output_json.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
