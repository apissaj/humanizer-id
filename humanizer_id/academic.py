"""Analisis akademik: audit konsistensi sitasi/daftar pustaka dan skor kesiapan naskah."""

import re
from .report import klasifikasi_prioritas

_BIB_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\d+(?:\.\d+)*\.?\s+)?(daftar\s+pustaka|referensi|references|bibliography|daftar\s+rujukan)\s*$",
    re.IGNORECASE,
)

# Tangkap sitasi nama-tahun: (Wijaya, 2022), (Pratama & Sari, 2021; Budi, 2020), atau Wijaya (2022)
_PAREN_CITE_RE = re.compile(r"\(([^()]{2,120}?\b(?:19|20)\d{2}[a-z]?[^()]*)\)")
_NARRATIVE_CITE_RE = re.compile(r"\b([A-Z][A-Za-zÀ-ÖØ-öø-ÿ'\-]+(?:\s+(?:dkk\.|et\s+al\.))?)\s*\(((?:19|20)\d{2}[a-z]?)\)")
_SINGLE_CITE_PART_RE = re.compile(r"([A-Z][A-Za-zÀ-ÖØ-öø-ÿ'\-]+)[^;()]*?\b((?:19|20)\d{2}[a-z]?)")
_YEAR_RE = re.compile(r"\b((?:19|20)\d{2}[a-z]?)\b")
_BIB_SURNAME_RE = re.compile(r"^\s*(?:[-*]|\[\d+\]|\d+\.)?\s*([A-Z][A-Za-zÀ-ÖØ-öø-ÿ'\-]+)")

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def _split_body_and_bibliography(text: str) -> tuple[str, str]:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if _BIB_HEADING_RE.match(line):
            return "\n".join(lines[:idx]), "\n".join(lines[idx + 1 :])
    return text, ""


