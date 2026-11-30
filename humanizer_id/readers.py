"""Pembaca berkas dokumen (.docx dan .tex) berbasis 100% pustaka standar Python."""

import os
import re
import zipfile
import xml.etree.ElementTree as ET

_W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

_SKIP_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "eqnarray", "eqnarray*", "verbatim",
    "verbatim*", "lstlisting", "minted", "tikzpicture",
}

_PROSE_CMD_RE = re.compile(
    r"\\(?:section|subsection|subsubsection|paragraph|chapter|title|textbf|textit|emph|underline|caption)\*?\{([^{}]*)\}"
)
_HREF_RE = re.compile(r"\\href\{[^{}]*\}\{([^{}]*)\}")
_STRIP_WITH_ARG_RE = re.compile(
    r"\\(?:documentclass|usepackage|cite[pt]?|parencite|textcite|autocite|ref|eqref|pageref|label|url|includegraphics|bibliography|bibliographystyle|input|include|begin|end)\*?(?:\[[^\]]*\])?\{[^{}]*\}"
)
_INLINE_MATH_RE = re.compile(r"(?<!\\)\$[^$\n]+\$")
_COMMENT_RE = re.compile(r"(?<!\\)%.*$")


def read_docx_text(filepath: str) -> str:
    """Ekstrak teks paragraf dari berkas Word (.docx) tanpa dependensi eksternal."""
    if not zipfile.is_zipfile(filepath):
        raise ValueError(f"Berkas .docx tidak valid: {filepath}")

    with zipfile.ZipFile(filepath, "r") as zf:
        if "word/document.xml" not in zf.namelist():
            raise ValueError(f"Berkas .docx tidak memiliki word/document.xml: {filepath}")
        xml_bytes = zf.read("word/document.xml")

    root = ET.fromstring(xml_bytes)
    paragraphs = []
    for p_elem in root.iter(f"{_W_NS}p"):
        parts = []
        for elem in p_elem.iter():
            if elem.tag == f"{_W_NS}t" and elem.text:
                parts.append(elem.text)
            elif elem.tag in (f"{_W_NS}tab", f"{_W_NS}br"):
                parts.append(" ")
        text = "".join(parts).strip()
        if text:
            paragraphs.append(text)
    return "\n".join(paragraphs)


def strip_latex_zones(raw_text: str) -> str:
    """Bersihkan perintah, rumus, dan komentar LaTeX sambil menjaga nomor baris tetap utuh."""
    lines = raw_text.splitlines()
    out_lines = []
    in_skip_env = None
    in_display_math = False

    for line in lines:
        stripped = line.strip()

        if in_skip_env:
            if f"\\end{{{in_skip_env}}}" in stripped:
                in_skip_env = None
            out_lines.append("")
            continue

        if in_display_math:
            if "$$" in stripped:
                in_display_math = False
            out_lines.append("")
            continue

        if stripped.startswith("$$"):
            if stripped.count("$$") == 1:
                in_display_math = True
            out_lines.append("")
            continue

        begin_match = re.match(r"\\begin\{([^}]+)\}", stripped)
        if begin_match and begin_match.group(1) in _SKIP_ENVS:
            if f"\\end{{{begin_match.group(1)}}}" not in stripped:
                in_skip_env = begin_match.group(1)
            out_lines.append("")
            continue

        cleaned = _COMMENT_RE.sub("", line)
        cleaned = _HREF_RE.sub(r"\1", cleaned)
        for _ in range(3):
            cleaned = _PROSE_CMD_RE.sub(r"\1", cleaned)
        cleaned = _STRIP_WITH_ARG_RE.sub(" ", cleaned)
        cleaned = _INLINE_MATH_RE.sub(" ", cleaned)
        cleaned = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", cleaned)
        cleaned = cleaned.replace("{", "").replace("}", "")
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
        out_lines.append(cleaned)

    return "\n".join(out_lines)


def read_tex_text(filepath: str) -> str:
    """Baca berkas LaTeX (.tex) dan ekstrak teks prosa dengan nomor baris terjaga."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    return strip_latex_zones(raw)


def read_document(filepath: str) -> tuple[str, str]:
    """Baca berkas .docx, .tex, atau teks/markdown biasa. Mengembalikan (konten, tipe)."""
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".docx":
        return read_docx_text(filepath), "docx"
    if ext == ".tex":
        return read_tex_text(filepath), "tex"
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read(), "text"
