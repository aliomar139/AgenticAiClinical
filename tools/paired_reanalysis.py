"""Paired uncertainty for the benchmark reanalysis and intervals for the audit proportions.

Three analyses, all on public data or on counts already in the evidence ledgers:

1. Headache red flags (Wu et al.): paired difference in mean case F1 between the multi-agent
   workflow and the single LLM, for each backbone and prompt, with a 95% percentile interval from
   a cluster bootstrap that resamples source publications (10,000 resamples, fixed seed).
2. Exact two-sided McNemar tests for the contrasts whose four paired counts are known
   (headache exact match, ADAM run 01, AgentClinic-MedQA linked runs).
3. Wilson 95% intervals for the main report-level proportions of the two audits and the taxonomy.

Usage (from the repository root):
    python tools/paired_reanalysis.py HEADACHE_RELEASE.zip docs/research/Paired_Reanalysis.json
The ZIP is the GitHub archive of the Wu et al. release at the commit pinned in
tools/analyze_headache_release.py.
"""

import argparse
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_headache_release import MODELS, PUBLISHED_CASE_F1, F1_ORDER, RELEASE, load_release  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SEED, RESAMPLES = 20261215, 10000


def case_f1(predicted, expected):
    denominator = len(predicted) + len(expected)
    return 2 * len(predicted & expected) / denominator if denominator else 1.0


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from the two discordant counts."""
    n, k = b + c, min(b, c)
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def wilson(k, n, z=1.959963984540054):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def headache(zip_path):
    truth, runs, clusters = load_release(zip_path)
    rows = []
    for prompt in ('gprompt', 'qprompt'):
        for model in sorted(MODELS):
            base = runs['baseline', prompt, model]
            multi = runs['multi_agent', prompt, model]
            per_cluster = []
            for cluster in clusters:
                diffs = [case_f1(multi[c][0], truth[c]) - case_f1(base[c][0], truth[c]) for c in cluster]
                per_cluster.append((sum(diffs), len(diffs)))
            total, n = map(sum, zip(*per_cluster))
            assert n == 90
            observed = total / n
            published = PUBLISHED_CASE_F1[model]
            expected = (published[F1_ORDER.index(('multi_agent', prompt))]
                        - published[F1_ORDER.index(('baseline', prompt))])
            # The release reproduces Table 3 except where noted in 'matches_published'.
            rng = random.Random(SEED)
            boot = []
            for _ in range(RESAMPLES):
                sample = rng.choices(per_cluster, k=len(per_cluster))
                s, m = map(sum, zip(*sample))
                boot.append(s / m)
            boot.sort()
            low, high = boot[int(0.025 * RESAMPLES)], boot[int(0.975 * RESAMPLES) - 1]
            exact_b = sum(multi[c][0] == truth[c] and base[c][0] != truth[c] for c in truth)
            exact_c = sum(base[c][0] == truth[c] and multi[c][0] != truth[c] for c in truth)
            rows.append({
                'model': model, 'prompt': prompt, 'mean_case_f1_difference': round(observed, 4),
                'published_difference': round(expected, 3),
                'matches_published': abs(observed - expected) < 0.0051,
                'cluster_bootstrap_95': [round(low, 4), round(high, 4)],
                'interval_excludes_zero': low > 0 or high < 0,
                'exact_match_multi_only': exact_b, 'exact_match_single_only': exact_c,
                'exact_match_mcnemar_p': round(mcnemar_exact(exact_b, exact_c), 4),
            })
    return {'release_commit': RELEASE, 'cases': len(truth), 'source_clusters': len(clusters),
            'resamples': RESAMPLES, 'seed': SEED, 'contrasts': rows}


def medqa():
    data = json.loads((ROOT / 'docs/research/Clinical_Agent_MedQA_Pilot.json').read_text(encoding='utf-8'))
    out = []
    for name, arm in data['arms'].items():
        if name == 'Llama-4':
            continue
        gained, lost = arm['wrong_to_correct_including_no_declaration'], arm['correct_to_wrong_including_no_declaration']
        out.append({'configuration': name, 'correct': arm['disposition']['correct'], 'versus': 'Llama-4 (110 correct)',
                    'gained': gained, 'lost': lost, 'mcnemar_p': round(mcnemar_exact(gained, lost), 4)})
    return out


def proportions():
    items = {
        'eligible decision evaluation / retained': (61, 85),
        'explicit timing rule / eligible': (19, 61),
        'staged or interactive / eligible': (14, 61),
        'action scored / eligible': (5, 61),
        'action scored / staged or interactive': (5, 14),
        'exact paired result / shared-input comparisons': (10, 79),
        'range / shared-input comparisons': (24, 79),
        'exact or range / shared-input comparisons': (34, 79),
        'no qualifying fixed-model comparison / selected': (17, 40),
        'same workflow on several LLMs / selected': (16, 40),
        'safety or errors measured / selected': (20, 40),
        'safety measured / clinical practice': (5, 10),
        'no host reported / selected': (14, 40),
        'restricted institutional data / selected': (24, 40),
    }
    return {k: {'k': a, 'n': b, 'percent': round(100 * a / b, 1),
                'wilson_95_percent': [round(100 * x, 1) for x in wilson(a, b)]} for k, (a, b) in items.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('source_zip', type=Path)
    parser.add_argument('output_json', type=Path)
    args = parser.parse_args()
    result = {
        'headache_workflow_minus_single_llm': headache(args.source_zip),
        'exact_mcnemar': {
            'headache_qwen30b_guideline_exact_match': {'agent_only': 18, 'alternative_only': 11,
                                                       'p': round(mcnemar_exact(18, 11), 4)},
            'adam_run01_vs_xgboost': {'agent_only': 1, 'alternative_only': 8, 'p': round(mcnemar_exact(1, 8), 4)},
            'medqa_linked_runs': medqa(),
        },
        'audit_proportions': proportions(),
    }
    args.output_json.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    main()
