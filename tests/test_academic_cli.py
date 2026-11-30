"""Pengujian fitur akademik CLI: --cek-sitasi, --score, dan --json."""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from humanizer_id.academic import check_citations, compute_readiness_score
from humanizer_id.engine import audit_text, load_data


def test_check_citations_detects_missing_uncited_and_mixed():
    sample = (
        "Menurut Wijaya (2022), metode ini akurat. "
        "Temuan sejalan dilaporkan oleh Pratama et al. (2021) dan Sari dkk. (2020).\n\n"
        "## Daftar Pustaka\n"
        "Wijaya, A. 2022. Evaluasi Sistem. Jakarta: Penerbit.\n"
        "Santoso, B. 2019. Panduan Data. Bandung: Pustaka.\n"
    )
    res = check_citations(sample)
    assert res["has_bibliography"] is True
    assert res["in_text_count"] == 3
    assert res["bibliography_count"] == 2
    assert "Pratama (2021)" in res["missing_in_bibliography"]
    assert "Sari (2020)" in res["missing_in_bibliography"]
    assert "Santoso (2019)" in res["uncited_in_bibliography"]
    assert res["mixed_etal_dkk"] is True


def test_compute_readiness_score_clean_vs_noisy():
    kalke, glosarium, kampus = load_data()
    clean_text = (
        "Penelitian ini mengukur akurasi klasifikasi pada seribu sampel teks. "
        "Pengujian menghasilkan nilai F1 sebesar 91,4% dengan waktu proses 12 ms."
    )
    noisy_text = (
        "Di era digital yang berkembang dengan sangat pesat saat ini, "
        "peneliti melakukan implementasi metode untuk menguji performa cache database "
        "yang memegang peranan yang sangat krusial pada server backend."
    )
    clean_score = compute_readiness_score(clean_text, audit_text(clean_text, kalke, glosarium, kampus))
    noisy_score = compute_readiness_score(noisy_text, audit_text(noisy_text, kalke, glosarium, kampus))
    assert clean_score["score"] > noisy_score["score"]
    assert clean_score["grade"] == "SIAP SUBMIT / BIMBINGAN"


def test_cli_cek_sitasi_score_and_json(tmp_path):
    doc = tmp_path / "artikel.md"
    doc.write_text(
        "Peneliti melakukan implementasi metode (Wijaya, 2022) dan (Budi, 2021).\n\n"
        "Daftar Pustaka\n"
        "Wijaya, A. 2022. Metode Baru.\n",
        encoding="utf-8",
    )
    audit_script = os.path.join(ROOT, "scripts", "audit.py")

    res_text = subprocess.run(
        [sys.executable, audit_script, str(doc), "--cek-sitasi", "--score"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "[Audit Sitasi:" in res_text.stdout
    assert "Budi (2021)" in res_text.stdout
    assert "[Skor Kesiapan Akademik:" in res_text.stdout

    res_json = subprocess.run(
        [sys.executable, audit_script, str(doc), "--cek-sitasi", "--score", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    data = json.loads(res_json.stdout)
    assert data["total_findings"] >= 1
    assert "citations" in data
    assert "Budi (2021)" in data["citations"]["missing_in_bibliography"]
    assert "score" in data
    assert 0 <= data["score"]["score"] <= 100
