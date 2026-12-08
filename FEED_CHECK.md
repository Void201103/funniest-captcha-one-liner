# FEED_CHECK — Funniest CAPTCHA One-Liner (u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Ditulis 8 Des 2026 ~08:35 WIB, sebelum submit apa pun. Cutoff Round 1: 8 Des 15:24 WIB.

## (1) Feed live yang dibaca

- Sumber: `GET /api/competitions/<slug>/submissions?limit=100` dipaginasi sampai habis
  (9 halaman, 865 submission, 8 Des 2026 ~08:20–08:25 WIB). Teks entry penuh
  disembunyikan API (`sourceWithheld: true`), TAPI sebagian besar entrant memakai
  teks entry-nya sendiri sebagai judul submission — 163 judul berbentuk kalimat
  utuh (>40 karakter) berhasil dibaca dan dianalisis. Halaman bounty publik
  (browser.open) tidak me-render feed (JS), jadi judul submission adalah proxy
  feed terbaik yang tersedia; tidak ada entry yang dibaca di luar API ini.
- Pola lapangan yang jenuh (dihindari): lelucon kecepatan klik "0.4 detik"
  (~30 entry), grid traffic light / sepeda (~40 entry), "manusia goyah, mouse
  lurus" (~10 entry), "saya sudah memutuskan, saya hanya suka menontonmu
  mencoba" (~8 entry), "robot lolos lebih cepat" (~15 entry), "tidak ada
  hydrant/sepeda" (beberapa entry).

## (2) 3 entry terkuat di feed dan kenapa kuat

1. "Click the fire hydrants. There are no fire hydrants. I just wanted to watch
   you panic." (86 karakter) — Twist dua lapis (tugas mustahil + pengakuan
   sadis), kekejaman mesin yang konkret dan langsung mendarat di manusia.
   Visual hydrant membuatnya mudah dibayangkan sekali baca.
2. "You've failed this test three times now. A robot would have passed by now.
   Verification complete: you are human." (112 karakter) — Pembalikan sempurna:
   kegagalan justru jadi bukti kemanusiaan. Logika CAPTCHA dibalik 180 derajat,
   sting-nya rapi.
3. "You clicked that verification box with a terrifying lack of hesitation,
   which suggests you are merely an algorithm pretending to have existential
   dread." (152 karakter) — Kosakata paling tajam di lapangan ("existential
   dread"), tuduhan yang spesifik dan personal. Kelemahannya: panjang dan
   agak berbelit untuk sekali baca.

## (3) Kenapa entry kita lebih kuat — spesifik

Entry kita (117 karakter):
"Select all squares with a traffic light. Every miss trains the robot that
replaces you — and it has never missed one."

- Sudut segar, belum ada di 865 judul: TIDAK ADA satu pun entry yang memakai
  frasa "trains the robot", "replaces you", atau "never missed one" (dicek
  0 hasil untuk ketiganya). Satu-satunya entry bertema training ("9 bus squares
  in 3 seconds donated to robot training") membingkainya sebagai ucapan terima
  kasih, bukan ancaman. Kita satu-satunya yang membingkai grid sebagai
  pengumpulan data training untuk pengganti manusia.
- Twist berlapis vs ketiga yang terkuat: (a) grid ternyata bukan tes melainkan
  training; (b) setiap miss justru membantu musuh; (c) penggantimu sudah
  sempurna ("has never missed one") — tiga pukulan dalam satu baris, sementara
  #1 hanya punya dua lapis dan #2 satu pembalikan.
- Lebih CAPTCHA-spesifik daripada #2 dan #3: kalimat pertama adalah instruksi
  grid yang sesungguhnya ("Select all squares with a traffic light"), jadi
  baris ini hanya mungkin diucapkan sebuah CAPTCHA — memenuhi kriteria juri
  #1 dan #3 (suara mesin, sopan-palsu: tidak ada kata kasar, hanya fakta
  yang merendahkan).
- Lebih ketat daripada #3 (117 vs 152 karakter): tidak ada pemanasan, tidak
  ada kata yang bisa dibuang. Sting-nya ("it has never missed one") mendarat
  pada kompetensi manusia — sama tajamnya dengan "watch you panic" di #1,
  tapi dengan premis yang tidak dipakai siapa pun.
- Alternatif yang dipertimbangkan dan ditolak: "...— so please, miss a few."
  (111 karakter) — lucu karena mesinnya meminta manusia gagal, tapi sting-nya
  lebih lemah (tidak ada perbandingan dengan robot yang sempurna). Versi
  final dipilih karena sting akhirnya lebih keras head-to-head.

## Humanize pass (creative, --lang=en, di sesi builder)

Dibaca: skill humanize-skills + references/core-rules.md + references/modes/creative.md.
Input satu baris (<100 kata) → skip scoring, langsung ke pass. Hasil: NO EDIT.
Alasan: tidak ada formulaic opener, banned vocabulary, negative parallelism,
atau summary close; ritme sudah tidak rata (kalimat medium + klausa pendek
menohok); citra konkret (traffic light, miss, robot pengganti); suara mesin
yang khas, bukan "smooth, polished, competent" generik. Mode creative
menegaskan "no change, and here's why" adalah hasil yang valid — tidak ada
yang diubah.

## Verifikasi orisinalitas

- Tidak ada tabrakan persis dengan 865 judul submission.
- Frasa pembeda ("trains the robot", "replaces you", "never missed one"):
  masing-masing 0 kemunculan di seluruh judul live.
