import json
from pathlib import Path
import openpyxl

root = Path(__file__).resolve().parents[2]
work = Path(__file__).parent
source = openpyxl.load_workbook(root / 'Agentic_AI_Clinical/Full_taxonomy.xlsx', data_only=True)
sheet = source['Full taxonomy']
template = openpyxl.load_workbook(r'C:\Users\user\Desktop\Systematic_ReviewO.xlsx')
ref = template.worksheets[0]
payload = {
    'values': list(sheet.values),
    'links': {c.coordinate: c.hyperlink.target for row in sheet for c in row if c.hyperlink},
    'palette': {pos: '#' + ref[pos].fill.fgColor.rgb[-6:] for pos in ['A7','B7','A22','B22','A64','B64','A78','B78','E7']},
    'source': 'Full_taxonomy.xlsx, Full taxonomy, 27 Nov 2026',
}
(work / 'data.json').write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
print(json.dumps({'reports': sheet.max_column - 5, 'fields': sheet.max_row, 'palette': payload['palette'], 'links': len(payload['links'])}))
