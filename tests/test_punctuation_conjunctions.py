import json
import subprocess
import sys
from pathlib import Path

from humanizer_id import check_punctuation_conjunctions

ROOT = Path(__file__).resolve().parent.parent


def test_detects_comma_before_subordinating_conjunction():
    text = "Penelitian ini selesai, sehingga hasilnya dapat dipublikasikan, bahwa data itu sah."
    findings = check_punctuation_conjunctions(text)
    ids = [f["id"] for f in findings]
    assert ids.count("SUN-001") == 2


def test_detects_interclause_conjunction_missing_comma():
    text = "Data telah divalidasi. Oleh karena itu tim segera menyusun laporan. Namun hasilnya belum final."
    findings = check_punctuation_conjunctions(text)
    ids = [f["id"] for f in findings]
    assert ids.count("JPB-001") == 2


def test_detects_correlative_maka_and_degree_without_hyphen():
    text = "Jika metode ini diterapkan, maka lulusan S1 dan mahasiswa S2 dapat memakainya."
    findings = check_punctuation_conjunctions(text)
    ids = [f["id"] for f in findings]
    assert "SKP-001" in ids
    assert ids.count("BHT-001") == 2


def test_skips_code_blocks_headings_and_negative_corpus():
    sample = (
        "# Oleh karena itu bab ini penting\n\n"
        "```python\n"
        "# Jika x, maka y\n"
        "bucket = 'S3'\n"
        "```\n\n"
        "Oleh karena itu, layanan S-1 tetap berjalan sehingga lulusan S-1 siap bekerja.\n"
    )
    assert check_punctuation_conjunctions(sample) == []

    corpus = json.loads((ROOT / "tests" / "corpus_negative.json").read_text(encoding="utf-8"))
    for sentence in corpus:
        assert check_punctuation_conjunctions(sentence) == [], f"False positive on: {sentence}"


def test_cli_cek_tanda_baca_json(tmp_path):
    doc = tmp_path / "uji.md"
    doc.write_text(
        "Oleh karena itu mahasiswa S1 menulis laporan, sehingga hasilnya rapi.\n",
        encoding="utf-8",
    )
    proc = subprocess.run(
        [sys.executable, "-m", "humanizer_id.cli", str(doc), "--cek-tanda-baca", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(proc.stdout)
    assert "punctuation_conjunctions" in payload
    ids = {f["id"] for f in payload["punctuation_conjunctions"]}
    assert {"JPB-001", "BHT-001", "SUN-001"}.issubset(ids)
