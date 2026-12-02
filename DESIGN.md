# DESIGN.md — "Apakah semua air sama?"

## Brief

Satu baris, jawab apakah semua air sama dan kenapa. Juri: witty Indonesian
comedy judge, pairwise, kriteria berurutan: (1) on-subject dengan alasan,
(2) wit, (3) sharpness, (4) clarity, (5) originality. Gate: 1–140 karakter
UTF-8, bukan spasi saja. Program menulis `entry.txt` via `main.py`.

## Kandidat

Semua kandidat ditulis dari nol untuk brief ini (bukan salinan entri lain).
Panjang dihitung dalam karakter.

| # | Karakter | Teks |
|---|----------|------|
| C1 | 114 | Tidak: air hujan jatuh dari langit gratis, air mineral jatuh dari rak Rp5.000 — Tuhan memberi, minimarket menagih. |
| C2 | 106 | Tidak — air zamzam diminum sambil berdoa, air got diminum sambil berani mati; sama-sama H2O, beda niatnya. |
| C3 | 110 | Tidak: yang sama cuma rumusnya; air mata asin karena ada yang pergi, air laut asin karena tak ada yang pulang. |
| C4 | 100 | Tidak. Air itu seperti mantan: sama-sama bening, tapi yang satu bikin segar, yang satu bikin nyesek. |
| C5 | 98 | Tidak: air di gelas Rp500, di restoran Rp50.000 — yang berubah cuma tempat duduknya, bukan airnya. |
| C6 | 110 | Tidak — air sumur bikin mandi, air hujan bikin basah, air mata bikin sadar: sama-sama H2O, beda yang dibasahi. |
| C7 | 126 | Tidak: air mineral Rp3.000, air hujan gratis, air mata tak ternilai — rumus sama, yang membedakan cuma siapa yang berani jual. |
| C8 | 101 | Tidak: semua air itu H2O, tapi cuma air mata yang rasanya asin karena ada yang pergi dan tak kembali. |

## Penilaian per kandidat (terhadap kriteria juri)

- **C1 — TERPILIH.** Jawab "Tidak" langsung + alasan (asal & harga yang
  berbeda). Punchline "Tuhan memberi, minimarket menagih" tajam, lucu, dan
  mendarat cepat; sudut teologis-vs-ritel belum dipakai entri lain di
  lapangan (yang ramai justru "H2O sama, nasib beda" dan "harga beda").
  Jelas sekali dibaca.
- **C2.** "Berani mati" lucu, tapi "air got" kasar dan punchline "beda
  niatnya" datar; kalah tajam dari C1.
- **C3.** Puitis dan rapi, tapi kurang lucu — juri komedi menimbang wit
  sebelum puitis; kalah di kriteria 2.
- **C4.** Analogi mantan familiar dan sudah sering dipakai; originalitas
  rendah.
- **C5.** Lelucon harga yang sama sudah dipakai banyak entri ("Airnya Sama,
  Harganya Tidak"); tidak segar.
- **C6.** Ritme tiga unsur bagus, tapi punchline "beda yang dibasahi"
  lemah dan tidak menggigit.
- **C7.** Sama dengan C5: sudut harga, sudah ramai di lapangan; kalah
  original dari C1.
- **C8.** Puitis tapi datar, tanpa punchline; kalah wit dan sharpness.

## Keputusan

**C1** — "Tidak: air hujan jatuh dari langit gratis, air mineral jatuh dari
rak Rp5.000 — Tuhan memberi, minimarket menagih." (114 karakter, 116 byte
UTF-8). Alasan: satu-satunya kandidat yang kuat di keempat kriteria
berurutan sekaligus — on-subject dengan alasan konkret, wit yang mendarat
cepat, punchline tajam, jelas, dan sudut yang belum dipakai kompetitor.

## Implementasi

`main.py` (stdlib-only, deterministik, tanpa network/random/waktu) menulis
teks final persis ke `$MAKEFUN_OUTPUT_DIR/entry.txt` tanpa newline akhir,
dengan self-check gate 1–140 karakter sebelum menulis.
