"""Combine the nine original chart PNGs into a local, nine-page PDF."""
from pathlib import Path

from PIL import Image
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ROOT / '05_Charts'
OUTPUT = CHARTS / 'Historical_Charts_38.pdf'


def main():
    images = sorted(CHARTS.glob('Chart[0-8]_*.png'))
    assert len(images) == 9 and [p.name[5] for p in images] == list('012345678'), images
    width, height = landscape(A4)
    pdf = canvas.Canvas(str(OUTPUT), pagesize=(width, height))
    pdf.setTitle('Historical 38-report charts: original PNG collection')
    for number, path in enumerate(images, 1):
        pdf.setFont('Helvetica-Bold', 12)
        pdf.drawString(24, height - 26, path.stem.replace('_', ' '))
        with Image.open(path) as image:
            scale = min((width - 48) / image.width, (height - 90) / image.height)
            w, h = image.width * scale, image.height * scale
            pdf.drawImage(ImageReader(image), (width - w) / 2, 46 + (height - 90 - h) / 2,
                          width=w, height=h, mask='auto')
        pdf.setFont('Helvetica', 8)
        pdf.drawString(24, 20, 'Historical 38-report snapshot; see Phase 3 workbooks for current extraction.')
        pdf.drawRightString(width - 24, 20, f'{number} / {len(images)}')
        pdf.showPage()
    pdf.save()
    print(OUTPUT)


if __name__ == '__main__':
    main()
