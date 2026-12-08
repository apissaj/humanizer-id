# Changelog

Semua perubahan penting pada proyek ini dicatat di berkas ini. Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.1.0/) dan versi mengikuti [SemVer](https://semver.org/lang/id/).

## [Belum dirilis]

### Siklus 79–81: Jurnal OpenAlex (`Tanda Baca`, `Huruf Kapital`, `Penulisan Teks`) & EYD V / KBBI (`1.070 -> 1.100` kaidah)

- **Pengambil Jurnal OpenAlex (`work/cari_jurnal.py --title`):** mengunduh 8 PDF baru ke `books/jurnal/` bertopik *kesalahan sintaksis*, *kesalahan tanda baca*, dan *penggunaan huruf kapital*, serta membedah 2 PDF pengembangan bahan ajar & penulisan deskripsi yang tersisa.
- **EYD V & KBBI (`EYD-297`..`EYD-320`, 24 regex aktif + autofix):** `abadiat`→`abadiah`, `biskop`→`uskup`, `cegas`→`cergas`, `cingcau`→`cincau`, `cowek`→`cobek`, `emrat`→`embrat`, `gemelai`→`gemulai`, `guntai`→`gontai`, `kadaluwarsa`→`kedaluwarsa`, `kokoh`→`kukuh`, `kriterium`→`kriteria`, `mandur`→`mandor`, `mateng`→`matang`, `milioner`→`miliuner`, `musola`→`musala`, `nakoda`→`nakhoda`, `sekering`→`sekring`, `selender`→`silinder`, `spakbor`→`sepatbor`, `sakaratulmaut`→`sakratulmaut`, `syaikh`→`syekh`, `tekebur`→`takabur`, `tembekar`→`tembikar`, `tengkolak`→`tengkulak`.
- **Bedah Jurnal OpenAlex (`[telaah]`, +6 entri):**
  - `TDB-001` (*Diskursus* 2020) — pembalikan tanda titik/koma, tanda hubung, serta kosakata baku (`salat`, `musala`).
  - `KHD-001` (*KOHESI* 2022) — pemenggalan titik sebelum konjungsi/tahun, koma setelah `karena,`, reduplikasi `*xx/*2x`, serta petik/tanda seru nonfungsional.
  - `BSD-001` (*Basicedu* 2022) — koma penghubung antarkalimat, koma anak-induk kalimat, kapitalisasi hari/geografi/orang, dan kata ulang berhubung.
  - `JSP-001` (*JISIP* 2022) — kapitalisasi nama orang/instansi/geografi/bulan, pembersihan kapitalisasi liar, titik akhir, dan koma keterangan.
  - `IJO-001` (*IJOEE* 2019 & *JTLR* 2020) — kapitalisasi tengah kalimat & nama diri/tempat/lembaga serta tanda titik-koma keterangan waktu.
  - `MNT-001` (*JINoP* 2017 & *Basicedu* 2022) — struktur lintas genre teks, pengamatan indrawi pramenulisan, dan verifikasi pascapenulisan.
- Referensi baru: `references/batch-openalex-siklus-79-81.md`.

### Siklus 78: Penuntasan Sisa Koleksi `books/` (UNJA, KD 3.16 Puisi, Diklat PTK) & EYD V / KBBI (`1.060 -> 1.070` kaidah)

- **EYD V & KBBI (`EYD-290`..`EYD-296`, 7 regex aktif + autofix):** `rematisme`→`rematik`, `sekema`→`skema`, `selederi`→`seledri`, `sensur`→`sensor`, `sentimentil`→`sentimental`, `teraweh`→`tarawih`, `tragik`→`tragis`.
- **Bedah Sisa 3 Buku/Modul (`[telaah]`, +3 entri):**
  - `UNJ-001` (*Materi Kuliah Bahasa Indonesia untuk Perguruan Tinggi*, UNJA) — keutuhan alinea minimal 2 kalimat, larangan `dll.` dan `yang` sebelum predikat, urutan `aspek+agen+verba`, serta *Prakata* vs *Kata Pengantar*.
  - `KDX-001` (*Mendalami Puisi Kelas X KD 3.16*, Kemendikbud 2020) — pemisahan *suasana*, *tema*, dan *makna/amanat* beserta bukti larik serta penjedaan `/` & `//`.
  - `MKT-001` (*Modul Diklat KTI/PTK*, Pusdiklat Pegawai Kemendikbud) — 6 unsur judul PTK, abstrak 1 paragraf, kalimat tunggal langsung-positif, ejaan (*sistematika*, *teknik*, *praktik*), dan daftar pustaka alfabetis.
- Referensi baru: `references/sisa-buku-modul-siklus-78.md`.

### Siklus 75–77: Jurnal OpenAlex (`Morfologi`, `Surat Dinas`, `Laporan Kegiatan`, `Penyuntingan`) & EYD V / KBBI (`1.030 -> 1.060` kaidah)

- **Pengambil Jurnal OpenAlex (`work/cari_jurnal.py --title`):** mengunduh 7 PDF baru ke `books/jurnal/` bertopik *kesalahan morfologi* dan *bahasa surat dinas*, serta membedah 3 PDF laporan kegiatan, pendampingan penyuntingan, dan perlindungan bahasa daerah yang belum digarap.
- **EYD V & KBBI (`EYD-266`..`EYD-289`, 24 regex aktif + autofix):** `aritmatika`→`aritmetika`, `baligh`→`balig`, `batalyon`→`batalion`, `berangkas`→`brankas`, `bernafas`→`bernapas`, `cencurut`→`celurut`, `diktatur`→`diktator`, `ghaib`→`gaib`, `kopor`→`koper`, `korden`→`gorden`, `lantera`→`lentera`, `madarat`→`mudarat`, `mandiang`→`mendiang`, `masgul`→`masygul`, `mentua`→`mertua`, `nesan`→`nisan`, `risih`→`risi`, `ritmik`→`ritmis`, `salawat`→`selawat`, `sarakah`→`serakah`, `sudagar`→`saudagar`, `telenan`→`talenan`, `tengkurup`→`tengkurap`, `tentera`→`tentara`.
- **Bedah Jurnal OpenAlex (`[telaah]`, +6 entri):**
  - `IMJ-001` (*Imajeri* 2020 & *Al-Lahjah* 2023) — pelesapan prefiks `meN-`/`ber-` berita daring, peluluhan `memublikasikan`, salah alomorf *berkerja*→*bekerja*, dan sufiks lisan *-in*.
  - `LGR-001` (*Lingua Rima* 2021 & *Silampari Bisa* 2022) — kata takbaku fonologis baliho (*baso*, *telor*, *coklat*, *duren*, *jl*) dan penyingkatan morf nasal media sosial (*ngetik*, *nyari*).
  - `WDB-001` (*Widyabastra* 2020) — kesalahan ejaan, diksi, keparalelan, kehematan, dan kelogisan pada surat dinas kantor kecamatan.
  - `VSP-001` (*Visipena* 2017 & *JIM* 2021) — tanda baca rincian/tanggal (`Senin/12`→`Senin, 12`), pemisahan *kerja sama*/*terima kasih*, dan frasa surat keterangan.
  - `ENG-001` (*Enggang* 2022) — kalimat efektif & ejaan laporan kegiatan (prefiks *di Laksanakan*, kalke *yang mana*, titik koma `Nomor;`).
  - `SLP-001` (*SELAPARANG* 2022 & *Kertha Patrika* 2018) — prioritas penyuntingan kalimat berjenjang (*aspek+agen+verba*, konjungsi korelatif) dan pelestarian istilah daerah dalam naskah resmi.
- Referensi baru: `references/batch-openalex-siklus-75-77.md`.

### Pemeriksa Tanda Baca, Konjungsi, & Jenjang Berangka (`--cek-tanda-baca`)

- **`humanizer_id/academic.py`, `humanizer_id/engine.py`, & `humanizer_id/__init__.py`:** menambahkan `check_punctuation_conjunctions`, `format_punctuation_report`, dan flag CLI **`--cek-tanda-baca`** (terintegrasi dengan `--json` sebagai `punctuation_conjunctions`) untuk mendeteksi koma keliru sebelum `sehingga`/`bahwa` (`SUN-001`), penghubung antarkalimat tanpa koma (`Oleh karena itu`, `Oleh sebab itu`, `Selain itu`, `Namun` — `JPB-001`), konjungsi korelatif ganda (`Jika/Apabila/Karena ..., maka ...` — `SKP-001`), serta jenjang pendidikan tanpa tanda hubung (`S1`/`S2`/`S3` kontekstual → `S-1`/`S-2`/`S-3` — `BHT-001`).
- **`tests/test_punctuation_conjunctions.py`:** menambahkan 5 pengujian unit dan integrasi CLI (termasuk uji 0 *false positive* pada `tests/corpus_negative.json` dan blok kode).

### Siklus 72–74: Jurnal OpenAlex (`Skripsi`, `Diksi`, `Gaya Media Sosial`, `Bahasa Jurnalistik`) & EYD V / KBBI (`1.000 -> 1.030` kaidah)

- **Pengambil Jurnal OpenAlex (`work/cari_jurnal.py --title`):** mengunduh 10 PDF baru ke `books/jurnal/` bertopik *kesalahan berbahasa pada skripsi*, *kesalahan diksi*, *bahasa jurnalistik*, dan *bahasa hukum*, serta membedah 4 PDF media sosial & berita yang sudah diunduh sebelumnya.
- **EYD V & KBBI (`EYD-242`..`EYD-265`, 24 regex aktif + autofix):** `aqad`→`akad`, `atsiri`→`asiri`, `cecok`→`cekcok`, `cengkerma`→`cengkerama`, `erotis`→`erotik`, `fundasi`→`fundamen`, `gingsi`→`gengsi`, `gurila`→`gorila`, `indera`→`indra`, `kangguru`→`kanguru`, `kapilah`→`kafilah`, `korsi`→`kursi`, `losin`→`lusin`, `milyun`→`miliun`, `muhallaf`→`mualaf`, `nekel`→`nikel`, `rangsum`→`ransum`, `sahadat`→`syahadat`, `sentiasa`→`senantiasa`, `sirup`→`sirop`, `sorgawi`→`surgawi`, `syaitan`→`setan`, `taubat`→`tobat`, `temasya`→`tamasya`.
- **Bedah Jurnal OpenAlex (`[telaah]`, +6 entri):**
  - `SKP-001` (UMS 2013 & *IRJE* 2024) — kata takbaku, serapan mentah (*literature*), bentuk terikat terpisah (*pra survey*, *non formal*), huruf kecil setelah titik, dan *Karena ..., maka ...* pada skripsi.
  - `PND-001` (*PENDISTRA* 2024) — 132 kesalahan sintaksis frasa & kalimat pada skripsi mahasiswa.
  - `DKS-001` (*KREDO* 2018 & *JRPP* 2021) — kolokasi verba-objek, kesejajaran kelas kata, peluluhan *memublikasikan*, hukum DM, dan reduplikasi pleonastis.
  - `NSA-001` (*NUSA* 2020 & *Serunai* 2019) — pembersihan gaya bahasa media sosial (ejaan alay/gaul, afiksasi lisan, serapan salah *eforia*/*jenset*, kapitalisasi acak, campur kode).
  - `MED-001` (*Diksatrasia* 2017 & *Jurnal Ilmu Komunikasi* 2015) — lima ciri bahasa jurnalistik & kepatutan EYD/kalimat efektif berita langsung daring tanpa *dan* di awal kalimat.
  - `PKM-001` (*PIKMA* 2021 & *EDULEC* 2022) — penyimpangan berita hukum kriminal dan diksi semantik serta ejaan tajuk rencana.
- Referensi baru: `references/batch-openalex-siklus-72-74.md`.

### Siklus 69–71: Jurnal OpenAlex (`JP-BSI`, `Bahtera Indonesia`, `KEMBARA`, `PARAMASASTRA`, Kunjana Rahardi) & EYD V / KBBI (`970 -> 1.000` kaidah)

- **Pengambil Jurnal OpenAlex (`work/cari_jurnal.py --title`):** mengunduh 10 PDF jurnal kebahasaan, ejaan, interferensi bahasa, dan penyuntingan ke `books/jurnal/`.
- **EYD V & KBBI (`EYD-218`..`EYD-241`, 24 regex aktif + autofix):** `alpokat`→`avokad`, `bonyor`→`bonyok`, `cinteng`→`centeng`, `dhaif`→`daif`, `eksportir`→`pengekspor`, `fardhu`→`fardu`, `ghibah`→`gibah`, `gurinda`→`gerinda`, `hilap`→`khilaf`, `kempes`→`kempis`, `korum`→`kuorum`, `lembik`→`lembek`, `mampet`→`mampat`, `mupakat`→`mufakat`, `musykil`→`muskil`, `nadar`→`nazar`, `rangsel`→`ransel`, `sepion`→`spion`, `sungsum`→`sumsum`, `switer`→`sweter`, `telegrap`→`telegraf`, `terompet`→`trompet`, `upuk`→`ufuk`, `zohor`→`zuhur`.
- **Bedah Jurnal & Monograf OpenAlex (`[telaah]`, +6 entri):**
  - `JPB-001` (*JP-BSI*, 2019) — 247 kesalahan PUEBI pada makalah & laporan praktikum mahasiswa IT (`di-`/`ke`/`antar-`, `Tabel 1.`, `di-hack`, *big data*, *ijin*→*izin*).
  - `BHT-001` (*Bahtera Indonesia*, 2019 & 2020) — kesalahan ejaan media daring (*Detikcom*) & makalah mahasiswa (`S-1`, gelar `dr. ... Sp.P(K)`, `pukul`, `non-`, angka awal kalimat, `di` vs `di-`).
  - `KMB-001` (*KEMBARA*, 2022) — 211 kesalahan tulis peserta LPDP pada tataran sintaksis 67%, ejaan 21%, dan morfologi 12%.
  - `PRM-001` (*PARAMASASTRA*, 2021) — pembedaan interferensi vs integrasi bahasa dengan tolok ukur kamus KBBI & EYD V.
  - `KJN-001` (Kunjana Rahardi, 2009) — penyuntingan terpadu (kata, diksi denotasi-konotasi, kalimat, paragraf, ejaan) tanpa pemangkasan mekanis.
  - `SUN-001` (*Bahtera Indonesia*, 2025) — kesalahan pracetak penerbitan buku, koma sebelum *sehingga/karena/maka/bahwa* vs *tetapi/padahal*, dan pemiringan istilah asing.
