"""Build figures cited in the 40-report clinical-agent manuscript."""
import argparse
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook
from reportlab.lib import colors
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / 'Agentic_AI_Clinical/Full_taxonomy.xlsx'
INK = colors.HexColor('#202830')
TEAL = colors.HexColor('#0C625A')
GRAY = colors.HexColor('#83909B')
GRID = colors.HexColor('#D9DEE3')


def read_task_counts():
    workbook = load_workbook(WORKBOOK, data_only=True, read_only=True)
    sheet = workbook['Full taxonomy']
    report_ids = [sheet.cell(1, column).value for column in range(6, 46)]
    tasks = [sheet.cell(11, column).value for column in range(6, 46)]
    counts = Counter(tasks)
    expected = {
        'Diagnostic reasoning': 9,
        'Treatment recommendation': 9,
        'Documentation and report quality': 6,
        'Patient education and support': 5,
        'Risk and clinical prediction': 4,
        'Clinical queries and calculations': 3,
        'Clinical trial matching': 1,
        'Medication safety': 1,
        'Radiotherapy planning': 1,
        'Workflow and imaging assistance': 1,
    }
    assert len(report_ids) == 40 and sum(counts.values()) == 40
    assert counts == expected, counts
    return counts


def read_myeloma_values():
    workbook = load_workbook(WORKBOOK, data_only=True, read_only=True)
    sheet = workbook['Within-paper charts']
    values = [(sheet.cell(row, 1).value, sheet.cell(row, 2).value)
              for row in range(6, 11)]
    expected = [
        ('Simple RAG', 71.5),
        ('Iterative RAG', 75.7),
        ('Full context', 75.8),
        ('Skill RAG', 79),
        ('Skill agent', 80.1),
    ]
    assert values == expected, values
    return values


def draw_axes(pdf, left, right, bottom, top, maximum, step, suffix=''):
    width = right - left
    for value in range(0, maximum + 1, step):
        x = left + width * value / maximum
        pdf.setStrokeColor(GRID)
        pdf.setLineWidth(0.5)
        pdf.line(x, bottom, x, top)
        pdf.setFillColor(INK)
        pdf.setFont('Helvetica', 8)
        pdf.drawCentredString(x, bottom - 15, f'{value}{suffix}')
    pdf.setStrokeColor(INK)
    pdf.setLineWidth(0.8)
    pdf.line(left, bottom, right, bottom)


def task_distribution(output):
    counts = read_task_counts()
    data = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    width, height = 720, 440
    pdf = canvas.Canvas(str(output), pagesize=(width, height))
    pdf.setTitle('Primary clinical task groups in the 40-report selection')
    pdf.setFillColor(INK)
    pdf.setFont('Helvetica-Bold', 15)
    pdf.drawString(42, 407, 'Primary clinical task groups')
    pdf.setFont('Helvetica', 9)
    pdf.drawString(42, 389, 'Number of selected reports in each primary task category')

    left, right, bottom, top = 274, 650, 72, 358
    draw_axes(pdf, left, right, bottom, top, 10, 2)
    row_height = (top - bottom) / len(data)
    for index, (label, value) in enumerate(data):
        y = top - (index + 0.5) * row_height
        pdf.setFillColor(INK)
        pdf.setFont('Helvetica', 8.5)
        pdf.drawRightString(left - 12, y - 3, label)
        pdf.setFillColor(TEAL if index < 2 else GRAY)
        bar_width = (right - left) * value / 10
        pdf.rect(left, y - 6, bar_width, 12, fill=1, stroke=0)
        pdf.setFillColor(INK)
        pdf.setFont('Helvetica-Bold', 8.5)
        pdf.drawString(left + bar_width + 6, y - 3, str(value))

    pdf.setFillColor(INK)
    pdf.setFont('Helvetica', 8)
    pdf.drawString(42, 37, 'n = 40 reports. Counts are reports, not independent studies.')
    pdf.save()


def myeloma_concordance(output):
    data = read_myeloma_values()
    width, height = 720, 350
    pdf = canvas.Canvas(str(output), pagesize=(width, height))
    pdf.setTitle('Myeloma workflow concordance reported in one study')
    pdf.setFillColor(INK)
    pdf.setFont('Helvetica-Bold', 15)
    pdf.drawString(42, 318, 'Concordance with expert answers')
    pdf.setFont('Helvetica', 9)
    pdf.drawString(42, 300, 'Five workflows reported in the same myeloma study')

    left, right, bottom, top = 210, 650, 82, 268
    draw_axes(pdf, left, right, bottom, top, 100, 20, '%')
    row_height = (top - bottom) / len(data)
    for index, (label, value) in enumerate(data):
        y = top - (index + 0.5) * row_height
        pdf.setFillColor(INK)
        pdf.setFont('Helvetica', 9)
        pdf.drawRightString(left - 12, y - 3, label)
        pdf.setFillColor(TEAL if label == 'Skill agent' else GRAY)
        bar_width = (right - left) * value / 100
        pdf.rect(left, y - 7, bar_width, 14, fill=1, stroke=0)
        pdf.setFillColor(INK)
        pdf.setFont('Helvetica-Bold', 8.5)
        pdf.drawString(left + bar_width + 6, y - 3, f'{value:.1f}%')

    pdf.setFillColor(INK)
    pdf.setFont('Helvetica', 7.5)
    pdf.drawString(42, 40, '469 adjudicated question pairs; same primary backbone.')
    pdf.drawString(42, 27, 'The source reports no significant overall agent-versus-skill-RAG difference.')
    pdf.save()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task_output', type=Path)
    parser.add_argument('myeloma_output', type=Path)
    args = parser.parse_args()
    args.task_output.parent.mkdir(parents=True, exist_ok=True)
    args.myeloma_output.parent.mkdir(parents=True, exist_ok=True)
    task_distribution(args.task_output)
    myeloma_concordance(args.myeloma_output)
