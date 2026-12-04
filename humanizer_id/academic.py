"""Analisis akademik: audit konsistensi sitasi/daftar pustaka dan skor kesiapan naskah."""

import re
from .report import klasifikasi_prioritas

_BIB_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\d+(?:\.\d+)*\.?\s+)?(daftar\s+pustaka|referensi|references|bibliography|daftar\s+rujukan)\s*$",
    re.IGNORECASE,
)
_ENGLISH_SECTION_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:abstract|english\s+abstract|keywords)\s*:?\s*$",
    re.IGNORECASE,
)
_ANY_HEADING_RE = re.compile(r"^\s*#{1,6}\s+\S")

_ITALIC_OR_CODE_SPAN_RE = re.compile(r"`[^`\n]+`|\*[^*\n]+\*|_[^_\n]+_|https?://\S+")

# Istilah bahasa Inggris akademik/riset/TI umum yang belum diserap ke KBBI dan wajib cetak miring
_ENGLISH_ACADEMIC_TERMS = [
    "machine learning", "deep learning", "reinforcement learning", "supervised learning",
    "unsupervised learning", "transfer learning", "feature extraction", "feature selection",
    "loss function", "activation function", "cross-validation", "fine-tuning",
    "zero-shot", "few-shot", "state-of-the-art", "ablation study", "case study",
    "literature review", "systematic review", "meta-analysis", "control group",
    "open-source", "real-time", "end-to-end", "black-box", "white-box",
    "dataset", "framework", "preprocessing", "postprocessing", "overfitting",
    "underfitting", "hyperparameter", "embedding", "tokenizer", "transformer",
    "pipeline", "workflow", "baseline", "benchmark", "throughput", "latency",
    "scalability", "reliability", "usability", "accuracy", "precision", "recall",
    "training", "testing", "validation", "clustering", "classification", "regression",
    "software", "hardware", "middleware", "interface", "backend", "frontend",
    "deployment", "database", "cache", "server", "client", "cloud", "storage",
    "feedback", "stakeholder", "questionnaire", "interview", "sampling", "outcome",
    "treatment", "trial", "random", "epoch", "batch", "user", "query",
]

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


def check_italic_foreign(text: str, glosarium_dict: dict | None = None) -> list[dict]:
    """Deteksi istilah bahasa Inggris/asing non-KBBI yang masih ditulis tegak (belum *italic*)."""
    term_map: dict[str, list[str]] = {}
    for term in _ENGLISH_ACADEMIC_TERMS:
        term_map[term.lower()] = []

    if glosarium_dict:
        for domain_data in glosarium_dict.get("bidang", {}).values():
            for item in domain_data.get("istilah", []):
                raw = item.get("asing", "").split("(")[0].strip()
                if len(raw) >= 3 and not (raw.isupper() and len(raw) <= 5):
                    key = raw.lower()
                    padanan = item.get("padanan", [])
                    if isinstance(padanan, str):
                        padanan = [padanan]
                    term_map.setdefault(key, [])
                    for p in padanan:
                        if p not in term_map[key]:
                            term_map[key].append(p)

    sorted_terms = sorted(term_map.keys(), key=len, reverse=True)
    compiled = [
        (t, re.compile(rf"(?<!\w){re.escape(t)}(?!\w)", re.IGNORECASE))
        for t in sorted_terms
    ]

    findings: list[dict] = []
    in_code = False
    in_bib = False
    in_english_section = False

    for line_idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not stripped:
            continue
        if _BIB_HEADING_RE.match(stripped):
            in_bib = True
            continue
        if in_bib:
            continue
        if _ENGLISH_SECTION_HEADING_RE.match(stripped):
            in_english_section = True
            continue
        if in_english_section and _ANY_HEADING_RE.match(stripped):
            in_english_section = False
        if in_english_section:
            continue

        # Abaikan rentang yang sudah *miring*, _miring_, `kode`, atau URL
        masked = _ITALIC_OR_CODE_SPAN_RE.sub(lambda m: " " * len(m.group(0)), line)
        matched_spans: list[tuple[int, int]] = []
        seen_terms_line: set[str] = set()

        for term_key, rgx in compiled:
            for m in rgx.finditer(masked):
                s, e = m.span()
                if any(not (e <= ms or s >= me) for ms, me in matched_spans):
                    continue
                matched_text = m.group(0)
                # Lewati singkatan kapital semua (mis. USER / API)
                if matched_text.isupper() and len(matched_text) <= 5:
                    continue
                if term_key in seen_terms_line:
                    continue
                seen_terms_line.add(term_key)
                matched_spans.append((s, e))

                suggestions = [f"*{matched_text}*"] + term_map.get(term_key, [])
                findings.append(
                    {
                        "baris": line_idx,
                        "kategori": "ejaan_cetak_miring",
                        "id": "EYD-MIRING",
                        "pola": matched_text,
                        "saran": suggestions,
                        "penjelasan": (
                            f"Istilah asing '{matched_text}' belum diserap resmi ke KBBI; "
                            "cetak miring (*italic*) sesuai EYD V atau gunakan padanan bahasa Indonesia."
                        ),
                        "kalimat": stripped,
                    }
                )

    return findings


