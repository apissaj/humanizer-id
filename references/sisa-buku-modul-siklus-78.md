# Siklus 78: Penuntasan Sisa Koleksi `books/` (UNJA, KD 3.16 Puisi, Diklat PTK) & EYD V / KBBI (`1.060 -> 1.070` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 78** (`+10` kaidah, total `1.060 -> 1.070` entri).

---

## 1. Sumber Buku & Modul Primer (`[telaah]`, +3 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `UNJ-001` | Dr. Drs. H. Eko Kuntarto, M.Pd., M.Comp.Eng., *Materi Kuliah Bahasa Indonesia untuk Perguruan Tinggi* (Universitas Jambi, Modul 5–7, hlm. 128–171) | Keutuhan alinea minimal 2 kalimat, larangan `dll.` dan `yang` sebelum predikat, urutan pasif `aspek + agen + verba`, penghilangan persona penulis, pembedaan *metode* vs *teknik*, dan *Prakata* vs *Kata Pengantar* | `humanizer-id-skripsi-kampus` |
| `KDX-001` | Foy Ario, M.Pd., *Mendalami Puisi: Modul Bahasa Indonesia Kelas X KD 3.16 & 4.16* (Direktorat SMA Kemendikbud, 2020, hlm. 4–23) | Pemisahan *suasana*, *tema*, dan *makna/amanat* puisi beserta bukti kutipan larik dalam uraian argumentatif, serta penjedaan `/` & `//`, artikulasi, dan intonasi | `humanizer-id-pendidikan-ajar` |
| `MKT-001` | Tim Pusdiklat Pegawai Kemendikbud, *Modul Diklat Penyusunan Karya Tulis Ilmiah (Penelitian Tindakan Kelas): Modul 3–4* (hlm. 99–103, 135–161) | 6 unsur judul PTK, abstrak 1 paragraf 100–250 kata, kalimat tunggal langsung-positif tanpa istilah lokal tak terdefinisi, ejaan (*sistematika*, *teknik*, *praktik*), dan daftar pustaka alfabetis tanpa gelar | `humanizer-id-skripsi-kampus` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-290` s.d. `EYD-296`, +7 entri)

Seluruh 7 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada `tests/corpus_negative.json` maupun seluruh `examples/*.md`):

- `rematisme` → `rematik` (`EYD-290`)
- `sekema` → `skema` (`EYD-291`)
- `selederi` → `seledri` (`EYD-292`)
- `sensur` → `sensor` (`EYD-293`)
- `sentimentil` → `sentimental` (`EYD-294`)
- `teraweh` → `tarawih` (`EYD-295`)
- `tragik` → `tragis` (`EYD-296`)
