# Batch Siklus 72–74: Jurnal OpenAlex (`Skripsi`, `Diksi`, `Gaya Media Sosial`, `Bahasa Jurnalistik`) & EYD V / KBBI (`1.000 -> 1.030` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 72, 73, dan 74** (`+30` kaidah, total `1.000 -> 1.030` entri).

---

## 1. Sumber Jurnal OpenAlex (`[telaah]`, +6 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `SKP-001` | Intan Wirastuti (Skripsi FKIP UMS, 2013, hlm. xii) & Lasenna Siallagan dkk. (*IRJE* Vol. 4 No. 4, 2024, hlm. 3068–3071) | Dominasi kesalahan kata takbaku (47,83%), serapan mentah (*literature*), bentuk terikat terpisah (*pra survey*, *non formal*), tanda baca, huruf kecil setelah titik, dan konjungsi ganda *Karena ..., maka ...* pada skripsi | `humanizer-id-skripsi-kampus` |
| `PND-001` | Candra Ronitua Gultom, Berman Hutahaean, & Liana (*PENDISTRA* Vol. 7 No. 1, Juni 2024, hlm. 89–93) | 132 kesalahan sintaksis pada skripsi: 39 kesalahan frasa (pengulangan berlebihan, kata tak lengkap, preposisi) & 93 kesalahan kalimat (huruf miring/kapital, tanda baca, analogi, kalimat tak lengkap) | `humanizer-id-skripsi-kampus` |
| `DKS-001` | Mokh. Yahya, Andayani, & Kundharu Saddhono (*KREDO* Vol. 1 No. 2, April 2018, hlm. 53–70) & Alya Puteri Noordiniyah dkk. (*JRPP* Vol. 4 No. 2, Des. 2021, hlm. 302–313) | Kolokasi verba-objek, kesejajaran kelas kata, peluluhan afiks (*memublikasikan*), hukum DM, reduplikasi pleonastis (*para dewa ... makhluk-makhluk*), dan kapitalisasi geografi | `humanizer-id-diksi-istilah` |
| `NSA-001` | Umi Kholifah & Atiqa Sabardila (*NUSA* Vol. 15 No. 3, Ags. 2020, hlm. 352–364) & Sri Kurnia Hastuti Sebayang & Anita Soleha Sofyan (*Serunai* Vol. 16 No. 1, Feb. 2019, hlm. 49–57) | Pembersihan ejaan gaul/alay, pengulangan huruf emosional, afiksasi lisan (*ngelihat*, *nambah*), serapan salah (*eforia*, *jenset*), kapitalisasi acak, dan campur kode tak terkendali pada konten media sosial | `humanizer-id-esai-konten-digital` |
| `MED-001` | Eka Puspitasari (*Diksatrasia* Vol. 1 No. 1, April 2017, hlm. 1–11) & Nora Meilinda Hardi (*Jurnal Ilmu Komunikasi* Vol. 6 No. 2, Sep. 2015, hlm. 121–127) | Lima ciri bahasa jurnalistik (komunikatif, spesifik, hemat kata, denotatif, bebas klise) serta kepatutan EYD/kalimat efektif berita langsung daring tanpa konjungsi *dan* di awal kalimat | `humanizer-id-jurnalistik-media` |
| `PKM-001` | Ayu Listari & Ismandianto (*PIKMA* Vol. 3 No. 2, Maret 2021, hlm. 76–84) & Dwi Syukriady & Bau Tenri Pada (*EDULEC* Vol. 2 No. 3, Des. 2022, hlm. 269–284) | Penyimpangan berita hukum kriminal (kata mubazir, kalimat berbelit, penghilangan prefiks aktif, paragraf satu kalimat) dan diksi semantik serta ejaan tajuk rencana | `humanizer-id-jurnalistik-media` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-242` s.d. `EYD-265`, +24 entri)

Seluruh 24 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada `tests/corpus_negative.json` maupun seluruh `examples/*.md`):

- **Huruf A–G (`EYD-242`..`EYD-249`, Siklus 72):** `aqad` → `akad`, `atsiri` → `asiri`, `cecok` → `cekcok`, `cengkerma` → `cengkerama`, `erotis` → `erotik`, `fundasi` → `fundamen`, `gingsi` → `gengsi`, `gurila` → `gorila`.
- **Huruf H–N (`EYD-250`..`EYD-257`, Siklus 73):** `indera` → `indra`, `kangguru` → `kanguru`, `kapilah` → `kafilah`, `korsi` → `kursi`, `losin` → `lusin`, `milyun` → `miliun`, `muhallaf` → `mualaf`, `nekel` → `nikel`.
- **Huruf O–Z (`EYD-258`..`EYD-265`, Siklus 74):** `rangsum` → `ransum`, `sahadat` → `syahadat`, `sentiasa` → `senantiasa`, `sirup` → `sirop`, `sorgawi` → `surgawi`, `syaitan` → `setan`, `taubat` → `tobat`, `temasya` → `tamasya`.