def format_italic_report(findings: list[dict], filename: str = "") -> str:
    """Format ringkas hasil audit cetak miring istilah asing/Inggris."""
    label = filename or "Naskah"
    if not findings:
        return f"[Audit Cetak Miring: {label}]\n[✓] Seluruh istilah Inggris/asing terdeteksi sudah dicetak miring."

    lines = [f"[Audit Cetak Miring: {label}]"]
    for item in findings:
        saran = " / ".join(item["saran"])
        lines.append(f'L{item["baris"]} [MEDIUM|EYD-MIRING] "{item["pola"]}" -> {saran}')
    lines.append(f"Total: {len(findings)} istilah asing masih tegak (perlu *italic* atau padanan Indonesia).")
    return "\n".join(lines)


_COMMA_BEFORE_SUBORD_RE = re.compile(r",\s+(sehingga|bahwa)\b", re.IGNORECASE)
_INTERCLAUSE_NO_COMMA_RE = re.compile(
    r"(?:^|[.!?]\s+)(Oleh karena itu|Oleh sebab itu|Selain itu|Namun)\s+(?![,.:;—\-])([A-Za-zÀ-ÖØ-öø-ÿ])"
)
_CORRELATIVE_MAKA_RE = re.compile(
    r"\b(Jika|Apabila|Karena)\b[^.!?\n]{3,120},\s*maka\b", re.IGNORECASE
)
_EDU_DEGREE_NO_HYPHEN_RE = re.compile(
    r"\b(?:lulusan|jenjang|program|mahasiswa|pendidikan|gelar|tingkat|strata|kuliah|alumni|sarjana|magister|doktor)\s+(S[123])\b",
    re.IGNORECASE,
)


def check_punctuation_conjunctions(text: str) -> list[dict]:
    """Deteksi kesalahan tanda baca, konjungsi, dan jenjang pendidikan berbasis temuan jurnal EYD V."""
    findings: list[dict] = []
    in_code = False
    in_bib = False
    in_english_section = False

    for line_idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not stripped or stripped.startswith("#"):
            continue
        if _BIB_HEADING_RE.match(stripped):
            in_bib = True
            continue
        if in_bib:
            continue
        if _ENGLISH_SECTION_HEADING_RE.match(stripped):
            in_english_section = True
            continue
        if in_english_section and _ANY_HEADING_RE.match(stripped):
            in_english_section = False
        if in_english_section:
            continue

        masked = _ITALIC_OR_CODE_SPAN_RE.sub(lambda m: " " * len(m.group(0)), line)

        for m in _COMMA_BEFORE_SUBORD_RE.finditer(masked):
            conj = m.group(1)
            findings.append(
                {
                    "baris": line_idx,
                    "kategori": "tanda_baca_konjungsi",
                    "id": "SUN-001",
                    "pola": m.group(0),
                    "saran": [f" {conj}"],
                    "penjelasan": (
                        f"Konjungsi subordinatif '{conj}' tidak didahului tanda koma dalam kalimat tunggal/majemuk bertingkat standar."
                    ),
                    "kalimat": stripped,
                }
            )

        for m in _INTERCLAUSE_NO_COMMA_RE.finditer(masked):
            conj = m.group(1)
            findings.append(
                {
                    "baris": line_idx,
                    "kategori": "tanda_baca_konjungsi",
                    "id": "JPB-001",
                    "pola": conj,
                    "saran": [f"{conj},"],
                    "penjelasan": (
                        f"Ungkapan penghubung antarkalimat '{conj}' di awal kalimat wajib diikuti tanda koma sesuai EYD V."
                    ),
                    "kalimat": stripped,
                }
            )

        for m in _CORRELATIVE_MAKA_RE.finditer(masked):
            findings.append(
                {
                    "baris": line_idx,
                    "kategori": "tanda_baca_konjungsi",
                    "id": "SKP-001",
                    "pola": m.group(0),
                    "saran": [f"Hapus 'maka' atau '{m.group(1)}' agar tidak menggandakan konjungsi korelatif"],
                    "penjelasan": (
                        f"Hindari penggabungan '{m.group(1)} ..., maka ...' dalam satu kalimat karena mengaburkan klausa induk."
                    ),
                    "kalimat": stripped,
                }
            )

        for m in _EDU_DEGREE_NO_HYPHEN_RE.finditer(masked):
            deg = m.group(1)
            fixed_deg = f"{deg[0].upper()}-{deg[1]}"
            findings.append(
                {
                    "baris": line_idx,
                    "kategori": "tanda_baca_konjungsi",
                    "id": "BHT-001",
                    "pola": deg,
                    "saran": [fixed_deg],
                    "penjelasan": (
                        f"Singkatan jenjang pendidikan berangka ditulis dengan tanda hubung ('{fixed_deg}', bukan '{deg}')."
                    ),
                    "kalimat": stripped,
                }
            )

    return findings


def format_punctuation_report(findings: list[dict], filename: str = "") -> str:
    """Format ringkas hasil audit tanda baca, konjungsi, dan jenjang berangka."""
    label = filename or "Naskah"
    if not findings:
        return f"[Audit Tanda Baca & Konjungsi: {label}]\n[✓] Tidak ditemukan pelanggaran tanda baca/konjungsi."

    lines = [f"[Audit Tanda Baca & Konjungsi: {label}]"]
    for item in findings:
        saran = " / ".join(item["saran"])
        lines.append(f'L{item["baris"]} [MEDIUM|{item["id"]}] "{item["pola"]}" -> {saran}')
    lines.append(f"Total: {len(findings)} temuan tanda baca & konjungsi.")
    return "\n".join(lines)
