# Batch Siklus 79–81: Jurnal OpenAlex (`Tanda Baca`, `Huruf Kapital`, `Penulisan Teks`) & EYD V / KBBI (`1.070 -> 1.100` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 79, 80, dan 81** (`+30` kaidah, mencapai **1.100 entri**).

---

## 1. Sumber Jurnal OpenAlex (`[telaah]`, +6 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `TDB-001` | Desti Alvi Yunita, Dendy Sugono, & Mamik Suendarti (*Diskursus* Vol. 3 No. 2, Ags. 2020, hlm. 121–129) | Pembalikan fungsi tanda titik (`.`) di tengah kalimat dan koma (`,`) di akhir kalimat, tanda hubung kata ulang, serta kosakata baku (`salat`, `musala`) | `humanizer-id-ejaan-morfologi` |
| `KHD-001` | Faatulo Gulo, Askarman Laia, & Kalvintinus Ndruru (*KOHESI* Vol. 2 No. 2, 2022, hlm. 1–13) & Siriakus Amajihono (*KOHESI* Vol. 2 No. 2, 2022, hlm. 1–12) | Pemenggalan kalimat oleh tanda titik sebelum konjungsi atau setelah angka tahun (`tahun 1945.`), koma setelah `karena,`, reduplikasi `*xx/*2x`, serta petik/tanda seru nonfungsional | `humanizer-id-ejaan-morfologi` |
| `BSD-001` | Sri Mulyati (*Jurnal Basicedu* Vol. 6 No. 2, 2022, hlm. 2495–2504, DOI `10.31004/basicedu.v6i2.2395`) | Koma di belakang penghubung antarkalimat (`Oleh karena itu,`, `Kemudian,`), koma anak-induk kalimat, kapitalisasi hari/geografi/orang, dan kata ulang berhubung | `humanizer-id-ejaan-morfologi` |
| `JSP-001` | Risa Rusanti, Irfai Fathurohman, & Ika Ari Pratiwi (*JISIP* Vol. 6 No. 2, Maret 2022, hlm. 3995–4001) | Kapitalisasi nama orang/instansi (`SDN`)/geografi/bulan, pembersihan kapitalisasi liar di tengah kalimat, tanda titik akhir, dan koma keterangan/perincian | `humanizer-id-ejaan-morfologi` |
| `IJO-001` | Ana Mariana Purnamasari dkk. (*IJOEE* Vol. 1 No. 1, 2019, hlm. 13–23) & Vivi Rulviana (*JTLR* Vol. 2 No. 1, 2020, hlm. 1–6) | 403 kesalahan kapital tengah kalimat & nama diri/tempat/lembaga, serta 72 kesalahan tanda titik/koma (`hari Sabtu. 12 Januari 2019`) | `humanizer-id-ejaan-morfologi` |
| `MNT-001` | Robertus Adi Sarjono Owon (*JINoP* Vol. 3 No. 1, Mei 2017, hlm. 528–541) & Novialita Angga Wiratama dkk. (*Jurnal Basicedu* Vol. 6 No. 3, 2022, hlm. 3428–3434) | Struktur lintas genre teks (observasi, eksposisi, eksplanasi, deskripsi), pengamatan indrawi pramenulisan, dan tahap verifikasi/revisi pascapenulisan (`di` vs `di-`, titik akhir) | `humanizer-id-pendidikan-ajar` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-297` s.d. `EYD-320`, +24 entri)

Seluruh 24 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada `tests/corpus_negative.json` maupun seluruh `examples/*.md`):

- **Huruf A–G (`EYD-297`..`EYD-304`, Siklus 79):** `abadiat` → `abadiah`, `biskop` → `uskup`, `cegas` → `cergas`, `cingcau` → `cincau`, `cowek` → `cobek`, `emrat` → `embrat`, `gemelai` → `gemulai`, `guntai` → `gontai`.
- **Huruf H–N (`EYD-305`..`EYD-312`, Siklus 80):** `kadaluwarsa` → `kedaluwarsa`, `kokoh` → `kukuh`, `kriterium` → `kriteria`, `mandur` → `mandor`, `mateng` → `matang`, `milioner` → `miliuner`, `musola` → `musala`, `nakoda` → `nakhoda`.
- **Huruf O–Z (`EYD-313`..`EYD-320`, Siklus 81):** `sekering` → `sekring`, `selender` → `silinder`, `spakbor` → `sepatbor`, `sakaratulmaut` → `sakratulmaut`, `syaikh` → `syekh`, `tekebur` → `takabur`, `tembekar` → `tembikar`, `tengkolak` → `tengkulak`.
