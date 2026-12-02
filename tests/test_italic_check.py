"""Pengujian pemeriksa cetak miring (*italic*) bahasa Inggris/asing pada .md, .docx, dan .tex."""

import json
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from humanizer_id.academic import check_italic_foreign
from humanizer_id.engine import load_data
from humanizer_id.readers import read_docx_text, strip_latex_zones


def _create_docx_with_italic(path):
    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        "<w:body>"
        "<w:p>"
        "<w:r><w:t>Model ini menggunakan </w:t></w:r>"
        "<w:r><w:rPr><w:i/></w:rPr><w:t>machine learning</w:t></w:r>"
        "<w:r><w:t> pada dataset publik.</w:t></w:r>"
        "</w:p>"
        "</w:body>"
        "</w:document>"
    )
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", doc_xml.encode("utf-8"))


def test_check_italic_foreign_flags_upright_and_skips_italic_and_abstract():
    _, glos, _ = load_data()
    text = (
        "# Abstract\n"
        "This paper evaluates machine learning accuracy on a public dataset.\n\n"
        "# Pendahuluan\n"
        "Metode *machine learning* diuji pada dataset publik untuk mengukur accuracy.\n"
        "## Daftar Pustaka\n"
        "Wijaya, A. 2022. Machine Learning Dataset.\n"
    )
    findings = check_italic_foreign(text, glos)
    found_terms = {f["pola"].lower() for f in findings}
    assert "dataset" in found_terms
    assert "accuracy" in found_terms
    assert "machine learning" not in found_terms


def test_docx_and_tex_preserve_italic_markers(tmp_path):
    _, glos, _ = load_data()
    docx_path = tmp_path / "jurnal.docx"
    _create_docx_with_italic(docx_path)

    docx_text = read_docx_text(str(docx_path))
    assert "*machine learning*" in docx_text
    docx_findings = check_italic_foreign(docx_text, glos)
    docx_terms = {f["pola"].lower() for f in docx_findings}
    assert "machine learning" not in docx_terms
    assert "dataset" in docx_terms

    tex_raw = "Metode \\textit{deep learning} diuji pada baseline model.\n"
    tex_clean = strip_latex_zones(tex_raw)
    assert "*deep learning*" in tex_clean
    tex_findings = check_italic_foreign(tex_clean, glos)
    tex_terms = {f["pola"].lower() for f in tex_findings}
    assert "deep learning" not in tex_terms
    assert "baseline" in tex_terms


def test_cli_cek_miring_and_json(tmp_path):
    doc = tmp_path / "artikel.md"
    doc.write_text(
        "Penelitian ini memakai *deep learning* dengan framework baru.\n",
        encoding="utf-8",
    )
    audit_script = os.path.join(ROOT, "scripts", "audit.py")

    res = subprocess.run(
        [sys.executable, audit_script, str(doc), "--cek-miring"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "[Audit Cetak Miring:" in res.stdout
    assert "framework" in res.stdout
    assert "deep learning" not in res.stdout

    res_json = subprocess.run(
        [sys.executable, audit_script, str(doc), "--cek-miring", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    data = json.loads(res_json.stdout)
    assert len(data["italic_foreign"]) >= 1
    assert data["italic_foreign"][0]["pola"] == "framework"
