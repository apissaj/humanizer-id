# Aturan Wajib Siklus Bedah Buku & Penambahan Kaidah (`humanizer-id`)

Setiap kali melakukan siklus bedah buku / modul resmi dan menambahkan kaidah baru ke `humanizer-id`, **WAJIB** menyelesaikan seluruh daftar periksa berikut sebelum commit/push:

1. **Dataset JSON (2 salinan identik):**
   - Tambahkan entri ke `data/kalke-indonesia.json` (perbarui `total_entri` & `metadata.total_entri`).
   - Salin identik ke `humanizer_id/data/kalke-indonesia.json`.
2. **Dokumentasi Rujukan & Changelog:**
   - Buat/perbarui berkas rujukan di `references/<nama-modul>.md`.
   - Catat perubahan di `CHANGELOG.md` di bawah `## [Belum dirilis]`.
3. **Sinkronisasi Sub-Skill (`skills/*/SKILL.md`) — TIDAK BOLEH TERLEWAT:**
   - Masukkan ringkasan kaidah baru (terutama seluruh kaidah `[telaah]` non-regex dan kelompok kaidah leksikal baru) ke sub-skill yang relevan di `skills/*/SKILL.md` (mis. `humanizer-id-ejaan-morfologi`, `humanizer-id-wacana-retorika`, `humanizer-id-jurnalistik-media`, `humanizer-id-skripsi-kampus`, `humanizer-id-esai-konten-digital`, dll.) agar agen AI langsung menerapkannya saat menyunting.
4. **Verifikasi & Sinkronisasi Lokal:**
   - Jalankan `python work/status.py`, `python tests/test_benchmark.py`, dan `pytest -q`.
   - Commit, `git push origin main`, dan sinkronkan skill lokal Antigravity via `humanizer_id.installer.install`.
