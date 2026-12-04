# Batch Siklus 75–77: Jurnal OpenAlex (`Morfologi`, `Surat Dinas`, `Laporan Kegiatan`, `Penyuntingan`) & EYD V / KBBI (`1.030 -> 1.060` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 75, 76, dan 77** (`+30` kaidah, total `1.030 -> 1.060` entri).

---

## 1. Sumber Jurnal OpenAlex (`[telaah]`, +6 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `IMJ-001` | Sari, Qoryah, & Aprilia (*Imajeri* Vol. 3 No. 1, 2020, hlm. 82–92) & Audina dkk. (*Al-Lahjah* Vol. 6 No. 1, 2023, hlm. 35–41) | Penghilangan prefiks `meN-`/`ber-` berita daring, gagal luluh KPST (*mempublikasikan*), salah alomorf/sufiks (*berkerja*, *tidurin*, *makan-makanan*) | `humanizer-id-ejaan-morfologi` |
| `LGR-001` | Apriwulan, Romania, & Restiana (*Lingua Rima* Vol. 10 No. 1, 2021, hlm. 65–70) & Annisa & Amalia (*Silampari Bisa* Vol. 5 No. 2, 2022, hlm. 252–270) | Kata takbaku fonologis baliho (*baso*, *telor*, *coklat*, *duren*, *jl*) serta penyingkatan morf nasal dan sufiks *-in* media sosial (*ngetik*, *nyari*, *disemangatin*) | `humanizer-id-ejaan-morfologi` |
| `WDB-001` | Ari Septiana, Agus Budi Santoso, & Muhammad Binur Huda (*Widyabastra* Vol. 08 No. 1, Juni 2020, hlm. 1–17) | Kesalahan ejaan (kapitalisasi, tanda titik nama/tanggal, kata depan), ketidakcermatan diksi, serta keparalelan, kehematan, dan kelogisan kalimat surat dinas kecamatan | `humanizer-id-surat-dinas` |
| `VSP-001` | Ifah Hanifah & Sun Suntini (*Visipena* Vol. 8 No. 1, 2017, hlm. 33–45) & Ayu Lestari dkk. (*JIM* Vol. 2 No. 1, April 2021, hlm. 1–11) | Tanda baca rincian & tanggal (`Senin/12` → `Senin, 12`), pemisahan kata majemuk (*kerja sama*, *terima kasih*), `di`/`ke`, dan frasa surat keterangan pada surat dinas pemda & sekolah | `humanizer-id-surat-dinas` |
| `ENG-001` | Misnawati (*Enggang* Vol. 2 No. 2, Juni 2022, hlm. 228–239) | Ketidakefektifan kalimat & ejaan laporan kegiatan (pemisahan *di Laksanakan*, kalke *yang mana*, titik koma `Nomor;`, kapitalisasi preposisi takarir) | `humanizer-id-naskah-resmi` |
| `SLP-001` | Syamsul Ghufron, Nafiah, & Suharmono Kasiyun (*SELAPARANG* Vol. 6 No. 1, 2022, hlm. 349–354) & Teng Berlianty & Agustima Balik (*Kertha Patrika* Vol. 40 No. 2, 2018, hlm. 99–111) | Prioritas penyuntingan kalimat berjenjang (gramatikal → kecermatan → kepaduan *aspek+agen+verba* & konjungsi korelatif) serta pelestarian kosakata daerah otentik dalam naskah resmi | `humanizer-id-naskah-resmi` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-266` s.d. `EYD-289`, +24 entri)

Seluruh 24 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada `tests/corpus_negative.json` maupun seluruh `examples/*.md`):

- **Huruf A–G (`EYD-266`..`EYD-273`, Siklus 75):** `aritmatika` → `aritmetika`, `baligh` → `balig`, `batalyon` → `batalion`, `berangkas` → `brankas`, `bernafas` → `bernapas`, `cencurut` → `celurut`, `diktatur` → `diktator`, `ghaib` → `gaib`.
- **Huruf H–N (`EYD-274`..`EYD-281`, Siklus 76):** `kopor` → `koper`, `korden` → `gorden`, `lantera` → `lentera`, `madarat` → `mudarat`, `mandiang` → `mendiang`, `masgul` → `masygul`, `mentua` → `mertua`, `nesan` → `nisan`.
- **Huruf O–Z (`EYD-282`..`EYD-289`, Siklus 77):** `risih` → `risi`, `ritmik` → `ritmis`, `salawat` → `selawat`, `sarakah` → `serakah`, `sudagar` → `saudagar`, `telenan` → `talenan`, `tengkurup` → `tengkurap`, `tentera` → `tentara`.
