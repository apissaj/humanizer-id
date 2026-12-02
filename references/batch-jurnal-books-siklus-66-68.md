# Batch Siklus 66–68: Jurnal Kebahasaan OpenAlex (`--title`), Sisa `books/`, & EYD V / KBBI (`940 -> 970` kaidah)

Dokumentasi sumber primer dan kaidah yang ditambahkan pada **Siklus 66, 67, dan 68** (`+30` kaidah, total `940 -> 970` entri).

---

## 1. Sumber Jurnal & Buku Primer (`[telaah]`, +6 entri)

| ID | Sumber Primer | Fokus Kaidah | Sub-skill Target |
| :--- | :--- | :--- | :--- |
| `JRB-001` | Setiya Adi Buono, Najwa Faradillah Tri Utami, Nur Isna Sabrina, & Asep Purwo Yudi Utomo, *"Analisis Kesalahan Sintaksis pada Cerpen Berjudul 'Warisan untuk Doni' Karya Putu Ayub"*, *Jurnal Jurribah* Vol. 1 No. 1, April 2022, hlm. 88–101 (`W4312814056`) | Penggantian kata daerah/gaul/singkatan lisan (*ndak*, *gue*, *loe*, *udah*, *trus*, *ijinkan*, *gini*), larangan memenggal konjungsi intrakalimat *karena* setelah tanda titik, serta koma sapaan dan petik dua dialog | `humanizer-id-jurnalistik-media` |
| `PTK-001` | Mu'alimin, *Penelitian Tindakan Kelas: Teori dan Praktik* (2014, Bab IV hlm. 24–26, Bab VIII hlm. 38–42, Bab IX hlm. 43–47; `W2962167504`) | Laras akademik PTK tanpa pronomina orang pertama (*kita/kami/saya*) maupun konjungsi awal kalimat (*sedangkan/sebab/maka*), serta keselarasan judul, rumusan masalah, dan butir simpulan | `humanizer-id-skripsi-kampus` |
| `KSB-001` | Eti Ramaniyar (*Jurnal Edukasi* Vol. 15 No. 1, 2017, hlm. 75–79; `W2738853032`) & Ainun Cahyani, Nurul Kemala Dewi, & Heri Setiawan (*PENDAGOGIA* Vol. 1 No. 1, 2021, hlm. 44–48; `W3173009446`) | Ketertiban huruf kapital, tanda titik/koma, kata ulang berhubung (bukan *kakak2x*), keserasian diksi (*perahu* vs *kapal*, *cerminan* vs *pencerminan*), penghapusan verba bersinonim mubazir, dan kejelasan rujukan antarkalimat | `humanizer-id-skripsi-kampus` |
| `KEF-001` | Dina Ramadhanti (*Jurnal Gramatika* Vol. 1 No. 2, 2015, DOI `10.22202/jg.2015.v1i2.1236`), Budiman dkk. (*Education Journal* Vol. 7 No. 2, 2023, DOI `10.31537/ej.v7i2.1231`), & Riska Fita Lestari (*Jurnal Kredo* Vol. 3 No. 1, 2019, DOI `10.24176/kredo.v3i1.3924`) | Pemadatan redundansi leksikal (*sifatnya baru perkiraan alias bukan angka pasti*), perbaikan fragmen tanpa predikat, penghubung baku pengganti *di mana*/*daripada*, serta larangan paragraf satu kalimat tanpa kalimat pengembang | `humanizer-id-jurnalistik-media` |
| `TRJ-001` | Natal P. Sitanggang (Ed.), *Hukum dalam Teroka Linguistik* (Penerbit BRIN, 2023, Bab II–IV, hlm. 13–75; ISBN `978-623-8372-44-7`) | Penyederhanaan kalimat regulasi pasif-nominal panjang, penghindaran konjungsi ganda *jika ... maka*, kepatuhan ejaan baku (*kosmetik*, *objektif*), dan verba klaim produk realistis-terukur | `humanizer-id-hukum-regulasi` |
| `PNY-001` | Setyo Untoro dkk., *Pedoman Penyuntingan Naskah Cerita Anak* (Badan Bahasa, 2023/2024, hlm. 49–52, 63, 66–70, 73) & *Juknis KKLP Pembinaan dan Bahasa Hukum* (Badan Bahasa, 2022, hlm. 1–2, 23) | Pembakuan onomatope Indonesia dan batas 3 kali perpanjangan/pengulangan bunyi, monolog batin bertanda petik, pemiringan lema catatan kaki kata sulit, pronomina *ia*/*mereka* noninsan, serta kelengkapan klausa partisipial | `humanizer-id-naskah-resmi` |

---

## 2. Kaidah EYD V & KBBI Aktif (`EYD-194` s.d. `EYD-217`, +24 entri)

Seluruh 24 kata tidak baku diverifikasi langsung terhadap `books/kamus_bahasa_indonesia_bse_2008.pdf` dan `books/eyd_edisi_5_2022.pdf`, bebas homonim, dan lulus simulasi in-memory `audit_text` + `fix_text` (0 *false positive* pada korpus negatif maupun seluruh berkas `examples/*.md`):

- **Huruf A–G (`EYD-194`..`EYD-201`, Siklus 66):** `adzab` → `azab`, `anduk` → `handuk`, `catet` → `catat`, `congkel` → `cungkil`, `enjim` → `enzim`, `gangsing` → `gasing`, `geranat` → `granat`, `gonceng` → `bonceng`.
- **Huruf H–N (`EYD-202`..`EYD-209`, Siklus 67):** `hisap` → `isap`, `inkar` → `ingkar`, `kapling` → `kaveling`, `kastil` → `kastel`, `lembab` → `lembap`, `lazat` → `lezat`, `marmut` → `marmot`, `nenas` → `nanas`.
- **Huruf O–Z (`EYD-210`..`EYD-217`, Siklus 68):** `rekaat` → `rakaat`, `rituil` → `ritual`, `sepora` → `spora`, `seteker` → `steker`, `setoples` → `stoples`, `tauge` → `taoge`, `trenggiling` → `tenggiling`, `ustad` → `ustaz`.
