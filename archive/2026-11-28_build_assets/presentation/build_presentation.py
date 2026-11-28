"""Build the self-contained HTML presentation.

Usage (from the repository root):
    python archive/2026-11-28_build_assets/taxonomy_document/build_taxonomy_document.py <figure_dir>   # draws the charts
    python archive/2026-11-28_build_assets/presentation/build_presentation.py <figure_dir> Agentic_AI_Clinical/Presentation_Agentic_AI_Clinical.html

Charts are embedded as data URIs so the file opens offline. The numbers written in the slides are checked
against taxonomy_data.json; the build stops if the coding has changed and a slide needs updating.
"""
import base64
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image

TEMPLATE = Path(__file__).resolve().with_name('presentation_template.html')


def data_uri(path, max_w=1700):
    im = Image.open(path).convert('RGB')
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def check_numbers(d):
    cat = {x['code']: {c['label']: c['n'] for c in x['categories']} for x in d['dimensions']}
    present = {x['code']: x['present'] for x in d['dimensions']}
    expect = [
        (present, {'D9': 30, 'D10': 31, 'D11': 27, 'D12': 26, 'D13': 27}),
        (cat['D1'], {'Diagnostic reasoning': 9, 'Treatment recommendation': 9}),
        (cat['D2'], {'Clinical text': 17, 'Clinical text and tables': 11, 'Images and clinical text': 5,
                     'Images and structured clinical data': 3, 'Voice and clinical text': 2}),
        (cat['D3'], {'Diagnostic or management decision': 19}),
        (cat['D4'], {'LLM workflow': 24, 'LLM plus specialized models': 12, 'Neuro-symbolic workflow': 4}),
        (cat['D5'], {'Role-staged team': 13, 'Single tool-using agent': 12, 'Dynamic team': 7}),
        (cat['D6'], {'Retrospective evaluation': 15, 'Clinician case evaluation': 13, 'Clinical practice': 10,
                     'Prospective silent evaluation': 2}),
        (cat['D8'], {'Mixed technical and clinical-process endpoints': 20, 'Technical correctness': 11}),
        (cat['D9'], {'Safety or error outcomes measured': 20, 'Safeguards described': 10, 'Not Reported': 10}),
        (cat['D10'], {'Same-model baseline or ablation': 23, 'No baseline without the agent design': 9,
                      'Baseline uses a different or unreported model': 8}),
        (cat['D11'], {'Same system run on several LLMs': 16}),
        (cat['D12'], {'Local / on-premise': 12, 'Cloud API': 11, 'Not Reported': 14}),
        (cat['D13'], {'Rationale and configuration reported': 12, 'Rationale only': 7, 'Configuration only': 8, 'Not Reported': 13}),
        (d['mechanisms'], {'Tools': 37, 'Human control': 32, 'Memory': 8, 'Adaptation': 35}),
        (dict(d['countries']), {'China': 17, 'USA': 12, 'Germany': 5, 'Turkey': 2, 'Israel': 2, 'Tunisia': 1, 'Canada': 1}),
        (d['dates'], {'with_month': 35, 'year_only': 5}),
    ]
    for got, want in expect:
        for k, v in want.items():
            assert got.get(k) == v, f'slide number out of date: {k} is {got.get(k)}, slide says {v}'
    both = [c for c in d['cross']['D10_D11'] if c['label'] == 'Same-model baseline or ablation'][0]
    assert sum(len(s['papers']) for s in both['children'] if s['label'] == 'Same system run on several LLMs') == 15


def main(fig_dir, out):
    fig_dir = Path(fig_dir)
    data = json.loads((fig_dir / 'taxonomy_data.json').read_text(encoding='utf-8'))
    check_numbers(data)
    files = {f['key']: f['file'] for f in data['figures']}
    html = TEMPLATE.read_text(encoding='utf-8')
    keys = sorted(set(re.findall(r'\{\{IMG:([\w]+)\}\}', html)))
    for k in keys:
        html = html.replace('{{IMG:%s}}' % k, data_uri(fig_dir / files[k]))
    assert '{{' not in html
    Path(out).write_text(html, encoding='utf-8', newline='\n')
    print('wrote', out, '| charts', len(keys), '| size', round(len(html.encode('utf-8')) / 1e6, 2), 'MB')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
