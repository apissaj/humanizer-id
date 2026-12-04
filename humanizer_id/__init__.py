"""Humanizer ID: mesin editorial bahasa Indonesia berbasis 740 kaidah preskriptif."""

__version__ = "2.6.0"

from .academic import check_citations, check_italic_foreign, check_punctuation_conjunctions, compute_readiness_score  # noqa: F401
from .audit import audit_text  # noqa: F401
from .engine import fix_text   # noqa: F401
from .readers import read_document  # noqa: F401
from .report import tulis_laporan, render_laporan, klasifikasi_prioritas  # noqa: F401
