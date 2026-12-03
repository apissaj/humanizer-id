---
name: humanizer-id-jurnalistik-media
description: Use when editing Indonesian news, opinion articles, feature essays, or press releases.
version: 2.6.0
author: Hafizh Muzani / Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [writing, editing, bahasa-indonesia, jurnalistik, opini]
    category: creative
    homepage: https://github.com/apissaj/humanizer-id
    parent: humanizer-id
---

# Humanizer ID — Jurnalistik & Media

Sub-kaidah domain Humanizer ID untuk berita, artikel opini, kolom populer, tajuk rencana, dan rilis media (`--preset jurnalistik`). Muat berkas ini setelah `humanizer-id` (induk) untuk menjaga kelugasan, ekonomi kata, dan keterbacaan publik.

---

### A. Tujuh Sifat & Prinsip Bahasa Pers (Badudu 1988; Pusdiklat Kemendikbud 2018, hlm. 17–22)

1. **Pola:** kalimat pasif birokratis bertumpuk, istilah teknis mentah tanpa penjelasan, dan ragam tutur santai di berita/artikel → **Perbaikan:** terapkan 7 sifat bahasa jurnalistik (singkat, padat, sederhana, lugas, menarik, lancar, jelas), utamakan kalimat aktif, terjemahkan istilah teknis ke padanan umum, dan patuhi EYD V (`memercayai` bukan *mempercayai*, `mengampanyekan` bukan *mengkampanyekan*) — **Sebab:** gaya selingkung redaksi tidak boleh melanggar ejaan baku KBBI (`JRN18-001`..`003`, `JRN18-010`) (hlm. 17–18, 22).

---

### B. Ekonomi Kata Tempo & Pemangkasan Basa-Basi Penunda Fakta (Tempo 2008; Pusdiklat 2018, hlm. 19–21)

1. **Pola:** *dapat disampaikan bahwa...*, *sehubungan dengan hal tersebut di atas maka...*, *sementara itu, di tempat yang berbeda...* → **Perbaikan:** hapus pembuka penunda fakta dan langsung nyatakan inti informasi atau gunakan transisi ringkas (*di sisi lain* / *secara terpisah*) — **Sebab:** ekonomi kata jurnalistik menyingkirkan basa-basi birokratis yang memperlambat pembaca (`TMP-001`, `JURNAL-EKONOMI`).
2. **Pola:** frasa memutar (*pada saat ini*, *membubuhkan tanda tangannya*, *melangsungkan pernikahan*, *tidak jauh dari*, *mampu melarikan diri*) → **Perbaikan:** *kini*, *menandatangani*, *menikah/kawin*, *dekat*, *lolos* — **Sebab:** substitusi satu kata kuat menghemat ruang redaksional (`JRN18-004`) (hlm. 19).
3. **Pola:** pleonasme frasa pers (*ramalan masa depan*, *alternatif lain*, *hadiah cuma-cuma*, *kesimpulan akhir*, *maju ke depan*) dan kontaminasi (*demi untuk*, *agar supaya*, *berhubung karena*, *sementara orang*, *untuk sementara waktu*) → **Perbaikan:** *ramalan*, *alternatif*, *hadiah*, *kesimpulan*, *maju*; *demi*/*untuk*, *agar*/*supaya*, *karena*, *beberapa orang*, *untuk sementara* — **Sebab:** kata mubazir dan kontaminasi konjungsi merusak kepadatan berita (`JRN18-005`..`006`) (hlm. 19–20).
4. **Pola:** rantai klausa relatif berpanjang-panjang (*Gedung yang mana didirikan pada tahun 1920 tersebut kini difungsikan...*) → **Perbaikan:** ringkas menjadi pewatas nomina lugas (*Gedung peninggalan tahun 1920 itu kini difungsikan...*) — **Sebab:** `[telaah]` pereduksian anak kalimat memangkas kata tanpa menghapus fakta (`TMP-002`, `JRN18-007`).

---

### C. Batas Panjang Kalimat & Keterpahaman Publik (Pusdiklat 2018, hlm. 20–21)