def _extract_intext_citations(body: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()

    for m in _NARRATIVE_CITE_RE.finditer(body):
        surname = m.group(1).split()[0].rstrip(",").lower()
        year = m.group(2).lower()
        key = (surname, year)
        if key not in seen:
            seen.add(key)
            found.append(key)

    for m in _PAREN_CITE_RE.finditer(body):
        inner = m.group(1)
        for seg in re.split(r";", inner):
            part = _SINGLE_CITE_PART_RE.search(seg)
            if part:
                surname = part.group(1).rstrip(",").lower()
                year = part.group(2).lower()
                key = (surname, year)
                if key not in seen:
                    seen.add(key)
                    found.append(key)

    return found


def _extract_bib_entries(bib_text: str) -> list[tuple[str, str, str]]:
    entries: list[tuple[str, str, str]] = []
    for raw_line in bib_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        sm = _BIB_SURNAME_RE.match(line)
        ym = _YEAR_RE.search(line)
        if sm and ym:
            entries.append((sm.group(1).rstrip(",").lower(), ym.group(1).lower(), line))
    return entries


def check_citations(text: str) -> dict:
    """Audit konsistensi sitasi in-text vs Daftar Pustaka serta gaya et al./dkk."""
    body, bib_text = _split_body_and_bibliography(text)
    in_text = _extract_intext_citations(body)
    bib_entries = _extract_bib_entries(bib_text)

    bib_keys = {(s, y) for s, y, _ in bib_entries}
    in_text_keys = set(in_text)

    missing_in_bib = [f"{s.title()} ({y})" for s, y in in_text if (s, y) not in bib_keys]
    uncited_in_bib = [
        f"{s.title()} ({y})" for s, y, _ in bib_entries if (s, y) not in in_text_keys
    ]

    has_etal = bool(re.search(r"\bet\s+al\.", text, re.IGNORECASE))
    has_dkk = bool(re.search(r"\bdkk\.", text, re.IGNORECASE))
    mixed_etal_dkk = has_etal and has_dkk

    return {
        "has_bibliography": bool(bib_text.strip()),
        "in_text_count": len(in_text),
        "bibliography_count": len(bib_entries),
        "missing_in_bibliography": missing_in_bib,
        "uncited_in_bibliography": uncited_in_bib,
        "mixed_etal_dkk": mixed_etal_dkk,
    }


def format_citation_report(result: dict, filename: str = "") -> str:
    """Format ringkas hasil audit konsistensi sitasi."""
    label = filename or "Naskah"
    lines = [f"[Audit Sitasi: {label}]"]
    lines.append(
        f"Sitasi teks: {result['in_text_count']} | Entri Daftar Pustaka: {result['bibliography_count']}"
    )
    if not result["has_bibliography"]:
        lines.append("[!] Bagian 'Daftar Pustaka / Referensi' tidak ditemukan.")
    if result["missing_in_bibliography"]:
        lines.append(
            "[HIGH] Sitasi di teks hilang di Daftar Pustaka: "
            + ", ".join(result["missing_in_bibliography"])
        )
    if result["uncited_in_bibliography"]:
        lines.append(
            "[MEDIUM] Entri Daftar Pustaka tidak dikutip di teks: "
            + ", ".join(result["uncited_in_bibliography"])
        )
    if result["mixed_etal_dkk"]:
        lines.append(
            "[MEDIUM] Gaya singkatan penulis majemuk bercampur ('et al.' dan 'dkk.'); pilih satu secara konsisten."
        )
    if (
        result["has_bibliography"]
        and not result["missing_in_bibliography"]
        and not result["uncited_in_bibliography"]
        and not result["mixed_etal_dkk"]
    ):
        lines.append("[✓] Konsistensi sitasi dan Daftar Pustaka bersih.")
    return "\n".join(lines)


def compute_readiness_score(text: str, findings: list[dict]) -> dict:
    """Hitung skor kesiapan naskah akademik (0-100) beserta metrik keterbacaan."""
    words = re.findall(r"\b\w+\b", text, re.UNICODE)
    word_count = len(words)

    raw_sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text) if re.search(r"[a-zA-Z0-9]", s)]
    sent_lengths = [len(re.findall(r"\b\w+\b", s, re.UNICODE)) for s in raw_sentences]
    sent_lengths = [n for n in sent_lengths if n > 0]

    sentence_count = len(sent_lengths)
    avg_sentence_words = round(sum(sent_lengths) / sentence_count, 1) if sentence_count else 0.0
    long_sentences = sum(1 for n in sent_lengths if n > 30)

    counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for item in findings:
        prio = klasifikasi_prioritas(item["kategori"])
        counts[prio] = counts.get(prio, 0) + 1

    per_100 = round((len(findings) / word_count) * 100, 2) if word_count else 0.0

    # Penalti proporsional terhadap kerapatan temuan (per 100 kata) dan kalimat >30 kata
    norm = max(word_count / 100.0, 1.0)
    penalty = (
        (counts["HIGH"] * 6.0 + counts["MEDIUM"] * 3.0 + counts["LOW"] * 1.5) / norm
        + (long_sentences * 1.5) / norm
    )
    score = max(0, min(100, round(100 - penalty)))

    if score >= 85:
        grade = "SIAP SUBMIT / BIMBINGAN"
    elif score >= 65:
        grade = "PERLU SUNTING RINGAN"
    else:
        grade = "PERLU REVISI MENDALAM"

    return {
        "score": score,
        "grade": grade,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "avg_sentence_words": avg_sentence_words,
        "long_sentences_gt30": long_sentences,
        "total_findings": len(findings),
        "findings_per_100_words": per_100,
        "priorities": counts,
    }


def format_score_report(metrics: dict, filename: str = "") -> str:
    """Format ringkas rapor kesiapan naskah akademik."""
    label = filename or "Naskah"
    p = metrics["priorities"]
    return "\n".join(
        [
            f"[Skor Kesiapan Akademik: {label}]",
            f"Skor: {metrics['score']}/100 ({metrics['grade']})",
            (
                f"Kata: {metrics['word_count']} | Kalimat: {metrics['sentence_count']} "
                f"| Rata-rata panjang: {metrics['avg_sentence_words']} kata/kalimat "
                f"(>30 kata: {metrics['long_sentences_gt30']})"
            ),
            (
                f"Temuan: {metrics['total_findings']} ({metrics['findings_per_100_words']}/100 kata) "
                f"[HIGH={p['HIGH']}, MEDIUM={p['MEDIUM']}, LOW={p['LOW']}]"
            ),
        ]
    )