- Referensi baru: `references/batch-openalex-siklus-69-71.md`.

### Siklus 66–68: Jurnal Kebahasaan OpenAlex (`--title`), Sisa `books/` (BRIN & Badan Bahasa), & EYD V / KBBI (`940 -> 970` kaidah)

- **Pengambil Jurnal Presisi (`work/cari_jurnal.py --title`):** menambahkan filter `title.search:` dan mengunduh 8 artikel jurnal linguistik, analisis kesalahan berbahasa, kalimat efektif, serta kohesi-koherensi ke `books/jurnal/`.
- **EYD V & KBBI (`EYD-194`..`EYD-217`, 24 regex aktif + autofix):** `adzab`→`azab`, `anduk`→`handuk`, `catet`→`catat`, `congkel`→`cungkil`, `enjim`→`enzim`, `gangsing`→`gasing`, `geranat`→`granat`, `gonceng`→`bonceng`, `hisap`→`isap`, `inkar`→`ingkar`, `kapling`→`kaveling`, `kastil`→`kastel`, `lembab`→`lembap`, `lazat`→`lezat`, `marmut`→`marmot`, `nenas`→`nanas`, `rekaat`→`rakaat`, `rituil`→`ritual`, `sepora`→`spora`, `seteker`→`steker`, `setoples`→`stoples`, `tauge`→`taoge`, `trenggiling`→`tenggiling`, `ustad`→`ustaz`.
- **Bedah Jurnal OpenAlex & Sisa `books/` (`[telaah]`, +6 entri):**
  - `JRB-001` (`Jurnal Jurribah`, 2022) — interferensi kata daerah/gaul/singkatan lisan dalam prosa, pemenggalan konjungsi *karena*, serta koma sapaan dan petik dialog.
  - `PTK-001` (*Penelitian Tindakan Kelas*, Mu'alimin 2014) — laras akademik PTK tanpa pronomina orang pertama (*kita/kami/saya*) dan konjungsi awal kalimat, serta keselarasan judul, rumusan masalah, dan simpulan.
  - `KSB-001` (*Jurnal Edukasi* 2017 & *PENDAGOGIA* 2021) — ketertiban kapital/tanda baca, kata ulang berhubung, keserasian diksi, verba bersinonim mubazir, dan rujukan antarkalimat.
  - `KEF-001` (*Jurnal Gramatika* 2015, *Education Journal* 2023, & *Jurnal Kredo* 2019) — pemadatan redundansi, perbaikan fragmen tanpa predikat, penghubung baku, dan larangan paragraf satu kalimat.
  - `TRJ-001` (*Hukum dalam Teroka Linguistik*, BRIN 2023) — keterbacaan teks hukum, penghindaran konjungsi ganda *jika ... maka*, kepatuhan ejaan, dan klaim produk realistis.
  - `PNY-001` (*Pedoman Penyuntingan Naskah Cerita Anak* 2023/2024 & *Juknis KKLP Pembinaan dan Bahasa Hukum* 2022) — onomatope Indonesia dan batas 3 kali pengulangan, monolog batin bertanda petik, pemiringan kata sulit catatan kaki, pronomina *ia*/*mereka* noninsan, serta kelengkapan klausa partisipial.
- Referensi baru: `references/batch-jurnal-books-siklus-66-68.md`.

### Siklus 65: Jurnal Kebahasaan OpenAlex (`Jurnal Bindo Sastra`, `Jotika Journal in Education`) & EYD V / KBBI (`930 -> 940` kaidah)

- **Pengambil Jurnal via OpenAlex API (`work/cari_jurnal.py`):** mengunduh 7 artikel jurnal kebahasaan Indonesia *open-access* ke `books/jurnal/`.
- **EYD V & KBBI (`EYD-186`..`EYD-193`, 8 regex aktif + autofix):** `anoda`→`anode`, `aqidah`→`akidah`, `kasiat`→`khasiat`, `magnit`→`magnet`, `milyuner`→`miliuner`, `saklar`→`sakelar`, `sepanduk`→`spanduk`, `tarip`→`tarif`.
- **Jurnal Kebahasaan OpenAlex:**
  - `JBS-001` (`[telaah]`) — ejaan berita, pembersihan metafora klise (*si jago merah*→*api*), serta kontaminasi atribusi (*Menurut X mengatakan...*) (`Jurnal Bindo Sastra`, 2018, hlm. 222–223).
  - `JJE-001` (`[telaah]`) — keselarasan bahasa yang baik & benar pada karya ilmiah perguruan tinggi tanpa bahasa gaul (`Jotika Journal in Education`, 2023, hlm. 60, 62–64).
- Referensi baru: `references/jurnal-openalex-bindo-jotika-eydv.md`.

### Pemeriksa Cetak Miring Istilah Inggris/Asing (`--cek-miring`) & Pelestarian *Italic* `.docx`/`.tex`

- **`humanizer_id/readers.py`:** mempertahankan penanda `*italic*` saat mengekstrak `.docx` (`<w:i/>`) dan `.tex` (`\textit{...}` / `\emph{...}`).
- **`humanizer_id/academic.py` & `humanizer_id/engine.py`:** menambahkan `check_italic_foreign` dan flag CLI **`--cek-miring`** (terintegrasi dengan `--json`) untuk mendeteksi istilah bahasa Inggris/asing non-KBBI di naskah jurnal/skripsi yang masih ditulis tegak, sambil melewati istilah yang sudah `*miring*`, blok kode, `Daftar Pustaka`, dan bagian `Abstract` berbahasa Inggris.
- **`skills/humanizer-id-skripsi-kampus/SKILL.md`:** menambahkan kewajiban cetak miring (*italic*) istilah Inggris/asing di artikel jurnal & skripsi.
- Pengujian baru di `tests/test_italic_check.py`.

### Batch Besar Siklus 62–64: 4 Buku Resmi API EPrints & 24 Kaidah EYD V / KBBI (`900 -> 930` kaidah)

- **EYD V & KBBI (`EYD-162`..`EYD-185`, 24 regex aktif + autofix):**
  - Siklus 62 (A–G): `absorbsi`→`absorpsi`, `afdol`→`afdal`, `aktuil`→`aktual`, `ampibi`→`amfibi`, `amuba`→`ameba`, `cicak`→`cecak`, `donatir`→`donator`, `enersi`→`energi`.
  - Siklus 63 (H–N): `hipnose`→`hipnosis`, `ihtiar`→`ikhtiar`, `influensa`→`influenza`, `kawatir`→`khawatir`, `kongkret`→`konkret`, `ligitimasi`→`legitimasi`, `mujizat`→`mukjizat`, `napsu`→`nafsu`.
  - Siklus 64 (O–Z): `rokhani`→`rohani`, `samudera`→`samudra`, `sariawan`→`seriawan`, `sunnah`→`sunah`, `terlentang`→`telentang`, `tipes`→`tifus`, `tribulan`→`triwulan`, `vulkanisir`→`vulkanisasi`.
- **6 Kaidah Telaah Editorial dari 4 Buku Resmi API EPrints (`repo_15968`, `repo_3316`, `repo_10463`, `repo_21898`):**
  - `MRK-001`, `MRK-002`: deiksis `itu` vs `ini`, larangan koma S-P & `karena` ganda, preposisi frekuensi, `mendengarkan` & sufiks `-i`, `rumah indekos`, ejaan nama virus nonbinomial (*Bahan Ajar Pengayaan Bahasa Indonesia*, Badan Bahasa 2017).
  - `IKL-001`, `PBI-001`: 4 syarat diksi iklan media cetak (*Pusat Bahasa* 2006) serta cetak miring istilah asing/daerah & keutuhan S-P publikasi insidental ruang publik (*KBI XI* 2018).
  - `MKI-003`, `MKI-004`: landasan data/teori pada pembahasan & simpulan pemaknaan, serta format alfabetis 5 unsur daftar pustaka (*Modul Karya Ilmiah Kelas XI*, Kemendikbud 2020).
- Seluruh 30 kaidah tersinkron penuh ke `skills/*/SKILL.md`; rujukan baru di `references/batch-api-siklus-62-64.md`.

### Siklus 61: Modul Kohesi & Koherensi (via API EPrints Kemendikdasmen) & EYD V / KBBI (`890 -> 900` kaidah)

- **Pengambil Buku via API (`work/cari_buku.py`):** menambahkan utilitas pencari dan pengunduh PDF resmi dari API EPrints `repositori.kemendikdasmen.go.id` (mengunduh `repo_20200` dan `repo_15968` ke `books/`).
- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-154`..`EYD-161` (regex aktif + autofix): `alenia` → `alinea`, `antene` → `antena`, `artifak` → `artefak`, `blanko` → `blangko`, `filosof` → `filsuf`, `jenasah` → `jenazah`, `sentausa` → `sentosa`, `sorga` → `surga`.
- **Modul SMA Kelas XII Kemendikbud (2020, `repo_20200`):**
  - `KHS-001` (`[telaah]`) — kohesi-koherensi paragraf artikel ilmiah dan pelengkapan kalimat fragmen tanpa subjek (hlm. 13–25).
  - `BTK-001` (`[telaah]`) — tanda hubung pada afiksasi singkatan kapital (`mem-PHK-an`), jamak ganda (`*para ibu-ibu`), dan ragam lisan (`temen-temen` → `teman-teman`) (hlm. 19–21).
- Referensi baru: `references/modul-kohesi-koherensi-api-2020.md`.

### Siklus 60: Pengawasan Bahasa Negara, Karangan Khas (*Feature*), & EYD V / KBBI (`880 -> 890` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-146`..`EYD-153` (regex aktif + autofix): `bolpen` → `bolpoin`, `ekspress` → `ekspres`, `kemaren` → `kemarin`, `kuwalahan` → `kewalahan`, `mangkok` → `mangkuk`, `rapih` → `rapi`, `seprei` → `seprai`, `trilyun` → `triliun`.
- **Badan Bahasa (2023) & Kemendikdasmen (2025):**
  - `PGW-001` (`[telaah]`) — pengutamaan bahasa negara di atas/depan bahasa daerah (pelengkap) dan bahasa asing (penyerta) serta 11 aspek pengawasan dokumen resmi (`Tata Cara Pengawasan Bahasa Indonesia`, 2023, hlm. 15, 23, 32).
  - `FTR-001` (`[telaah]`) — kaidah struktur & etika karangan khas/*feature* (`judul -> lead -> bridge -> body -> punch`, bebas stereotipe/SARA, perlindungan data pribadi; `Panduan Guru Bahasa Indonesia Tingkat Lanjut Kelas XII`, 2025, hlm. 228–237).
- Referensi baru: `references/pengawasan-bahasa-feature-eydv.md`.

### Siklus 59: Tesaurus Pusat Bahasa, Pedoman Jurnal Dikbud, & EYD V / KBBI (`870 -> 880` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-138`..`EYD-145` (regex aktif + autofix): `akherat` → `akhirat`, `biskwit` → `biskuit`, `ceritera` → `cerita`, `giji` → `gizi`, `isteri` → `istri`, `kedele` → `kedelai`, `kendor` → `kendur`, `mantera` → `mantra`.
- **Pedoman Pusat/Balitbang Kemendikbud:**
  - `TSR-001` (`[telaah]`) — penyaringan label ragam (`cak`/`ki`) dan relasi hipernim-hiponim dalam variasi sinonim (`Tesaurus Bahasa Indonesia Pusat Bahasa`, 2008, hlm. vii, xi–xii).
  - `PJK-001` (`[telaah]`) — anatomi artikel jurnal (judul ≤14 kata, penulis tanpa gelar, abstrak 150–200 kata steril sitasi/rumus, simpulan menjawab rumusan masalah; `Pedoman Penulisan Artikel Jurnal Pendidikan dan Kebudayaan`, hlm. 1–4).
- Referensi baru: `references/tesaurus-jurnal-dikbud-eydv.md`.

### Siklus 58: Pedoman Pengindonesiaan Nama, Seri Pelatihan UKBI Ed. 2, & EYD V / KBBI (`860 -> 870` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-130`..`EYD-137` (regex aktif + autofix): `adpokat` → `advokat`, `ambulan` → `ambulans`, `disain` → `desain`, `higenis` → `higienis`, `rejim` → `rezim`, `tahayul` → `takhayul`, `tropi` → `trofi`, `varitas` → `varietas`.
- **Pedoman Pusat/Badan Bahasa:**
  - `PNA-001` (`[telaah]`) — tata letak dwibahasa (Indonesia di atas asing), jenjang sumber penamaan, dan hukum DM badan usaha/kawasan (`Pedoman Pengindonesiaan Nama dan Kata Asing`, 1995, hlm. 4–10).
  - `SPU-001` (`[telaah]`) — pencegahan *dangling modifier* pada anak kalimat pembuka dan kesejajaran kelas kata perincian koordinatif (`Seri Pelatihan UKBI` Ed. 2, 2018, hlm. 18–22).
- Referensi baru: `references/pedoman-penamaan-ukbi-eydv.md`.

### Siklus 57: Ketepatan Kalimat, Ketuntasan Paragraf, & EYD V / KBBI (`850 -> 860` kaidah)

- **EYD V, KBBI & Seri Penyuluhan Bentuk dan Pilihan Kata v2 (2025):**
  - `EYD-122`..`EYD-129` (regex aktif + autofix): `amandemen` → `amendemen`, `kementrian` → `kementerian`, `konfrensi` → `konferensi`, `kwalifikasi` → `kualifikasi`, `realita` → `realitas`, `rohaniawan` → `rohaniwan`, `tahta` → `takhta`, `tekhnik` → `teknik`.
- **Seri Penyuluhan Bahasa Indonesia (Badan Bahasa):**
  - `TKS-001` (`[telaah]`) — ketaksaan modifikator frasa berantai (amfiboli), pewatas adverbial, dan valensi pasif `-i` vs `-kan` (`Seri Penyuluhan Kalimat` v2, 2025, Bab 8.1.2 hlm. 63–68).
  - `KTT-001` (`[telaah]`) — ketuntasan pengembangan gagasan, keruntutan urutan paragraf, dan konsistensi sudut pandang (`Seri Penyuluhan Paragraf`, Suladi 2019, Bab 1.4.3–1.4.5 hlm. 55–62).
- Referensi baru: `references/seri-penyuluhan-ketepatan-ketuntasan-eydv.md`.

### Siklus 56: Seri Penyuluhan Kalimat/Paragraf (Keserasian & Pernalaran) & EYD V / KBBI (`840 -> 850` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-114`..`EYD-121` (regex aktif + autofix): `gubug` → `gubuk`, `iklas` → `ikhlas`, `lajim` → `lazim`, `lapal` → `lafal`, `madzhab` → `mazhab`, `mashur` → `masyhur`, `mentri` → `menteri`, `daptar` → `daftar`.
- **Seri Penyuluhan Bahasa Indonesia (Badan Bahasa):**
  - `SRS-001` (`[telaah]`) — keserasian makna semantis-pragmatis dan keserasian bentuk S-P serta pronomina jamak (`Seri Penyuluhan Kalimat` v2, 2025, Bab III hlm. 10–12).
  - `PNL-001` (`[telaah]`) — keabsahan pernalaran paragraf induktif-deduktif (`Seri Penyuluhan Paragraf`, Suladi 2019, Bab 4 hlm. 107–118).
- Referensi baru: `references/seri-penyuluhan-keserasian-pernalaran-eydv.md`.

## [2.6.0] - 2026-11-30

### Siklus 55: Modul Puisi, Seri Penyuluhan Kalimat, & EYD V / KBBI (`830 -> 840` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-106`..`EYD-113` (regex aktif + autofix): `jendral` → `jenderal`, `konsleting` → `korsleting`, `mubadzir` → `mubazir`, `netto` → `neto`, `perioda` → `periode`, `rejeki` → `rezeki`, `anugrah` → `anugerah`, `hapal` → `hafal`.
- **Modul Puisi Kelas X (Kemendikbud, 2020) & Seri Penyuluhan Kalimat (Badan Bahasa):**
  - `PSI-001` (`[telaah]`) — kaidah struktur & kebahasaan puisi serta larangan gaya puitis dalam prosa informatif/ilmiah.
  - `KLM-001` (`[telaah]`) — kemasan informasi kalimat (lama→baru, topikalisasi nomina takrif) dan pengingkaran baku `tidak` vs `bukan`.
- Referensi baru: `references/modul-puisi-kalimat-eydv-2020.md`.

### Fitur Akademik: `--cek-sitasi`, `--score`, dan `--json` (`humanizer_id/academic.py`)

- **`--cek-sitasi`:** Mengaudit konsistensi sitasi *in-text* (`(Nama, 2022)`, `Nama (2022)`) terhadap bagian `Daftar Pustaka / Referensi`, mendeteksi sitasi hilang, entri tak dikutip, serta campur-aduk `et al.` vs `dkk.`.
- **`--score`:** Menghitung **Skor Kesiapan Akademik (0–100)** beserta jumlah kata, jumlah kalimat, rata-rata panjang kalimat, kalimat panjang (>30 kata), dan kerapatan temuan per 100 kata.
- **`--json`:** Mengeluarkan hasil audit, sitasi, dan skor dalam format JSON terstruktur untuk integrasi skrip/pipeline.
- Pengujian baru di `tests/test_academic_cli.py` (total **58 passed**).

### Siklus 54: Modul Teks Anekdot, Hikayat, & EYD V / KBBI Lanjutan (`820 -> 830` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-098`..`EYD-105` (regex aktif + autofix): `materai` → `meterai`, `telpon` → `telepon`, `intruksi` → `instruksi`, `omset` → `omzet`, `cidera` → `cedera`, `handal` → `andal`, `detergen` → `deterjen`, `musium` → `museum`.
- **Modul SMA Kelas X Kemendikbud (2020):**
  - `ANK-001` (`[telaah]`) — kaidah kebahasaan teks anekdot (peristiwa lampau, pertanyaan retoris, konjungsi temporal, verba aksi, dialog langsung).
  - `HKY-001` (`[telaah]`) — batas pemakaian kata arkais hikayat (*hatta, syahdan, arkian, sebermula*) agar tidak masuk ke tulisan modern.
- Referensi baru: `references/modul-anekdot-hikayat-eydv-2020.md`.

### Dukungan Audit Berkas Word (`.docx`) & LaTeX (`.tex`) Tanpa Dependensi Tambahan

- **`humanizer_id/readers.py` & `humanizer_id/engine.py`:**
  - Mendukung pembacaan langsung `.docx` (ekstraksi paragraf `word/document.xml` via `zipfile` + `xml.etree.ElementTree`, 100% pustaka standar Python).
  - Mendukung pembacaan `.tex` dengan pelindungan otomatis zona LaTeX (`\cite{}`, `\ref{}`, `\label{}`, `$...$`, `$$...$$`, blok `equation`/`align`/`verbatim`/`lstlisting`, dan komentar `%`) sambil menjaga nomor baris tetap identik.
  - Menyertakan pengaman `--write` pada `.docx` dan `.tex` agar format/perintah dokumen asli tidak tertimpa (`--fix --diff`, `--compact`, `--report`, `--extract` tetap berjalan penuh).
  - Pengujian baru di `tests/test_readers.py`.

### Siklus 53: Modul Drama, Novel, & EYD V / KBBI Lanjutan (`810 -> 820` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-090`..`EYD-097` (regex aktif + autofix): `kadaluarsa` → `kedaluwarsa`, `komersil` → `komersial`, `konsekwensi` → `konsekuensi`, `milyar` → `miliar`, `moderen` → `modern`, `penasehat` → `penasihat`, `seksama` → `saksama`, `sintesa` → `sintesis`.
- **Modul SMA Kemendikbud (2020):**
  - `DRM-001` (`[telaah]`) — kaidah kebahasaan teks drama (prolog/epilog orang ketiga vs dialog langsung, kramagung dalam tanda kurung, konjungsi temporal, verba tindakan/mental).
  - `NVL-001` (`[telaah]`) — kaidah kebahasaan novel (kosakata emotif/ekspresif, keseimbangan konotatif-denotatif, kata khusus/hiponim).
- Referensi baru: `references/modul-drama-novel-eydv-2020.md`.

### Siklus 52: Modul Karya Ilmiah, Seri Penyuluhan Paragraf, & EYD V / KTSP (`800 -> 810` kaidah)

- **EYD V, KBBI & Peluluhan KTSP (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-083`..`EYD-089` (regex aktif + autofix): `objektifitas` → `objektivitas`, `subjektifitas` → `subjektivitas`, `sportifitas` → `sportivitas`, `mengkonsumsi` → `mengonsumsi`, `mempesona` → `memesona`, `berfikir` → `berpikir`, `selebriti` → `selebritas`.
- **Modul Karya Ilmiah Kelas XI (Kemendikbud, 2020) & Seri Penyuluhan Paragraf (Badan Bahasa):**
  - `KTI-005`, `KTI-006` (`[telaah]`) — ragam bahasa ilmiah denotatif-reproduktif (bebas kiasan/ambiguitas) serta ragam impersonal & konstruksi pasif objektif.
  - `PRG-003` (`[telaah]`) — kesatuan (kohesi) satu ide pokok dan kepaduan (koherensi) transisi antarkalimat per paragraf.
- Referensi baru: `references/modul-karya-ilmiah-paragraf-eydv-lanjutan.md`.

### Siklus 51: Modul Kritik & Esai, Teks Berita, dan EYD V / KBBI (`790 -> 800` kaidah)

- **EYD V & KBBI (Badan Pengembangan dan Pembinaan Bahasa):**
  - `EYD-077`..`EYD-082` (regex aktif + autofix): `otentik` → `autentik`, `nomer` → `nomor`, `suri tauladan` → `suri teladan`, `tekhnologi` → `teknologi`, `ma'af` → `maaf`, `barbekyu` → `barbeku`.
- **Modul Kemendikbud (2020):**
  - `KRT-001`, `KRT-002` (`[telaah]`) — kaidah kritik objektif berbasis bukti tekstual serta kebahasaan esai (pernyataan persuasif, verba mental, kausalitas, kata rujukan).
  - `BRT-001`, `BRT-002` (`[telaah]`) — kelengkapan unsur berita **ADIKSIMBA** (dengan keterangan waktu/tempat spesifik) serta pemisahan kalimat langsung bertanda petik, konjungsi penerang `bahwa`, dan konjungsi temporal.
- Referensi baru: `references/modul-kritik-esai-berita-eydv-2020.md`.

## [2.5.0] - 2026-11-20

### Mode Hemat Token (Skill AI `Patch-Only` Default + Flag CLI `--compact` / `--only` / `--top` / `--diff` / `--extract`)

- **Skill AI & Prompt (`SKILL.md`, `PROMPT.md`):**
  - Menetapkan **Mode Hemat Ekstrem (`Patch-Only`)** sebagai format keluaran default agar agen AI hanya mengirim baris/kalimat yang disunting, poin konfirmasi (jika ada), dan 1 baris `GATE: PASS [...]` — tanpa mengulang paragraf bersih atau boilerplate daftar periksa.
  - Menyediakan opsi eksplisit `Clean-Only` (naskah bersih saja) dan `Lengkap` (format 4 blok + tabel diff beranotasi + gate 6 butir) bila diminta pengguna.
- **CLI & Mesin (`humanizer_id/engine.py`, `tests/test_compact.py`):**
  - `--compact`: keluaran ringkas 1 baris per temuan (`L<baris> [<PRIO>|<ID>] "<pola>" -> "<saran>"`) + ringkasan 1 baris.
  - `--only <prio>`: menyaring temuan berdasarkan prioritas (`HIGH`, `MEDIUM`, `LOW`, mis. `--only high,medium`).
  - `--top <N>`: membatasi ke `N` temuan teratas berurutan dari prioritas tertinggi dan mencatat jumlah temuan yang disembunyikan.
  - `--diff`: bersama `--fix`, mencetak hanya frasa/baris yang berubah alih-alih seluruh naskah.
  - `--extract`: mengekstrak hanya baris naskah yang mengandung temuan.

### Bedah Modul Pidato Persuasif & Modul Tabel/Grafik Kemendikbud (`788 -> 790` kaidah, Siklus 50)

- **Kemendikbud (Repositori ID 18566 & 19784):**
  - `TBL-001` (`[telaah]`) — urutan narasi data tabel dan grafik (judul → tren umum → rincian angka puncak/terendah/signifikan tanpa menyalin seluruh sel tabel, hlm. 18–21).
  - `PRS-001` (`[telaah]`) — kaidah teks & pidato persuasif (ajakan `mari`/`ayo`/`-lah` berbasis fakta dan pronomina inklusif `kita`, hlm. 13–15).
- Referensi baru: `references/modul-pidato-persuasif-dan-tabel-grafik.md`.

### Bedah Modul Biografi & E-Modul Teks Cerita Sejarah Kemendikbud 2020 (`785 -> 788` kaidah, Siklus 49)

- **Direktorat SMA Kemendikbud (2020, Repositori ID 19396 & 19749):**
  - `SJR-002` (regex aktif + autofix) — `responsip` → `responsif`, `ksatria` → `kesatria` (hlm. 11, 14).
  - `BIO-001` (`[telaah]`) — kebahasaan teks biografi (variasi pronomina ketiga `ia`/`dia`/`beliau` tanpa *synonym cycling* berlebih, verba pasif peristiwa, kronologi terstruktur, hlm. 8–9).
  - `SJR-001` (`[telaah]`) — batas objektivitas sejarah nonfiksi (fakta/data terverifikasi) vs sejarah fiksi (hlm. 12–14).
- Referensi baru: `references/modul-sma-biografi-sejarah-2020.md`.

### Bedah Kajian Istilah Pers (Baharman UNM) & Modul LHO / Debat Kemendikbud 2020 (`783 -> 785` kaidah, `212 -> 214` glosarium, Siklus 48)

- **Baharman (UNM, Repositori ID 11100):**
  - 2 padanan baru `jurnalistik_dan_media` (`26 -> 28`): `mass rapid transit (MRT)` → `moda raya terpadu`, `light rail transit (LRT)` → `lintas rel terpadu` (hlm. 13–14).
- **Direktorat SMA Kemendikbud (2020, Repositori ID 21641 & 21718):**
  - `LHO-004` (`[telaah]`) — aspek kebahasaan teks Laporan Hasil Observasi (verba pengelompokan, verba relasional definisi, deskripsi indrawi terukur, hlm. 17–19).
  - `DBT-001` (`[telaah]`) — ragam bahasa debat & sanggahan logis berbasis data tanpa serangan personal.
- Referensi baru: `references/baharman-surat-kabar-lho-debat-2020.md`.

### Bedah 3 Modul SMA Kemendikbud 2020: Negosiasi, Ceramah & Artikel Opini (`780 -> 783` kaidah, Siklus 47)

- **Direktorat SMA Kemendikbud (2020, Repositori ID 21604, 21752, 21928):**
  - `KAO-001` (regex aktif) — konstruksi buntung tanpa predikat `Hal ini karena ...` / `Hal tersebut karena ...` di awal kalimat → `Kondisi ini terjadi karena ...` / `Hal ini disebabkan oleh ...` (hlm. 12).
  - `KAO-002` (`[telaah]`) — ciri kebahasaan artikel opini vs karya ilmiah murni (rujukan eksplisit, adverbia frekuentatif terukur, konjungsi penata & penguat argumen, objektivitas data, hlm. 11–14).
  - `KAO-003` (`[telaah]`) — kesantunan & pasangan tuturan seimbang dalam teks negosiasi (hlm. 9–10) serta sapaan audiens & verba persuasif terukur dalam teks ceramah/pidato (hlm. 20–21).
- Referensi baru: `references/modul-sma-negosiasi-ceramah-artikel-opini-2020.md`.

### Bedah 3 Modul SMA XI Kemendikbud 2020: Teks Prosedur, Eksplanasi & Resensi (`777 -> 780` kaidah, Siklus 46)

- **Direktorat SMA Kemendikbud (2020, Repositori ID 21664, 21759, 21866):**
  - `RSN-001` (regex aktif + autofix 5 pasang) — penyerapan baku `khromosom` → `kromosom`, `rhetorika` → `retorika`, `thema` → `tema`, `hidrolik` → `hidraulik`, `seyogyanya` → `seyogianya` (hlm. 8–9).
  - `RSN-002` (`[telaah]`) — struktur & kebahasaan teks prosedur (verba imperatif `-kan`/`-i`/`-lah`, deskripsi alat/ukuran spesifik tanpa akhiran malas `dll.`/`dsb.`, hlm. 13–17).
  - `RSN-003` (`[telaah]`) — kebahasaan teks eksplanasi (partisipan non-persona + verba pasif + kausalitas/kronologis) & evaluasi berimbang teks resensi (keunggulan + kelemahan berbasis bukti).
- Referensi baru: `references/modul-sma-xi-prosedur-eksplanasi-resensi-2020.md`; `skills/humanizer-id-teknis-it/SKILL.md` dan `skills/humanizer-id-ejaan-morfologi/SKILL.md` diperbarui.

### Bedah 3 Modul SMA Kemendikbud 2020: Surat Lamaran, Editorial & Eksposisi (`773 -> 777` kaidah, Siklus 45)

- **Direktorat SMA Kemendikbud (2020, Repositori ID 21767, 19770, 19422):**
  - `SLM-001` (regex aktif + autofix) — `fotocopy` → `fotokopi`, `transkip` → `transkrip`, `ijasah` → `ijazah`, `pas photo` → `pasfoto` (hlm. 9, 11, 13).
  - `SLM-002` (regex aktif) — singkatan badan hukum `CV.` / `UD.` / `PD.` tanpa tanda titik sesuai EYD V (melengkapi `SPE-007`).
  - `SLM-003` (`[telaah]`) — kaidah surat lamaran pekerjaan (nada sopan bermartabat, rincian identitas lanjutan berhuruf awal kecil, tanda baca rincian lampiran `;` dan `.`, hlm. 9–12).
  - `EDT-001` (`[telaah]`) — pemilahan fakta terverifikasi vs opini bermodalitas & struktur tiga tahap teks editorial/eksposisi.
- Referensi baru: `references/modul-sma-surat-lamaran-editorial-eksposisi-2020.md`.

### Bedah 3 Modul SMA XI Kemendikbud 2020: Karya Ilmiah, Proposal & Makalah (`770 -> 773` kaidah, Siklus 44)

- **Direktorat SMA Kemendikbud (2020, Repositori ID 19576, 19575, 19802):**
  - `KTI-002` (`[telaah]`) — 9 ciri kebahasaan karya ilmiah (impersonal, denotatif bebas konotasi/kiasan, eksplisit, kata kerja mental objektif, hlm. 17–19).
  - `KTI-003` (`[telaah]`) — 8 ciri kebahasaan proposal (argumentatif berbasis bukti, persuasif terukur, verba tindakan metodologis, penanda keakanan/perencanaan, bebas kiasan, hlm. 9–11).
  - `KTI-004` (`[telaah]`) — pembatasan ruang lingkup topik makalah, pemilahan data primer vs sekunder, dan swasunting struktur + ejaan sebelum publikasi (hlm. 7–8).
- Referensi baru: `references/modul-sma-xi-karya-ilmiah-proposal-makalah-2020.md`.

### Bedah *Modul CPNS Surat Dinas* (Sriyanto 2018) & Lanjutan *Pengayaan Kaidah* 2017 (`765 -> 770` kaidah, `211 -> 212` glosarium, Siklus 43)

- **Drs. Sriyanto, M.M., M.Pd. (*Penggunaan Bahasa Indonesia dalam Surat Dinas*, Pusdiklat Kemendikbud 2018, hlm. 52–53, 59):**
  - `DIN-011` — larangan `Lampiran: -` dan pengulangan angka-huruf `Lampiran: 5 (lima) lembar` / `Satu (1) berkas`.
  - `DIN-012` — penggunaan `Hal:` alih-alih `Perihal:` pada kepala surat dinas.
  - `DIN-013` — larangan tanda titik/titik-hubung di akhir `Nomor:` surat dinas (`Nomor: .../2018.-`).
  - `DIN-014` (`[telaah]`) — format tanggal surat tanpa mengulang kota kop & `Tembusan:` hanya bila ada pihak ditembusi.
- **Lanjutan Oktavia, Karenisa dkk. (*Bahan Ajar Pengayaan Bahasa Indonesia*, Badan Bahasa 2017, hlm. 92, 96):**
  - `UKB-006` — `kraton` → `keraton` (aktif di autofix).
  - Glosarium `bisnis_dan_manajemen` (`66 -> 67`): `track record` → `rekam jejak`.
- Referensi baru: `references/modul-cpns-surat-dinas-sriyanto-2018.md`; `skills/humanizer-id-surat-dinas/SKILL.md` diperbarui.

### Bedah *Bahan Ajar Pengayaan Bahasa Indonesia* Badan Bahasa 2017 (`760 -> 765` kaidah, `210 -> 211` glosarium, Siklus 42)

- **Wenny Oktavia, Kaniah, Kity Karenisa dkk. (*Bahan Ajar Pengayaan Bahasa Indonesia: Latihan Merespons Kaidah dan Pemahaman Bacaan*, Badan Bahasa 2017, ISBN 978-602-437-388-7):**
  - `UKB-001` — kelewahan penanda kala ganda `kini sedang` (hlm. 74).
  - `UKB-002` — verba transitif `menyarankan` diikuti konjungsi `agar` tanpa objek langsung (hlm. 73).
  - `UKB-003` — pasangan preposisi tidak idiomatik `berbeda dari` → `berbeda dengan` (hlm. 82).
  - `UKB-004` — serapan baku `standar` alih-alih bentuk Inggris mentah `standard` (hlm. 69, aktif di autofix).
  - `UKB-005` — konjungsi temporal rangkap `setelah ..., kemudian` yang mengaburkan subjek (hlm. 78).
  - Glosarium `teknologi_dan_rekayasa` (`70 -> 71`): `timer` → `pengatur waktu` (hlm. 77).
- Referensi baru: `references/pengayaan-kaidah-ukbi-2017.md` (dilengkapi penguatan KBI XI 2018 *RAS Syndrome* & Modul Kohesi Paragraf 2020).

### Bedah *Pengindonesiaan Kata & Ungkapan Asing Ed. 2* (2005) & *Beberapa Konsep dalam Sintaksis* (1996) (`757 -> 760` kaidah, `202 -> 210` glosarium, Siklus 41)

- **Dendy Sugono, Hasan Alwi, Anton M. Moeliono (*Pengindonesiaan Kata dan Ungkapan Asing Ed. 2*, Pusat Bahasa 2005):**
  - `PKU-001` (`[telaah]`) — asas penyerapan selektif & pengutamaan bahasa Indonesia pada penamaan ruang publik/badan usaha (hlm. 2–5).
  - 8 padanan glosarium baru (`202 -> 210`): Bisnis (`60 -> 66`: `joint venture`, `franchise`, `turnover`, `down payment`, `wholesale`, `broker`) dan Teknologi (`68 -> 70`: `spreadsheet`, `developer`).
- **E. Zaenal Arifin (*Beberapa Konsep dalam Sintaksis*, Pusat Bahasa 1996, ISBN 979-459-448-0):**
  - `SNT-001` (regex aktif) — larangan preposisi `tentang`/`mengenai`/`terhadap` langsung mendahului klausa sematan `bahwa` (hlm. 22–37).
  - `SNT-002` (`[telaah]`) — pemasifan verba berobjek ganda resipien vs benefaktif & keteraturan kolokasi `N + A` (hlm. 1–9, 39–51).
- Referensi baru: `references/pengindonesiaan-ed2-dan-sintaksis-arifin.md`.

### Bedah *Juknis Bahasa Hukum* (2022) & *Menjadi Jurnalis Milenial* (2021) (`755 -> 757` kaidah, `200 -> 202` glosarium, Siklus 40)

- **Badan Bahasa (*Juknis KKLP Pembinaan dan Bahasa Hukum*, 2022, hlm. 14, 19–20):**
  - `HKT-017` (`[telaah]`) — pembedaan dua cabang ahli bahasa hukum (peraturan perundang-undangan vs peradilan/linguistik forensik; larangan menyunting teks bukti ujaran/BAP).
  - Padanan baru `hukum_dan_regulasi`: `forensic linguistics` → `linguistik forensik` (`20 -> 21`).
- **Irsyad Ridho dkk. (*Menjadi Jurnalis Milenial*, Kemendikbudristek 2021, ISBN 978-623-97764-2-8, hlm. 18–20, 32, 36):**
  - `JRN18-014` (`[telaah]`) — kelengkapan unsur 5W+1H rinci & alur sunting redaksi 4 lapis (swasunting → editor bahasa → redaktur bidang → redaktur pelaksana).
  - Padanan baru `jurnalistik_dan_media`: `doorstop interview` → `wawancara cegat` (`25 -> 26`).
- Referensi baru: `references/juknis-bahasa-hukum-2022-dan-jurnalis-milenial-2021.md`; `humanizer-id-hukum-regulasi` dan `humanizer-id-jurnalistik-media` diperbarui.

### Bedah *Pedoman Penyuntingan Naskah* Badan Bahasa 2023/2024 (`750 -> 755` kaidah, Siklus 39)

- **Setyo Untoro dkk. (*Pedoman Penyuntingan Naskah Cerita Anak*, Pusat Pembinaan Bahasa dan Sastra, Badan Bahasa 2023/2024, ISBN 978-623-118-861-8):**
  - `PPN-001` — larangan tanda tanya/seru ganda atau berulang (`?!`, `!?`, `???`, `!!!`, hlm. 64–65).
  - `PPN-002` — kapitalisasi nonkapital kata kekerabatan berpewatas posesif/demonstrativa (`pamanku`, `paman itu`, `ibuku`, `bapaknya`, hlm. 60–61; EYD V).
  - `PPN-003` — kata sandang `si`/`sang` nonkapital di tengah kalimat/judul kecuali unsur nama Tuhan (`Sang Pencipta`, hlm. 62–63).
  - `PPN-004` — ungkapan terbata-bata memakai elipsis berspasi (`Si ... si ... siapa`), bukan tanda hubung berulang (`Si-si-siapa`, hlm. 65).
  - `PPN-005` (`[telaah]`) — bentuk ulang berimbuhan pada judul (`Berjalan-jalan`), konsistensi sudut pandang pronomina paragraf, dan pembedaan resmi *Kata Pengantar*, *Sambutan*, *Prakata*, dan *Sekapur Sirih* (hlm. 62, 70, 73–76, 84–88).
- Referensi baru: `references/pedoman-penyuntingan-naskah-badan-bahasa-2024.md`; Blok `CX` ditambahkan ke `skills/humanizer-id-ejaan-morfologi/SKILL.md` dan Blok `BO` ke `skills/humanizer-id-naskah-resmi/SKILL.md`.

### Integrasi *Wikipedia:Signs of AI writing* (*WP:AISIGNS*) & Tipografi EYD V (`740 -> 750` kaidah)

- **10 kaidah baru (`AIS-001`..`AIS-010`) di `data/kalke-indonesia.json` + 8 regex aktif di `humanizer_id/matchers.py`:**
  - `AIS-001` — analisis berekor partisipial kosong (*..., menyoroti pentingnya...*, *..., memastikan integrasi yang mulus...*).
  - `AIS-002` — atribusi kabur tanpa rujukan (*para ahli berpendapat*, *banyak pengamat menilai*, *laporan industri menunjukkan*).
  - `AIS-003` — pengantar menggurui khas chatbot (*penting untuk dicatat bahwa*, *perlu diingat bahwa*, *tak dapat dipungkiri bahwa*).
  - `AIS-004` — sisa percakapan & pujian chatbot (*Tentu, berikut...*, *Pertanyaan yang bagus*, *Semoga membantu!*).
  - `AIS-005` — inflasi signifikansi & kopula promosi (*menjadi bukti nyata atas*, *berdiri sebagai simbol*, *menandai tonggak bersejarah*).
  - `AIS-006` — paralelisme negatif formulaik (*bukan sekadar X, melainkan sebuah Y*).
  - `AIS-007` — templat tantangan & prospek masa depan (*Meskipun memiliki banyak kelebihan, X menghadapi sejumlah tantangan*).
  - `AIS-008` — tanda pisah em-dash berspasi khas keluaran LLM (` — `) yang melanggar EYD V (tanda pisah tanpa spasi mengapit).
  - `AIS-009`..`AIS-010` (`[telaah]`) — *synonym cycling*, rentang semu (*false ranges*), *rule of three* mekanis, daftar ber-**boldface**, *Title Case* Inggris, dan emoji di naskah formal.
- Referensi baru: `references/wp-aisigns-indonesia.md`; Blok `BW` ditambahkan ke `skills/humanizer-id-wacana-retorika/SKILL.md`.

### Penguatan & Perluasan Sub-Skill Domain (`11 -> 14` sub-skill: 5 strata + 9 domain)

- **3 sub-skill domain baru (`version: 2.4.6`):**
  - `skills/humanizer-id-terjemahan-lokalisasi/SKILL.md` — eliminasi kalke terjemahan mesin (`KLK-001..006`, `SPK-019`), urutan padanan PUPI (`TMS-048`), adaptasi serapan (`TMS-001`, `TMS-047`), lokalisasi UI/UX & safeguard.
  - `skills/humanizer-id-pendidikan-ajar/SKILL.md` — bahasa instruksional modul/LKPD, ejaan soal & satuan (`BSXI-001..003`, `UIN-011`), KTI/PTK guru (`KTI-001`), dan penjenjangan BIPA (`RGM-001..002`).
  - `skills/humanizer-id-esai-konten-digital/SKILL.md` — pembersihan klise blog/LinkedIn AI (`RET-001..006`), suara penulis & ritme semi-formal, salindia presentasi, copy web, dan media luar ruang.
- **Penguatan 3 sub-skill domain eksisting:**
  - `skills/humanizer-id-bisnis-korporat/SKILL.md`, `skills/humanizer-id-teknis-it/SKILL.md`, dan `skills/humanizer-id-hukum-regulasi/SKILL.md` diperkuat dengan pemetaan ID aturan terverifikasi (`VRB-*`, `KLK-*`, `RET-*`, `TMP-001`, `BSXI-001`, `HKT-015..016`, `SPK-007..010`, `UIN-003..004`, `DIN-003..004`, `SMD-003`), tabel *mini diff*, serta checklist Audit Mode AFTER.
- Tabel rute di `SKILL.md`, `README.md`, dan `tests/test_installer.py` (`11 -> 14`) diselaraskan.

### Ekspansi Autofix, 200 Istilah Glosarium, 11 Sub-Skill Domain & 3 Studi Kasus Baru

- **Perluasan autofix deterministik (`humanizer_id/engine.py`, `tests/test_fix.py`):**
  - `fix_text()` kini membongkar pasangan leksikal 1-ke-1 berpemisah garis miring (`/`) pada kategori `kata_baku_dan_morfologi` serta mengompilasi pola sekali di luar loop baris — cakupan autofix meningkat dari **336 -> 733 aturan deterministik** (`+397`) dengan **0 perubahan palsu** pada korpus bersih (`corpus_negative.json` + seluruh 740 `contoh_benar`).
  - Ditambahkan 2 pengujian unit baru di `tests/test_fix.py` (`test_fix_slash_paired_lexical_rules` dan `test_fix_zero_false_changes_on_clean_corpus`).
- **200 padanan glosarium lintas bidang (`data/glosarium-lintas-bidang.json`):**
  - `hukum_dan_regulasi` diperluas **10 -> 20** (+10: `addendum`, `affidavit`, `amicus curiae`, `bailout`, `class action`, `disclaimer`, `injunction`, `jurisprudence`, `power of attorney`, `whistleblower`).
  - `jurnalistik_dan_media` diperluas **15 -> 25** (+10: `anchorman`, `byline`, `deadline`, `embargo`, `feature`, `headline`, `infographic`, `live streaming`, `press release`, `prime time`).
  - Total glosarium kini **200 istilah** (Teknologi 68, Bisnis 60, Linguistik 27, Jurnalistik 25, Hukum 20), tersinkronisasi identik dengan `humanizer_id/data/glosarium-lintas-bidang.json`.
- **2 sub-skill domain baru (`9 -> 11` sub-skill: 5 strata + 6 domain):**
  - `skills/humanizer-id-surat-dinas/SKILL.md` (TND 2025, alamat `Yth.`, salam/penutup resmi, pasif diri, `NIP`/`a.n.`, frasa pewara bernalar).
  - `skills/humanizer-id-teknis-it/SKILL.md` (zona terlarang kode & satuan EYD V, 68 istilah PASTI TI, safeguard serapan baku, prosedur & paper teknik).
  - Tabel rute di `SKILL.md`, `README.md`, serta `tests/test_installer.py` (`9 -> 11`) diperbarui.
- **3 studi kasus domain baru di `examples/` (`6 -> 9` contoh, reduksi 100%):**
  - `examples/surat-dinas-korporat.md` (`16 -> 0` temuan)
  - `examples/artikel-jurnalistik-opini.md` (`13 -> 0` temuan)
  - `examples/ringkasan-hukum-regulasi.md` (`9 -> 0` temuan)
- **Sinkronisasi dokumentasi & `PROMPT.md`:**
  - `SKILL.md` dan `README.md` diselaraskan ke angka terkini (740 kaidah, 200 istilah glosarium, 18 preset, 11 sub-skill); `PROMPT.md` diperbarui dengan ringkasan EYD V, TBBBI Ed. 4, TND 2025, urutan padanan Baharman, dan panduan 4 domain.

### 740 kaidah + 180 istilah glosarium

Bedah lanjutan *Bahan Penyuluhan Tata Naskah Dinas* (Karenisa dkk., Badan Bahasa 2025) dan buku ajar perguruan tinggi (Halimah dkk. 2020; Ifnaldi 2021; UNJA) (Siklus 37–38):

- **Kity Karenisa dkk. (*Tata Naskah Dinas*, Badan Bahasa 2025, hlm. 27, 30, 46–47):**
  - `DIN-010` — penghubung surat dinas kontaminatif `Maka dengan ini` / `, maka dengan ini`.
  - `TMS-052` — `keikut sertaan` -> `keikutsertaan`, `legitimate` -> `legitimasi`, `cendikia/cendikiawan` -> `cendekia/cendekiawan`, dan `memperngaruhi` -> `memengaruhi`.
- **Andi Halimah dkk. (*Bahasa Indonesia untuk Perguruan Tinggi*, UIN Alauddin 2020, hlm. 61, 110–111):**
  - `RGM-002` — penyengauan lisan tanpa awalan *meN-* (`ngail`, `ngantuk`, `nabrak`, `nulis`, `nyubit`, `nyabut`, `nyari`, `nyuap`, `nolak`, `nanam`) dan dialek `ketawa` (`tertawa`).
  - `UIN-011` — penulisan lambang bilangan angka di awal kalimat (`50 siswa ...`, `3 pemenang ...` -> `Lima puluh siswa ...`).

Referensi baru: `references/tnd-2025-dan-buku-ajar-pt-lanjutan.md`; blok `CV`–`CW` pada sub-skill terkait dan `SKILL.md` diperbarui.

### 736 kaidah + 180 istilah glosarium

Mekanisasi lanjutan *Surat-Menyurat dalam Bahasa Indonesia* (Pusat Bahasa 1991), *Cerdas Cergas Kelas XI*, *Diklat KTI/PTK*, dan *Buletin MABBIM* Vol. 15 (2024) (Siklus 35–36):

- **Pusat Bahasa (*Surat-Menyurat*, 1991, hlm. 17–18, 36):**
  - `SMD-003`..`SMD-004` — kapitalisasi salam surat resmi (`Dengan hormat,`, `Hormat saya,`, `Hormat kami,`) dan penghapusan rumus klise surat lama (`Bersama ini kami kabarkan`, `Demikianlah harap maklum`).
- **Kemendikbud (*Cerdas Cergas Kelas XI*, hlm. 12, 255–261; *Diklat KTI/PTK*) & *Buletin MABBIM* (2024):**
  - `BSXI-001`..`BSXI-003`, `KTI-001` — spasi angka-satuan (`50 cm`, `15 m`), bentuk baku (`kategori`, `spesies`, `keramba`), kontaminasi `Dengan alasan inilah maka`, serta `[telaah]` kaidah penyusunan KTI & pembalikan nama daftar pustaka.
- **2 padanan glosarium baru (178 -> 180):** `content creator` (`pencipta konten / kreator konten`, MABBIM 2024) dan `tautology` (`tautologi`, Kridalaksana 1979).

Referensi baru: `references/mekanisasi-surat-kti-kelasxi-mabbim.md`; blok `CS`–`CU` pada sub-skill terkait dan `SKILL.md` diperbarui.

### 730 kaidah + 178 istilah glosarium

Mekanisasi lanjutan *Latihan Kemahiran Berbahasa Indonesia* (Badan Bahasa 2016) & *Daftar Istilah Linguistik* (Kridalaksana 1979) (Siklus 33–34):

- **Kaniah dkk. (*Latihan Kemahiran Berbahasa Indonesia*, Badan Bahasa 2016, hlm. 12–23 / 70–84) & Modul Karya Ilmiah SMA:**
  - `LKB-048`..`LKB-052` — bentukan `se-` + wilayah geografis huruf kecil (`sekabupaten`, `seprovinsi`, `seindonesia`), gelar depan tanpa spasi setelah titik (`Dr.Maman`, `Prof.Ahmad`), konstruksi takbaku `untuk jangan` & `berapa pukul`, verba lokasi `mendatangkan lokasi` -> `mendatangi lokasi`, serta `[telaah]` pewatas pasif tanpa `yang` dan larangan `ibid./op.cit./loc.cit.`.
- **Harimurti Kridalaksana (*Daftar Istilah Linguistik Asing – Indonesia*, 1979):**
  - 8 padanan istilah linguistik baku (170 -> 178): `discourse` (`wacana`), `deep structure` (`struktur batin`), `surface structure` (`struktur lahir`), `paraphrase` (`parafrase`), `ambiguity` (`ketaksaan / ambiguitas`), `redundancy` (`kelimpahan / kelewahan`), `colloquialism` (`ragam tak resmi`), `metalanguage` (`metabahasa`).

Referensi baru: `references/latihan-kemahiran-dan-istilah-linguistik-lanjutan.md`; blok `CP`–`CR` pada sub-skill terkait dan `SKILL.md` diperbarui.

### 725 kaidah + 170 istilah glosarium

Bedah lanjutan Pedoman Penerbitan Buku LIPI Press (2016), Modul Opini KD 3.11, dan Buku Saku Media Luar Ruang / Semiloka 2019 (Siklus 31–32):

- **LIPI Press (`books/pedoman_penerbitan_buku_lipi_press.pdf`, hlm. 60, 67), Modul Opini (`hlm. 31`), & Semiloka 2019 (`hlm. 241`):**
  - `BRN-005`..`BRN-007` — pemisahan `ke luar negeri/kota/daerah`, preposisi waktu `pada pagi/siang/sore/malam hari` (bukan `di ... hari`), serta ejaan baku `bertaraf`, `skala`, `suvenir`, `musala`, dan `gaji`.
- **Buku Saku Media Luar Ruang 2015 (`hlm. 22–89, 110–124`) & Semiloka 2019 (`hlm. 271–272, 522–549`):**
  - `PSB-035`..`PSB-036` — serapan baku `kontemporer`, `butik`, `fotokopi`, `taksi`, `mal`, serta `[telaah]` hukum DM–MD pada penamaan dan tanda seru (`!`) pada imbauan/larangan.
  - 2 padanan sektor usaha (168 -> 170): `cottage` -> `pondok`, `food and beverage` -> `makanan dan minuman`.

Referensi baru: `references/pedoman-lipi-press-dan-media-luar-ruang-lanjutan.md`; blok `CN`–`CO` pada sub-skill terkait dan `SKILL.md` diperbarui.

### 720 kaidah + 168 istilah glosarium

Bedah lanjutan edisi revisi Badan Bahasa & Seri Penyuluhan 9 EYD (Siklus 29–30):

- **Seri Penyuluhan 9 EYD (`books/seri_penyuluhan_9_eyd.pdf`, hlm. 38–44) & Prosiding Semiloka 2019:**
  - `E9L-026`..`E9L-027` — ejaan serapan/digraf/apostrof surat kabar & latihan EYD (`azasi`, `muqaddimah`, `akhlaq`, `centraal`, `romadhon`, `teknologie`, `kwota`, `extradiksi`, `effektiv`, `psikhologi`, `alkuran`, `ma'siat`, `sa'at`) dan larangan tanda titik pada singkatan lembaga/istilah umum (`D.P.R.`, `U.U.D.`, `K.B.`, `S.M.A.`, `S.M.P.`).
  - `EYD-076` — preposisi serangkai tambahan (`diseluruh`, `ditempat`, `diantara`, `ketengah`).
- **Seri Penyuluhan Bahasa Indonesia: Kalimat Edisi v2 (`books/seri_penyuluhan_kalimat_badanbahasa_v2.pdf`, hlm. 25–32, 75–80):**
  - `SPK-017`..`SPK-021` — larangan preposisi sebelum objek langsung (`mengharap atas`, `membangun daripada`), pemasifan takgramatikal kopula/intransitif (`dijadi`, `dirupakan`), kalke siaran (`Ini [Nama] melaporkan dari [Kota]`), serta `[telaah]` larangan pemasifan pelengkap, kesejajaran klausa majemuk koordinatif (`S-P dan P-S`), dan kelengkapan objek/pelengkap wajib.
- **M. Zaim (UNP 2018, hlm. 2 — `books/serapan_istilah_ti_2018.pdf`):**
  - 4 padanan istilah TI resmi (164 -> 168): `download` -> `unduh`, `upload` -> `unggah`, `offline` -> `luring / luar jaringan`, `mouse` -> `tetikus`.

Referensi baru: `references/seri-penyuluhan-9-eyd-dan-kalimat-v2.md`; blok `CK`–`CM` pada sub-skill terkait dan `SKILL.md` diperbarui.

### 712 kaidah + 164 istilah glosarium

Penyapuan tuntas sumber Pusat Bahasa & mekanisasi lanjutan temuan jurnal skripsi (Siklus 26–28):

- **Pusat Bahasa — *Beberapa Permasalahan Pemakaian Bahasa Indonesia* (`books/beberapa_permasalahan_pemakaian_bahasa_indonesia.pdf`, hlm. 38–39, 81–85, 121–123) & BRIN (2022, hlm. 17):**
  - `TMS-049`..`TMS-051` — peluluhan *mempedomani* -> *memedomani*, ejaan *Februari*, *transportasi*, *imbauan/mengimbau*, *meminimalkan* (JURRIBAH 2026 hlm. 478), preposisi serangkai (*ke arah*, *di daerah*, *di luar*, *di samping*), gabungan kata bebas *wali kota* terpisah vs konfiks penuh *menindaklanjuti* serangkai.
  - `EYD-074`..`EYD-075` — larangan spasi sekitar tanda hubung kata ulang (*hal-hal*, *rata-rata*) dan kapital awal unsur singkatan gelar/lembaga (*S.Sos.*, *M.Si.*, *S.Pd.*, *A.Md.*, *MTs*).
- **Mekanisasi lanjutan jurnal empiris skripsi (`KIBASP` 2026, `JURRIBAH` 2026, `DEIKTIS` 2026, `DiSastra` 2021, `BB Unmuh Jember` 2020):**
  - `JSK-012`..`JSK-018` — klitika *-nya* terpisah (*banyak nya* -> *banyaknya*), titik ganda pernyataan (`..`), titik koma keliru sesudah *yaitu;*/*yakni;*, tipografi & kapitalisasi aplikasi (*manajemen*, *sehingga*, *lingkungan*, *Google Form*, *WhatsApp*), ragam cakap *pastinya*, format sitasi subjek `Menurut (Nama Tahun) menyatakan...`, serta `[telaah]` nomenklatur binomial ICN/ICZN & judul karya.
- **4 padanan glosarium baru (160 -> 164):** `public figure`, `storyteller`, `library research`, dan `hard copy`.

Referensi baru: `references/beberapa-permasalahan-pemakaian-lanjutan.md` dan `references/kompilasi-jurnal-skripsi-undhari-unimal-lanjutan.md`; blok `CH`–`CJ` pada `skills/humanizer-id-{ejaan-morfologi,sintaksis,diksi-istilah}/SKILL.md` serta `humanizer-id-skripsi-kampus` dan `SKILL.md` diperbarui.

### 700 kaidah + 160 istilah glosarium

Bedah lanjutan lima sumber rujukan resmi & empiris (Siklus 23–25):

- **Baharman (UNM)** — *Penguatan Penyerapan dan Pemadanan Istilah Asing sebagai Pembinaan dan Pengembangan Bahasa Indonesia* (`books/penguatan_penyerapan_pemadanan_istilah.pdf`, 22 hlm.):
  - `TMS-047` — salah adaptasi serapan (`misskoordinasi` -> `miskoordinasi`, `volantilitas` -> `volatilitas`, `investation` -> `investasi`, `illegal` -> `ilegal`).
  - `TMS-048` (`[telaah]`) — urutan wajib mendahulukan padanan Indonesia sebelum istilah asing dalam tanda kurung (hlm. 9).
  - 9 padanan istilah pers/ekonomi/TI baru di `data/glosarium-lintas-bidang.json` (`commuter line`, `busway`, `reshuffle`, `selfie`, `rising star`, `community relation`, `year to date`, `month to month`, `online`).
- **Kompilasi 3 Jurnal Empiris Skripsi & BIPA** (`books/jurnal_iain_curup_kesalahan_eyd_skripsi.pdf` Khair 2018; `books/jurnal_unnes_kesalahan_sintaksis_skripsi.pdf` Saputra & Alber 2021; `books/jurnal_umk_kesalahan_diksi_kalimat.pdf` Yahya dkk. 2018):
  - `JSK-007`..`JSK-011` — ejaan leksikal proposal skripsi (`pengetahuan`, `cenderung`, `definisi`, `kesanggupan`, `alternatif`), preposisi `di`/`ke` serangkai (`di kelas`, `ke jenjang`, `di sana`, `di sini`, `di situ`), leksikon BIPA/skripsi (`kaus`, `silakan`, `membawa`, `tetapi`, `sudah`, `hanya`), serta `[telaah]` fragmen tanpa subjek (`Yang disebabkan...`) dan pembalikan hukum DM-MD (`pengetahuan kemampuan`); ditambah padanan `email` -> `pos-el / surat elektronik (surel)`.
- ***Tata Bahasa Baku Bahasa Indonesia* (TBBBI) Edisi IV (2017)** (`books/tata_bahasa_baku_bahasa_indonesia_edisi_4_2017.pdf`):
  - `TBB-032`..`TBB-036` — larangan `-kah` pada kalimat tanya S-P berawal `Yang ...` (`Yang ... apakah?`), larangan konjungsi `Tetapi` mengawali kalimat baru, artikula `para` dengan nomina takspesifik (`*para anak`, `*para orang`, `*para manusia`), penanda sebab lisan tidak baku (`gara-gara`, `mentang-mentang`), serta `[telaah]` larangan kepemilikan pronomina `ia` (`*istri ia`) dan diatesis pasif `-i` vs `-kan` (`ditugasi` vs `ditugaskan`).

Referensi baru: `references/baharman-penyerapan-pemadanan-istilah.md`, `references/jurnal-curup-unnes-umk-kesalahan-skripsi.md`, dan `references/tbbbi-edisi-4-2017-lanjutan.md`; blok `CE`–`CG` ditambahkan pada `skills/humanizer-id-{ejaan-morfologi,sintaksis,diksi-istilah}/SKILL.md` serta pembaruan `humanizer-id-skripsi-kampus`, `humanizer-id-jurnalistik-media`, dan `SKILL.md`.

### 4 sub-skill domain baru (`skills/`)

- `skills/humanizer-id-skripsi-kampus/SKILL.md` — peta 18 preset kampus (`pedoman-kampus.json`), daftar penyakit khas draf skripsi mahasiswa (5 jurnal empiris + Winarti 2009), dan pemisahan Simpulan vs Saran.
- `skills/humanizer-id-bisnis-korporat/SKILL.md` — prinsip KISS dan surat instruksi 5W1H / siaran pers piramida terbalik (Rahman, BRIN 2022) serta padanan bisnis baku.
- `skills/humanizer-id-jurnalistik-media/SKILL.md` — 7 sifat bahasa pers (Badudu), ekonomi kata Tempo, batas 17–20 kata/kalimat (Pusdiklat Kemendikbud 2018), padanan media, dan struktur artikel opini.
- `skills/humanizer-id-hukum-regulasi/SKILL.md` — batas zona terlarang kontrak/pasal, anti-multimakna, pasif normatif pelengkap, dan diksi klaim produk realistis (*Hukum dalam Teroka Linguistik*, BRIN 2023).
- Tabel rute `SKILL.md` induk dan `README.md` diperbarui mencakup 5 strata + 4 domain (`9 sub-skill` + modul `jurnal/`).

### 688 kaidah + 150 istilah glosarium

Bedah menyeluruh lima rujukan resmi (Siklus 20–22):

- **EYD Edisi V (SK Kepala Badan Bahasa No. 0424/I/BS.00.01/2022) & Seri Penyuluhan Ejaan v2** (`books/eyd_edisi_5_2022.pdf`, `books/seri_penyuluhan_ejaan_badanbahasa_v2.pdf`):
  - `EYD-065`..`EYD-068` — gabungan kata padu (`darmabakti`, `sukarela`, `saputangan`, `belasungkawa`, `manasuka`, `adakalanya`), gabungan kata bebas/berimbuhan sepihak (`tanda mata`, `kaki tangan`, `kaki lima`, `orang tua`, `berpesta pora`, `kerja baktikan`), gabungan kata berkonfiks penuh (`menyamaratakan`, `menganaktirikan`, `mengambinghitamkan`, `ketidaktahuan`, `keputusasaan`), serta bentuk terikat (`Yang Maha Kuasa`, `ekabahasa`, `nirgagasan`, `antar jemput`).
  - `BAK-012` disempurnakan agar kata dasar `antar` bermakna 'bawa/kirim' (*antar jemput*, *antar barang*) tidak tertandai keliru.
  - `EYD-069`..`EYD-070` — singkatan surat-menyurat bergaris miring (`a/n`, `u/p`, `u/b`, `d/a`), format `Rp` bertitik/berspasi, tanda titik setelah perincian berkurung `(a).`, tanda baca akhir ganda `?.`/`!.`, serta skor pertandingan bertitik dua (`skor 3:1` -> `skor 3-1`).
  - `EYD-071`..`EYD-072` — unsur serapan EYD V Bab IV (asing: `akomodasi`, `aksesori`, `konsekuen`, `ekuivalen`, `suvenir`, `deskripsi`, `stereo`, `espreso`, `tenteram`; Arab: `tafakur`, `umat`, `kafah`, `tamat`, `nasihat`, `hakikat`, `makhluk`, `sahih`, `uzur`, `zalim`, `pikir`, `napas`, `faedah`).
  - `EYD-073` (`[telaah]`) — huruf miring istilah asing/daerah, huruf tebal penegas, dan tanda pisah (`—`) untuk rentang.
- **Winarti dkk. (2009), Subbab 2.3.3–2.11** (Jurnal Ekonomi Pertanian, Mahakam, Didaktika, Dedikasi, Prediksi, Sosial Politik, Forum Ekonomi, Dinamika Ilmu, Poltanesa, hlm. 38–137):
  - `TMS-043`..`TMS-046` — peluluhan KTSP (`mengursuskan`, `menyukseskan`, `menyejahterakan`, `memercayai`, `ditelurkannya`), serapan ilmiah (`mendiskreditkan`, `sekretaris`, `seyogianya`, `praktik`, `ditoleransi`, `konferensi`), gabungan kata (`tenaga kerja`, `semipermeabel`, `menitikberatkan`), kerancuan diksi (`mengacu pada`, `hidup-hidup`, `membahas`, `di samping itu`, `pada/antara tahun`), serta perluasan `TMS-038` untuk `sejak ... sampai`.
- **Buku Praktis Bahasa Indonesia 2 (Bahasa, Istilah, Kalimat), Sasangka (2015) Kalimat, & Suladi (2015) Paragraf**:
  - `BPBI-008`..`BPBI-009` — ungkapan `Dirgahayu RI` / `HUT ke-N RI` / `WIB` (bukan `BBWI`) serta konjungsi `agar/supaya` (bukan `bahwa`) sesudah verba harapan/anjuran (`menganjurkan`, `mengharapkan`, `mengimbau`, `memohon`).
  - `SPK-014`..`SPK-016` — kerancuan `Menurut pada X` & preposisi objek verba transitif (`mengamanatkan kepada`, `menyimpulkan tentang`), koma sesudah penghubung antarkalimat (`Oleh sebab itu,`, `Meskipun demikian,`, `Walaupun demikian,`, `Sehubungan dengan itu,`, `Berkaitan dengan hal itu,`), dan `[telaah]` kalimat partisipial awal verba (Sasangka 2015, hlm. 88–96).
  - Glosarium lintas bidang bertambah 13 padanan resmi Pusat Bahasa (137 -> 150 istilah).

Referensi baru: `references/eyd-v-2022-lengkap.md`, `references/seri-penyuluhan-ejaan-v2-badan-bahasa.md`, `references/kaltim-2009-jurnal-mahakam-sospol-ekonomi.md`, `references/bpbi-2-bahasa-istilah-kalimat.md`, dan `references/kalimat-efektif-sasangka-2015.md`; sub-skill `skills/humanizer-id-ejaan-morfologi/SKILL.md`, `skills/humanizer-id-sintaksis/SKILL.md`, `skills/humanizer-id-diksi-istilah/SKILL.md`, dan tabel rute `SKILL.md` diperbarui.

### 670 kaidah

Bedah lanjut Winarti dkk. (2009): subbab 2.1.3-2.1.4 Jurnal Budidaya Pertanian (hlm. 14-23)
dan 2.3.1-2.3.2 Jurnal Ekonomi Pertanian dan Pembangunan (hlm. 32-37).

- `TMS-042` - `teoritis` -> `teoretis` (penyerapan langsung dari *theoretical*, bukan
  teori + -tis) dan `sekedar` -> `sekadar` (kadar + se-).
- `SPK-012` - subjek didahului penghubung `bahwa` setelah keterangan `Menurut X,`:
  `Menurut Kim H. Tan (1991), bahwa Al ...` -> penghubung dihilangkan.
- `SPK-013` - frasa keterangan mengambil posisi subjek: `Berdasarkan hasil penelitian
  menunjukkan bahwa ...` -> `Hasil penelitian menunjukkan bahwa ...`. Varian berkoma tetap
  lolos karena frasa keterangan diikuti subjek sah.
- `SPK-001` diperluas: daftar konjungsi syarat `jika|kalau|apabila` ditambah `bila`, mengikuti
  contoh `bila melapuk maka tidak bisa diserap` pada hlm. 14. Kalimat `Pengujian dilakukan bila
  cuaca mendukung.` tetap bersih.

Sembilan bentuk lain pada bab yang sama sudah tertangkap mesin lama (`KK-001`, `TMS-001`,
`BPK-032`, `BAK-011`, `BAK-001`, `KK-003`, `BAK-005`, `TBB-004`, `TMS-029`). Kasus yang
menuntut analisis fungsi sintaksis - subjek berkata depan `Pada ...`, redundans
`pemanfaatan ... dimanfaatkan`, dan `memiliki/mempunyai` - dicatat `[telaah]` tanpa pola.

Referensi baru: `references/kaltim-2009-penyusunan-kalimat-dan-ekonomi.md`.

Verifikasi: `work/test_tms42_spk012_013.py` 18/18, `uv run pytest -q` 45 passed, uji nol
positif palsu tetap 0.

### 667 kaidah

Bedah lanjut Winarti dkk. (2009) subbab 2.2.1-2.2.3, Jurnal Agrifor (hlm. 24-32):

- `TMS-039` - serapan dan turunannya: `memposisikan` -> `memosisikan`, `marjinal` ->
  `marginal`, `hektar` -> `hektare`.
- `TMS-040` - nomina `hasil` hanya dapat menerima konfiks: `menghasil` -> `menghasilkan`.
  Pasangan `diprioritas` pada halaman yang sama sudah dijaga `KK-004`, sehingga tidak
  diduplikasi.
- `TMS-041` - `respon` -> `respons`; regex `respon` tanpa `\w*` di awal agar
  `responden` tidak tertandai.

Kaidah buku yang sudah tertangkap mesin lama: `dirubah` (`BAK-002`/`BPK-019`), `tehnik`
(`BPK-030`), `dianalisa` (`BAK-005`), `mempengaruhi` (`BAK-001`), `terdiri dari`
(`TBB-004`), dan pembanding `lebih ... dari` (`TMS-029`).

Empat kasus penyusunan kalimat sengaja tidak dipola dan dicatat `[telaah]`: kesejajaran
deret perincian, subjek preposisional `Oleh X + predikat aktif`, subjek berkata depan, dan
verba kedua tanpa penghubung.

Referensi baru: `references/kaltim-2009-terbitan-ilmiah-kalimat-jurnal-agrifor.md`.

Verifikasi: `work/test_tms39_41.py` 15/15, `uv run pytest -q` 45 passed, uji nol positif
palsu tetap 0.

### 664 kaidah

Bedah pindah ke Winarti dkk. (2009), *Kesalahan Berbahasa Indonesia dalam Terbitan Ilmiah
Perguruan Tinggi di Kalimantan Timur*, subbab 2.1.1-2.1.2 (hlm. 7-14):

- `TMS-037` - perangkapan verba, penyerapan keliru, dan preposisi serangkai:
  `menstimulir` -> `menstimulasi`, `panili` -> `vanili`, `disekitar`/`diareal`/`diladang`
  ditulis terpisah. `mensuplai`, `dianalisa`, dan `produktifitas` tidak dibuat kaidah baru
  karena sudah tertangkap `BDD-006`, `BAK-005`, dan `BPK-027`.
- `TMS-038` - preposisi gabungan tidak lengkap: `mulai Maret sampai Mei` dan
  `dari Senin sampai Kamis` -> `sampai dengan`. Regex memakai huruf kapital nama bulan atau
  angka sebagai penanda rentang waktu agar kalimat seperti "mulai naik setelah remedial
  sampai tuntas" tidak tertandai; versi pertama dengan `(?i)` gagal kasus negatif itu dan
  dipersempit.

Referensi baru: `references/kaltim-2009-terbitan-ilmiah-pembentukan-kata.md` (kutipan
verbatim hlm. 7-14 + penanda `[OCR]` + penjelasan penyerempitan regex).

Verifikasi: `work/test_tms37_38.py` 19/19, `uv run pytest -q` 45 passed, uji nol positif
palsu tetap 0.

### 662 kaidah

Bedah dilanjutkan ke Mustakim (2019), subbab 3.1.3 keserasian kata (hlm. 60-68):

- `TMS-035` - verba tanpa awalan ber- sebagai predikat ragam resmi: `sudah kumpul`,
  `telah kumpul`, `sampai jumpa` -> `berkumpul`, `berjumpa` (hlm. 62).
- `TMS-036` - bentuk tidak baku dari tabel baku-tidak baku hlm. 67-68 yang belum tercakup
  kaidah lain: `akte`, `beaya`, `efektip`, `effektif`, `effisien`. Bentuk baku tertangkap
  kaidah lama: `analisa` -> `BAK-005`, `aktifitas` -> `TIQ-003`, `resiko` -> `BAK-008`,
  `kwalitas`/`kwitansi`/`jadual` -> `BPK-015`, dan seterusnya.
- `BPK-005` - daftar nomina ungkapan idiomatis tanpa preposisi diperluas dari daftar tertutup
  menjadi terbuka: `tergantung cuaca`, `bergantung anggaran`, `tergantung penilaian` kini
  tertandai. Frasa pendek yang lazim pada naskah hukum (`sesuai undang-undang`,
  `sesuai jadwal`) sengaja tetap dibiarkan dan dicatat `[telaah]`.

Referensi baru: `references/mustakim-2019-keserasian-kata-dan-tabel-baku.md` (kutipan
verbatim hlm. 60-68 + tabel status mesin untuk seluruh lajur baku-tidak baku + anotasi
`[telaah]` untuk `BPK-013`/`BPK-014` dan pasangan `antara lain`/`misalnya`).

Verifikasi: `work/test_tms35_36.py` 16/16, `uv run pytest -q` 45 passed, uji nol positif
palsu tetap 0. Regex `sampai jumpa` awalnya case-sensitive dan telah diberi `(?i)`.

### 660 kaidah

Melanjutkan bedah Rusbiyantoro dkk. (2009), kali ini subbab 3.6 (tanda baca, hlm. 27-37) dan
3.7 (unsur serapan, hlm. 38-41):

- `TMS-032` - akhiran serapan `-ir` tidak baku: `dilegalisir`, `menginventarisir`,
  `terakomodir`, `terorganisir`, `mengkoordinir`, `diregionalisir` -> bentuk `-asi`/`-isasi`.
- `TMS-033` - ejaan serapan yang belum disesuaikan: `tehknik`, `enerjik`, `rejional`,
  `aktip`, `perogram`.
- `TMS-034` - penghubung antarkalimat berunsur dua kata di awal kalimat tanpa koma:
  `Sementara itu`, `Oleh karena itu`, `Dengan demikian`, `Selain itu`; melengkapi `SPE-003`
  yang hanya menangani bentuk satu kata (`Namun`, `Bahkan`, `Kemudian`, `Lagi pula`).

Tiga kaidah lama yang ada di data tanpa mesin kini punya matcher: `BAK-005` (`analisa`),
`BAK-007` (`praktek`, tanpa menandai `praktis`), dan `BPK-038` (`mengaktipkan`).
Contoh buku (91)-(93) tentang koma sebelum anak kalimat kausal terverifikasi sudah
tertangkap `KJK-005` dan `SPE-001`; contoh (107) `Hut ke 58` sudah tertangkap `EYD-027`.

Lima kaidah buku sengaja tidak diaktifkan dan dicatat `[telaah]` di referensi: singkatan
gelar tanpa titik (EYD V memperbolehkan), angka ribuan tanpa titik, koma serial sebelum
`dan` (EYD V menjadikannya pilihan penulis), koma sebelum `tetapi`/`sedangkan` antarklausa,
dan kutipan langsung tanpa tanda petik.

Referensi baru: `references/pusat-bahasa-2009-tanda-baca-dan-serapan.md` (kutipan verbatim
hlm. 27-41 + penanda `[OCR]` + anotasi `[telaah]`).

Verifikasi: `work/test_tms32_33.py` 28/28, `work/test_tms34.py` 11/11, `uv run pytest -q`
45 passed, uji nol positif palsu tetap 0.


### 657 kaidah

Wenni Rusbiyantoro, Nur Bety, dan Mardi Nugroho, *Beberapa Permasalahan Pemakaian Bahasa
Indonesia* (Pusat Bahasa, Departemen Pendidikan Nasional, 2009), subbab 3.8.1-3.8.3
(hlm. 42-53):

- `TMS-030` - gabungan kata dan partikel yang salah rangkai: `salahsatunya`, `tindaklanjuti`,
  `unjukrasa`, `lagipula`, `non aktif`. Bentuk berimbuhan yang benar (`ditindaklanjuti`,
  `menindaklanjuti`) sengaja dibiarkan lolos.
- `TMS-031` - `kordinator`/`kordinasi` (KBBI memakai dua vokal `/oo/`) dan `mengkomentari`
  (fonem awal `/k/` luluh menjadi `mengomentari`).

Empat kaidah lama yang ada di data tanpa mesin kini punya matcher: `BAK-002` (`merubah`,
`dirubah`), `BAK-004` (`mentargetkan`), `BPK-044` (`penanggungjawab`), `BPK-045`
(`bekerjabakti`). `SPE-014` (`tandatangani`) ikut dipasang dengan regex yang tidak menangkap
`ditandatangani`. `BDD-009` (klise `, di mana hal ini`) dipasang dengan syarat koma di depan
agar klausa relatif yang sah tidak tertandai. `KPT-009` (`kerjasama`) sengaja tetap tanpa
matcher `CUSTOM_RULES` karena `kerjasama` sudah dilaporkan mesin kata tidak baku di
`engine.py`; menambah blok baru hanya menggandakan laporan.

Referensi baru: `references/pusat-bahasa-2009-permasalahan-pemakaian-bahasa.md` (kutipan
verbatim hlm. 42-53, penanda `[OCR]` untuk salah baca `l`->`I` dan `rn`->`m`, plus anotasi
`[telaah]` untuk `ranking`, `beking`, `open race`, dan `dimana` di awal kalimat yang sengaja
belum dipola).

Verifikasi: `work/test_tms30_31.py` 29/29, `uv run pytest -q` 45 passed, uji nol positif
palsu tetap 0.


## [2.4.6] - 2026-11-17

### 655 kaidah

Mustakim, *Bentuk dan Pilihan Kata: Seri Penyuluhan Bahasa Indonesia* (Badan Pengembangan
Bahasa dan Perbukuan, 2019), subbab 3.3 c-h (hlm. 76-82):

- `TMS-029` - adjektiva pembanding (`lebih`/`kurang` + adjektiva) diikuti `dari`, seharusnya
  `daripada`. Kalimat (50) dan (51) buku dipakai sebagai pasangan salah-benar.
- Pemerluasan regex kaidah lama, tanpa entri baru:
  - `BPK-006` - tambah `berasal`, `terbentuk`, `tersusun` (asal/sumber bahan).
  - `BPK-007` - tambah bentuk label `Jam: 09.00`.
  - `BPK-008` - tambah nomina predikat `benda`, `alat`, sehingga kalimat (54)
    "Logam yaitu suatu benda ..." tertangkap.
  - `BPK-009` - tambah jabatan `camat`, `lurah`, `hakim`, `jaksa`, `sekretaris`, `duta`.

Referensi baru: `references/mustakim-2019-bentuk-pilihan-kata-mantan-bekas-dari-daripada.md`
(kutipan verbatim hlm. 76-82 + catatan `[telaah]` untuk kalimat (52), (53), (57), (58) yang
sengaja belum dipola).

Perbaikan proses: tiga blok matcher duplikat untuk `BPK-007/008/009` ditemukan dan dihapus -
kaidah itu sudah punya matcher di indeks 68-70 yang tidak menyebut ID pada komentarnya,
sehingga `grep` atas ID memberi kesan "tanpa matcher". Jumlah aturan `CUSTOM_RULES` kembali
313 -> 310, dan seluruh perilaku baru dicapai lewat pemerluasan regex lama.

### Ditambahkan
- **Lima entri kaidah Buku Praktis Bahasa Indonesia (Badan Bahasa)** — `BPBI-001` (17 pasang: erobik→aerobik, akountan→akuntan, arkhais→arkais, gladi→geladi, hirarki→hierarki, karir→karier, kuatir→khawatir, konggres→kongres, kurve→kurva, nahkoda→nakhoda, perangko→prangko, setasiun→stasiun, sahdu→syahdu, trampil→terampil, trotoir→trotoar, wakap→wakaf, wassalam→wasalam) dan `BPBI-002` (12 pasang: antri→antre, atlit→atlet, ajimat→azimat, faksimil→faksimile, filem→film, ijin→izin, joang→juang, khabar→kabar, kangker→kanker, kongkrit→konkret, tentram→tenteram, jiarah→ziarah) dari BPBI1/Kata; `BPBI-003` (`karenanya`/`makanya` → *oleh karena itu*/*oleh sebab itu*/*jadi*) dari BPBI1/Kalimat; `BPBI-004` (8 pasang: dekret→dekrit, azas→asas, hutang→utang, maghrib→magrib, atmosfir→atmosfer, eksim→eksem, apotik→apotek, kridit→kredit) dari BPBI2/1-30 & 31-60; `BPBI-005` (`contohnya seperti`/`umpamanya seperti` sebagai pleonasme) dari BPBI2/61-90; `BPBI-006` (`dilola`→`dikelola`, `sanjak`→`sajak`) dari BPBI1/Lain-lain & Sastra. `BPBI-007` (`pirsawan`->`pemirsa`, `debet`->`debit`, `voucher`->`voucer`) dari BPBI2 bagian 1-90. Total entri **618 -> 625**. Ditambah dua entri dari *Taktis Menyunting: Panduan Menyunting Naskah* (BRIN, 2019): `TMS-001` (16 pasang ejaan serapan: frustasi, negoisasi, interprestasi, konkrit, komoditi, horisontal, infantri, marjin, dirijen, otobiografi, pondasi, birahi, minimun, orisinil, quantum, malpraktik) dan `TMS-002` (14 bentuk tidak baku: telanjur, perduli, autodidak, trend, goncang, inagurasi, rubuh, contek, nampak, juridis, qori', propemerintah, cindera mata, cenderamata) dari Tabel 5.1 dan 5.16 buku tersebut, sehingga total entri **625 -> 627**. Ditambah `TBI-001` dari Winarti dkk., *Kesalahan Berbahasa Indonesia dalam Terbitan Ilmiah Perguruan Tinggi di Kalimantan Timur* (Pusat Bahasa, 2009): 10 bentuk keliru pada artikel jurnal ilmiah (propesional, kerampilan, ketrampilan, mengkomunikasikan, mendiskritkan, tehnologi, mengasilkan, prosentasi, nampaknya, tergantung dari) beserta halaman penilaian penulisnya, sehingga total menjadi **628**. Ditambah `TMS-003` dan `TMS-004` dari *Taktis Menyunting* (BRIN, 2019), Tabel 5.18 (hlm. 115) dan Tabel 5.20 (hlm. 117): 6 bentuk terikat yang dipisah spasi (antar golongan, multi lateral, purna wirawan, nara hubung, pra jabatan, sapta krida) dan 13 gabungan kata padu yang dipisah (acap kali, sedia kala, kaca mata, karya wisata, kasat mata, suka cita, kosa kata, syah bandar, mata hari, olah raga, peri bahasa, duka cita, puspa warna), sehingga total menjadi **630**. Ditambah `TMS-005` dan `TMS-006` dari *Taktis Menyunting* (BRIN, 2019), Tabel 5.6 (hlm. 102-103) dan Tabel 5.8 (hlm. 105-106): 14 bentuk lewah yang belum berkaidah (sangat sempurna sekali, sangat jauh sekali, banyak buku-buku, beberapa pendapat-pendapat, melakukan penangkapan, melakukan pembinaan, melakukan perubahan, menyatakan pendapat, menggabungkan menjadi satu, saling salip-menyalip, menanyakan pertanyaan, berencana akan, maka daripada itu, maju ke depan) dan 3 ungkapan idiomatik berpreposisi keliru (berdasarkan atas, bergantung kepada, terjadi atas), sehingga total menjadi **632**. Ditambah `TMS-007` (partikel pun yang wajib serangkai: ada pun, jika pun, andai pun, kalau pun, atau pun, kendati pun, sungguh pun, bagaimana pun, walau pun, biar pun, meski pun, sementang pun, dari Tabel 5.21 hlm. 119) dan `TMS-008` (angka berakhiran -an wajib bertanda hubung: tahun 1980an, Rp2.000an, dari Tabel 5.23 hlm. 122), sehingga total menjadi **634**. Ditambah empat kaidah tanda baca dari *Taktis Menyunting* (BRIN, 2019, hlm. 123-126): `TMS-009` spasi keliru pada tanda baca, `TMS-010` koma dan tanda tanya kalimat langsung yang jatuh di luar tanda petik, `TMS-011` elipsis tanpa spasi, dan `TMS-012` tanda hubung yang dipakai untuk rentang waktu alih-alih tanda pisah en dash, sehingga total menjadi **638**. Ditambah `TMS-013` (konjungsi korelatif yang memakai `tapi juga` alih-alih `tetapi juga` atau `melainkan juga`, Tabel 5.29 hlm. 128-129) dan `TMS-014` (kalimat tidak sepadan: subjek didahului preposisi pada pola `kepada`/`bagi` + `diharap(k)an`/`diminta`, Tabel 5.32 hlm. 130), sehingga total menjadi **640**. Ditambah `TMS-015` (`media masa` -> `media massa`, `nara blog` -> `narablog`; Zaim, 2018) dan `TMS-016` (`impelementasi`, `pelaksaan`, `instrument penelitian`; Sihombing dkk., 2024), sehingga total menjadi **642**. Ditambah `TMS-017` (kata depan `di` serangkai dengan nomina: `dimasa`, `diinternet`), `TMS-018` (imbuhan terpecah spasi: `memudah kan`, `menumbuh kembangkan`, `men translasi`), dan `TMS-019` (nama bahasa berhuruf kecil: `bahasa inggris`), ketiganya dari Kemas Ferri Rahman, *Komunikasi Perusahaan Melalui Tulisan* (BRIN, 2022, hlm. 34-35), sehingga total menjadi **645**. Ditambah `TMS-020` (gabungan kata bentuk bebas keliru diserangkai: `sumberdaya`, `tatausaha`, `jurutulis`, `serahterima`) dan `TMS-021` (unsur terikat keliru dipisah: `non migas`, `antar daerah`, `purna jual`, `pra sejarah`, `sub sistem`), keduanya dari Mustakim, *Bahasa Indonesia untuk Aparatur Pemerintah* (Badan Bahasa, 2016, hlm. 12-13), sehingga total menjadi **647**. Referensi: `references/bp2-2016-aparatur-pemerintah-gabungan-kata.md`. Ditambah lima kaidah surat dinas dari buku yang sama (hlm. 57-60): `TMS-022` (Kepada Yth. tanpa kata kepada), `TMS-023` (singkatan Jl./Jln./Telp./Tip.), `TMS-024` (format tanggal surat), `TMS-025` (jumlah lampiran), dan `TMS-026` (nomor surat diakhiri titik atau titik-hubung), sehingga total menjadi **652**. Referensi: `references/bp2-2016-aparatur-pemerintah-surat-dinas.md`. Dari bagian penutup surat dan Bab IV buku yang sama ditambah `TMS-027` (NIP berkapitalisasi campur atau berangka berspasi) dan `TMS-028` (pihak pemberi tembusan didahului Yth. atau diikuti *sebagai laporan*) menjadi **654**; `BPK-007` (*jam* alih-alih *pukul*) ternyata sudah bermesin — kesan "tanpa matcher" muncul karena blok lamanya tidak menyebut ID kaidah pada komentarnya — sehingga yang dilakukan adalah menambah bentuk label `Jam: 09.00` pada regex lama; dan `NIP` dikeluarkan dari pola `MBI-004` karena NIP pada blok tanda tangan surat resmi bukan data responden. Referensi: `references/bp2-2016-aparatur-pemerintah-penutup-surat-dan-laporan.md`. Referensi: `references/zaim-2018-serapan-ti-dan-sihombing-2024-diksi.md`. Referensi: `references/taktis-menyunting-brin-konjungsi-kalimat.md`. Referensi: `references/taktis-menyunting-brin-tanda-baca.md`. Referensi: `references/taktis-menyunting-brin-partikel-pun-angka.md`. Referensi: `references/taktis-menyunting-brin-lewah-idiomatik.md`. Referensi: `references/taktis-menyunting-brin-bentuk-terikat-gabungan-kata.md`. Referensi verbatim: `references/kesalahan-berbahasa-terbitan-ilmiah-kaltim-leksikal.md`; metadata referensi lama (2005, 170 hlm) dikoreksi menjadi cetakan 2009, xvi + 156 hlm. Referensi verbatim: `references/taktis-menyunting-brin-ejaan-kata.md`.
- **Matcher `BPBI-001`–`BPBI-005`** di `humanizer_id/matchers.py` — case-insensitive, `` word boundary; uji positif/negatif lolos tanpa false positive.
- **Ekstrak referensi verbatim + sitasi**: `references/bpbi-1-kata-badan-bahasa.md`, `references/bpbi-1-kalimat-badan-bahasa.md`, `references/bpbi-1-tanya-kebahasaan-badan-bahasa.md`, `references/bpbi-2-tanya-jawab-badan-bahasa.md`, `references/bpbi-1-lain-lain-badan-bahasa.md`, `references/bpbi-2-1-90-badan-bahasa.md`, `references/bpbi-1-sastra-badan-bahasa.md` (id.wikisource.org, domain publik UU No. 28/2014).

### Diperbaiki
- **Kontradiksi `CX11-002`**: entri sempat menyarankan `namun demikian` sebagai bentuk benar, padahal Buku Praktis 1 (`namun demikian` = *tetapi demikian* yang janggal) dan `PT-001` menyatakan salah. Saran diganti menjadi `meskipun demikian` / `(cukup 'namun')`.
- **`PT-001`** diperkaya sitasi Buku Praktis Bahasa Indonesia 1 sebagai sumber kedua.

### Dipertahankan
- `baud→baut`, `sutra→sutera`, `lembab→lembap` tercantum di buku namun **tidak diaktifkan** — `baud` sah sebagai satuan laju data, `sutra` sah dalam konteks akademik/keagamaan, `lembab` lazim dipakai (menunggu telaah semantik).
- `hisap→isap` dan `himbau→imbau` **tidak diaktifkan** — kontroversial dalam pemakaian modern.
- `mengetrapkan→menerapkan` dan `mengenyampingkan→mengesampingkan` dari BPBI1/Lain-lain **tidak diduplikasi** — sudah aktif di BPK-012 dan KRF-001.
- Pembahasan "majas vs gaya bahasa" (BPBI1/Sastra) hanya telaah terminologis — tidak dijadikan matcher.
- Pasangan BPBI2 **tidak diaktifkan**: `relawan->sukarelawan` (sumber merujuk KBBI 1996; KBBI V sudah memuat `relawan`), `para hadirin` (BPBI2 menilai tidak mubazir), `kurban/korban` (beda makna), `elit/elite` + `bonafid/bonafide` + `faksimil/faksimile` (pelafalan, false-positive tinggi).

## [2.4.5] — 2026-11-17

### Diperbaiki
- **Demote 6 kaidah sufiks asing ke `[telaah]`** (`TII-010`..`TII-014`, `TII-016`): pola *-ization, -logy, -ity, -ism, hyper-/poly-* rawan salah tangkap pada kata Indonesia (mis. *Laboratorium*), jadi dijadikan rujukan telaah, bukan aturan aktif.
- **Matcher `TII-015` lambang satuan salah kapital** — case-sensitive, menangkap *5 Newton*, *3 Kg*, *10 KM* tanpa salah tangkap lambang SI baku *N, J, W, kg, km, MB, GB*.
- **Konsol Windows UTF-8** — `main()` memaksa `stdout/stderr` ber-encoding UTF-8 agar panah/simbol laporan tidak membuat audit gagal di tengah jalan.
- Hapus `CUSTOM_RULES` mati milik kaidah yang di-demote.

### Diubah
- **`references/pupi-2004-kepmendiknas146.md`** — tulis ulang ekstrak verbatim.
- Blok `BW` sub-skill `ejaan-morfologi` kini 19 entri (menambah `TII-010`..`TII-016` sebagai butir 13–19).
- Angka kaidah terhitung ulang: **611 → 618** (582 aktif + 36 telaah).

## [2.4.4] — 2026-11-17

### Ditambahkan
- **12 kaidah penyerapan istilah dari PUPI** (Kepmendiknas 146/U/2004): `PUPI-002`..`PUPI-009` untuk bentuk serapan leksikal (*frekwensi, subyektif, propinsi, komplek, jaman, kaedah, managemen, ekstrim*) dan `PUPI-010`..`PUPI-013` untuk bentuk terikat (*pra-, ekstra-, anti-, multi-*).
- **`references/pupi-2004-kepmendiknas146.md`** — ekstrak verbatim 1.322 baris (Bab I–IV) termasuk tabel penyesuaian ejaan prefiks dan sufiks.
- **Blok `BW`** pada sub-skill `ejaan-morfologi` berisi 12 entri Pola → Perbaikan → Sebab plus tabel rujukan serapan sufiks/prefiks.

### Diperbaiki
- Blok `BV2` sub-skill `ejaan-morfologi`: butir 4–7 sebelumnya kehilangan **Perbaikan/Sebab** karena penggabungan baris.

### Catatan rilis
- Versi 2.4.1–2.4.3 tidak tercatat terpisah di berkas ini; ketiganya berisi integrasi EYD V, EYD 1987, dan PUEBI 2015 (kaidah `EYD-058`..`EYD-064`).

## [2.4.0] — 2026-11-17

### Ditambahkan
- **Installer `humanizer-id install`** — menyalin `SKILL.md`, `skills/`, `scripts/`, `humanizer_id/`, dan `data/` ke folder agen AI (Hermes Agent, Claude Code, Google Antigravity) secara otomatis. Deteksi target otomatis; `--target` memilih satu, `--with-references` menyertakan `references/`.
- **Test konsistensi versi** — pytest yang memastikan `pyproject.toml`, `__init__.py`, `SKILL.md` induk, 5 sub-skill, dan `uv.lock` selalu seversi.

## [2.3.1] — 2026-11-17

### Diperbaiki
- Deskripsi paket (README) di PyPI dan rujukan eksternal yang tidak relevan dihapus.
- 75 blok sub-skill dinormalisasi ke format entri **Pola → Perbaikan → Sebab** dengan sitasi halaman.

## [2.3.0] — 2026-11-17

### Ditambahkan
- **Mode AFTER — audit bernomor** (`--report`): temuan bernomor `humanizer/audit-NNN-YYYY-MM-DD.md` tanpa menyunting naskah; eksekusi hanya nomor yang disetujui.
- Generator laporan markdown `humanizer_id/report.py` dengan prioritas HIGH/MEDIUM/LOW.

## [2.2.0] — 2026-11-16

### Ditambahkan
- **Delivery Gate** PASS/FAIL dan Checklist Editorial pada `SKILL.md`.
- Konvensi entri kaidah Pola → Perbaikan → Sebab.

## [2.1.0] — 2026-11-16

### Diubah
- `SKILL.md` monolitik (~113 KB) dipecah menjadi induk ~195 baris + 5 sub-skill on-demand (ejaan-morfologi, sintaksis, diksi-istilah, wacana-retorika, naskah-resmi).

## [2.0.0] — 2026-11-15

### Ditambahkan
- 592 kaidah preskriptif total (integrasi pedoman jurnal Dikbud, surat-menyurat Pusat Bahasa, modul jurnalistik).

## Sebelum 2.0.0

Riwayat v1.x (mesin audit deterministik, autofix, glosarium lintas bidang) tersedia di [Releases](https://github.com/apissaj/humanizer-id/releases).
