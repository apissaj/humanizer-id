"""Pengujian pembaca berkas .docx dan .tex (stdlib-only)."""

import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from humanizer_id.engine import audit_text, load_data
from humanizer_id.readers import read_document, read_docx_text, strip_latex_zones


def _create_minimal_docx(path, paragraphs):
    body_xml = "".join(
        f"<w:p><w:r><w:t>{p}</w:t></w:r></w:p>" for p in paragraphs
    )
    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{body_xml}</w:body>"
        "</w:document>"
    )
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", doc_xml.encode("utf-8"))


def test_read_docx_and_audit(tmp_path):
    docx_path = tmp_path / "skripsi.docx"
    _create_minimal_docx(
        docx_path,
        [
            "Penelitian ini melakukan implementasi metode baru.",
            "Pengukuran menghasilkan akurasi 94,2% pada dataset uji.",
        ],
    )

    text = read_docx_text(str(docx_path))
    lines = text.splitlines()
    assert len(lines) == 2
    assert "melakukan implementasi" in lines[0]

    content, doc_type = read_document(str(docx_path))
    assert doc_type == "docx"
    kalke, glosarium, kampus = load_data()
    findings = audit_text(content, kalke, glosarium, kampus)
    assert any(f["pola"] == "melakukan implementasi" for f in findings)


def test_strip_latex_preserves_lines_and_skips_math():
    tex = (
        "\\documentclass{article}\n"
        "\\begin{document}\n"
        "\\section{Pendahuluan}\n"
        "% komentar tidak diaudit: melakukan implementasi\n"
        "Peneliti melakukan implementasi metode \\cite{wijaya2022} dengan $x = 5$.\n"
        "\\begin{equation}\n"
        "y = cache + database\n"
        "\\end{equation}\n"
        "Pengukuran menunjukkan peningkatan signifikan.\n"
        "\\end{document}\n"
    )
    cleaned = strip_latex_zones(tex)
    lines = cleaned.split("\n")
    assert len(lines) == 10
    assert lines[2] == "Pendahuluan"
    assert lines[3] == ""
    assert "melakukan implementasi" in lines[4]
    assert "wijaya2022" not in lines[4]
    assert lines[6] == ""
    assert "peningkatan signifikan" in lines[8]


def test_cli_docx_and_tex_compact_and_write_guard(tmp_path):
    docx_path = tmp_path / "bab1.docx"
    _create_minimal_docx(docx_path, ["Peneliti melakukan implementasi sistem."])

    tex_path = tmp_path / "paper.tex"
    tex_path.write_text(
        "\\section{Metode}\nPeneliti melakukan implementasi sistem.\n",
        encoding="utf-8",
    )

    audit_script = os.path.join(ROOT, "scripts", "audit.py")

    res_docx = subprocess.run(
        [sys.executable, audit_script, str(docx_path), "--compact"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "melakukan implementasi" in res_docx.stdout

    res_tex = subprocess.run(
        [sys.executable, audit_script, str(tex_path), "--compact"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "L2" in res_tex.stdout
    assert "melakukan implementasi" in res_tex.stdout

    res_guard = subprocess.run(
        [sys.executable, audit_script, str(docx_path), "--fix", "--write"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res_guard.returncode == 1
    assert "--write belum didukung" in res_guard.stderr