1. **Pola:** kalimat berita sepanjang 29+ kata berisi beberapa anak kalimat bertumpuk → **Perbaikan:** pecah menjadi kalimat pendek maksimal **17–20 kata** (skala mudah/standar: 8–17 kata) dengan satu gagasan inti per kalimat — **Sebab:** pembaca media massa membutuhkan keterpahaman instan (`JRN18-008`) (hlm. 20).
2. **Pola:** *Ismail menjelaskan bahwa pembinaan...* (pada ragam berita ringkas) → **Perbaikan:** *Ismail menjelaskan, pembinaan...* atau kutipan langsung yang hidup — **Sebab:** penghilangan *bahwa* pascaverba ujaran membuat kalimat berita lebih lincah bila tidak menimbulkan ketaksaan (`JRN18-011`) (hlm. 20).

---

### D. Padanan Istilah Media & Struktur Artikel Opini (`glosarium-lintas-bidang.json` & Modul Opini KD 3.11)

- **Padanan istilah media baku:** *breaking news* → **berita sela / kabar kilat**; *coverage* → **liputan**; *off the record* → **bukan untuk disiarkan / tertutup**; *fact-checking* → **pemeriksaan fakta / verifikasi fakta**; *clickbait* → **umpan klik**; *podcast* → **siniar**; *stand up comedy* → **komedi tunggal**; *commuter line* → **kereta komuter**; *busway* → **jalur bus**; *reshuffle* → **perombakan**; *selfie* → **swafoto**; *rising star* → **bintang baru**; *anchorman* → **penyiar utama**; *byline* → **baris nama penulis**; *deadline* → **tenggat**; *doorstop interview* → **wawancara cegat**; *embargo* → **larangan siar sementara**; *feature* → **karangan khas**; *headline* → **tajuk utama / kepala berita**; *infographic* → **infografik**; *live streaming* → **siaran langsung daring**; *press release* → **siaran pers**; *prime time* → **jam tayang utama** (`glosarium-lintas-bidang.json`, 26 istilah).
- **Kelengkapan 5W+1H / ADIKSIMBA & sunting redaksi 4 lapis (`JRN18-014`, `BRT-001`, `BRT-002`):** pastikan teras dan tubuh berita menjawab ADIKSIMBA (*Apa, Di mana, Kapan, Siapa, Mengapa, Bagaimana*) dengan keterangan waktu/tempat spesifik, memisahkan kalimat langsung bertanda petik dengan atribusi jelas, memakai konjungsi penerang *bahwa* untuk kutipan tak langsung serta konjungsi temporal kronologis, dan melewati swasunting → editor bahasa → redaktur bidang → redaktur pelaksana sebelum tayang (Ridho dkk., Kemendikbudristek 2021, hlm. 18–20, 36; Modul Teks Berita Kemendikbud 2020).
- **Urutan penyebutan & serapan berita (Baharman, UNM):** dahulukan padanan Indonesia baru istilah asing bercetak miring dalam kurung (*paparan risiko (exposure)*, bukan *exposure (paparan risiko)*) (`TMS-048`), dan hindari salah adaptasi seperti *misskoordinasi* → **miskoordinasi** atau *volantilitas* → **volatilitas** (`TMS-047`).
- **Struktur artikel opini & tajuk editorial (`EDT-001`, `KAO-002`):** pilah tegas fakta terverifikasi dari opini (`EDT-001`); susun tesis (pernyataan sikap jelas) → argumentasi (berbasis data, rujukan eksplisit, adverbia frekuentatif terukur, konjungsi penata/penguat argumen, tanpa hiperbola *revolusioner* atau *luar biasa*) → penegasan ulang (simpulan konkret tanpa slogan utopis), serta jaga batas ragam ilmiah populer vs ilmiah murni (`KAO-002`).
- **Karangan khas (*feature*) vs berita langsung (`FTR-001`):** pisahkan laporan fakta lugas (*straight news*) dari karangan khas (*feature*: naratif-deskriptif berimbang berbasis observasi, wawancara, dan riset dengan struktur `judul → teras/lead → jembatan/bridge → tubuh/body → penutup/punch`); hindari reduksi budaya sempit, stereotipe/SARA, serta pembocoran data pribadi narasumber tanpa izin (Rochmah dkk., Kemendikdasmen 2025, hlm. 228–237).
- **Empat syarat diksi iklan media cetak (`IKL-001`):** tegakkan kebakuan (serapan resmi *servis, diskon, aksesori, purnajual*), kelaziman populer, kehematan (hapus sinonim/hipernim mubazir seperti *kredit dan angsuran*, *melayani service* → *memperbaiki*), serta kecermatan kolokasi dan afiksasi (*membasmi jamur*, *baja berlapis*) (Damayanti, Pusat Bahasa 2006, hlm. 2–5, 92–93).
- **Ejaan, metafora klise & kontaminasi atribusi berita (`JBS-001`):** rapikan *ke 4* → *keempat*/*ke-4*, *masing masing* → *masing-masing*, *barangbukti* → *barang bukti*, *PerKK* → *per KK*, beri koma sebelum *..., hanya saja...*, miringkan istilah asing; ganti metafora klise (*si jago merah* → *api*, *menekan angka* → *mengurangi penderita*) dan diksi lisan (*tak lama* → *tidak lama*, *sekira* → *sekitar*); hapus kontaminasi *Menurut X mengatakan...* serta klausa pasif/tujuan takbersubjek (Nisa, *Jurnal Bindo Sastra* 2018, hlm. 222–223).
- **Kalimat efektif, kohesi-koherensi wacana & sunting prosa (`KEF-001`, `JRB-001`):** padatkan redundansi leksikal (*sifatnya baru perkiraan alias bukan angka pasti*), lengkapi fragmen tanpa predikat, ganti penghubung menyimpang *di mana*/*daripada*/*kalau*, dan larang pemenggalan satu kalimat lanjutan menjadi paragraf tersendiri (Ramadhanti, *Gramatika* 2015; Budiman dkk., *Education Journal* 2023; Lestari, *Kredo* 2019); dalam penyuntingan prosa/cerpen, ganti interferensi lisan/gaul (*ndak/gue/loe/trus/ijinkan*), jangan memenggal konjungsi intrakalimat *karena* setelah tanda titik, dan tertibkan koma sapaan serta petik dua dialog (Buono dkk., *Jurribah* 2022, hlm. 95–99).
- **Ejaan media daring & karya ilmiah mahasiswa (`BHT-001`):** miringkan istilah asing/taksonomi (*Brassica rapa*, *on farm*) atau gunakan padanan baku (*daring*, *stres*), beri tanda hubung jenjang (*S-1*, *S-2*) dan titik gelar (*dr.*, *Sp.P(K)*), pakai *pukul* untuk waktu, rangkai *non-* (*nonperokok*, *nonkimia*), eja angka di awal kalimat, dan pisahkan preposisi *di* (*di lahan*) dari prefiks *di-* (*diberikan*) (Winata, *Bahtera Indonesia* 2019, hlm. 115–121; Rosdiana, *Bahtera Indonesia* 2020, hlm. 1–11).
- **Ciri bahasa jurnalistik, berita kriminal & tajuk rencana (`MED-001`, `PKM-001`):** tegakkan 5 ciri bahasa jurnalistik (komunikatif, spesifik, hemat kata, denotatif tanpa eufemisme *tikus berdasi*, bebas klise) serta larang *dan* di awal kalimat berita daring (Puspitasari, *Diksatrasia* 2017; Hardi, *Jurnal Ilmu Komunikasi* 2015); pangkas keterangan ruang ganda berita kriminal dan paragraf satu kalimat (Listari & Ismandianto, *PIKMA* 2021), serta hindari pelesapan prefiks judul aktif dan ejaan takbaku (*Jum'at*, *suuddzon*→*suuzan*) pada tajuk rencana (Syukriady & Pada, *EDULEC* 2022).

```bash
# Audit artikel opini/berita dengan preset jurnalistik
python scripts/audit.py artikel-opini.md --preset jurnalistik --report
```
