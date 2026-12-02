# Batch Siklus 69–71: Jurnal OpenAlex (`JP-BSI`, `Bahtera Indonesia`, `KEMBARA`, `PARAMASASTRA`, Kunjana Rahardi) & EYD V / KBBI (`970 -> 1.000` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 69, 70, dan 71** (`+30` kaidah, mencapai **1.000 entri**).

---

## 1. Sumber Jurnal & Monograf OpenAlex (`[telaah]`, +6 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `JPB-001` | M. Lukman Leksono (*JP-BSI* Vol. 4 No. 2, Sep. 2019, hlm. 116–120, DOI `10.26737/jp-bsi.v4i2.1106`) | 247 kesalahan PUEBI pada 10 makalah & laporan praktikum mahasiswa IT: tanda baca (`Tabel 1.`, koma perincian/`tetapi`/`Oleh karena itu,`, `di-hack`), `di-`/`ke`/`antar-`, kapital/miring (`big data`) | `humanizer-id-skripsi-kampus` |
| `BHT-001` | Nana Triana Winata (*Bahtera Indonesia* Vol. 4 No. 2, 2019, hlm. 115–121) & Lilis Amaliah Rosdiana (*Bahtera Indonesia* Vol. 5 No. 1, 2020, hlm. 1–11) | Kesalahan ejaan berita daring (`Detikcom`) & 25 makalah mahasiswa: cetak miring istilah asing/nama ilmiah, `S-1`/`S-2`, gelar (`dr.`, `Sp.P(K)`), `pukul`, `non-`, angka awal kalimat, `di` vs `di-` | `humanizer-id-jurnalistik-media` |
| `KMB-001` | Ilmatus Sa'diyah (*KEMBARA* Vol. 8 No. 2, Okt. 2022, hlm. 255–271, DOI `10.22219/kembara.v8i2.22282`) | 211 kesalahan tulis peserta LPDP: sintaksis 67% (`namun`/`apabila...maka`/`bukan...melainkan`/`di mana`), ejaan 21% (serapan, `pascasarjana`, `kusangka`, `S-2`/`S-3`), morfologi 12% (`memorakporandakan`, `menyerah`, `tersebut` vs `itu`) | `humanizer-id-skripsi-kampus` |
| `PRM-001` | Muhammad Arif Firmansyah (*PARAMASASTRA* Vol. 8 No. 1, Mar. 2021, hlm. 46–59, DOI `10.26740/paramasastra.v8n1.p46-59`) | Pembedaan interferensi (fonologi/morfologi/sintaksis/semantik tak baku) vs integrasi bahasa berterima dengan tolok ukur kamus bahasa penerima (KBBI & EYD V) | `humanizer-id-diksi-istilah` |
| `KJN-001` | Dr. R. Kunjana Rahardi, M.Hum., *Penyuntingan Bahasa Indonesia untuk Karang-Mengarang* (2009, Erlangga; Kemenkumham `EC00201943600` / `000144145`; dikutip di *Taktis Menyunting BRIN*, hlm. 97, 219) | Penyuntingan terpadu (bentuk kata, diksi denotatif vs konotatif asosiatif, kalimat efektif, kepaduan paragraf, ejaan) tanpa pemangkasan mekanis | `humanizer-id-naskah-resmi` |
| `SUN-001` | Fatimah Nur Rohiim, Ani Rakhmawati, & Kundharu Saddhono (*Bahtera Indonesia* Vol. 10 No. 2, Sep. 2025, hlm. 485–494, DOI `10.31943/bi.v10i2.1156`) | Kesalahan pracetak penerbitan buku: salah ketik/spasi, kata takbaku non-KBBI VI, penghapusan koma sebelum *sehingga*/*karena*/*maka*/*bahwa*, pembubuhan koma sebelum *tetapi*/*padahal*, dan pemiringan istilah asing | `humanizer-id-naskah-resmi` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-218` s.d. `EYD-241`, +24 entri)

Seluruh 24 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada `tests/corpus_negative.json` maupun seluruh `examples/*.md`):

- **Huruf A–G (`EYD-218`..`EYD-225`, Siklus 69):** `alpokat` → `avokad`, `bonyor` → `bonyok`, `cinteng` → `centeng`, `dhaif` → `daif`, `eksportir` → `pengekspor`, `fardhu` → `fardu`, `ghibah` → `gibah`, `gurinda` → `gerinda`.
- **Huruf H–N (`EYD-226`..`EYD-233`, Siklus 70):** `hilap` → `khilaf`, `kempes` → `kempis`, `korum` → `kuorum`, `lembik` → `lembek`, `mampet` → `mampat`, `mupakat` → `mufakat`, `musykil` → `muskil`, `nadar` → `nazar`.
- **Huruf O–Z (`EYD-234`..`EYD-241`, Siklus 71):** `rangsel` → `ransel`, `sepion` → `spion`, `sungsum` → `sumsum`, `switer` → `sweter`, `telegrap` → `telegraf`, `terompet` → `trompet`, `upuk` → `ufuk`, `zohor` → `zuhur`.
