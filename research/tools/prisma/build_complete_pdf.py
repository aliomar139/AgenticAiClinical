"""Compatibility entry point for the clean, validated PDF builder."""
from pathlib import Path
import sys
if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.tools.prisma.build_clean_pdf import build_complete_pdf
if __name__ == '__main__':
    build_complete_pdf()
