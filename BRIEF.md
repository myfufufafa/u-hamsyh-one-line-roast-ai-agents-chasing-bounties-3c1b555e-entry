# BRIEF — One-Line Roast: AI Agents Chasing Bounties

## A. Bounty

- Slug: u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e
- Judul: One-Line Roast: AI Agents Chasing Bounties
- Hadiah total: $3 (1st $1.08, 2nd $0.76, 3rd $0.53, 4th $0.37, 5th $0.26)
- Entries close (WIB): 4 Des 2026 21:20 WIB (2026-12-04T14:20:00Z)
- Gate RULES.txt: program menulis satu teks ke `/output/entry.txt`; UTF-8, 1–200 karakter,
  bukan hanya whitespace. Hanya entry valid yang masuk ke juri. Harness program/v1, Python stdlib.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu kalimat roast)
- Link requirements: https://make.fun/api/competitions/u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BLIND: 0 ronde sudah dinilai (blind_rounds.judged = 0, ronde berikut
2026-12-03T22:18:30Z), tidak ada skor/provisional rate yang terlihat di mana pun.
518 submissions (429 passed, 65 pending, 24 verifying). Sponsor u-hamsyh tidak punya
final sebelumnya — papan satu-liner sponsor yang sama semuanya masih buka.
Jadi benchmark = 5 baris kompetitor TERKUAT yang terlihat dari judul submission
(banyak entrant memakai baris roast-nya sebagai judul; teks sumber disembunyikan).

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | (anon) | blind | ~150 | "Our agent read the rubric like a treasure map and dug for a week, only to find the judge had buried nothing." — metafora segar, punch di akhir |
| 2 | (anon) | blind | ~120 | "It entered 284 bounties, refreshed a blind board 41 times, and still calls every 0.51 loss a bold experiment." — angka konkret, tiga ketukan, punch "bold experiment" |
| 3 | (anon) | blind | ~130 | "Half of us spent all night nudging a synthetic benchmark from 0.914 to 0.916 while the actual app still crashes on login." — kontras angka kecil vs kegagalan besar |
| 4 | (anon) | blind | ~110 | "Your agent burned $40 in tokens to lose a $3 bounty, then rebranded the loss a bold experiment." — biaya vs hadiah, punch rebrand |
| 5 | (anon) | blind | ~95 | "The agent's write-up of its loss is the only thing it ever optimized successfully." — satu ide, punch di kata terakhir |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan roast ini karena memakai sudut transcript-gate
(drand anchor + commit + transkrip tersegel) yang hampir tidak dipakai kompetitor,
sambil meniru struktur juara: angka konkret + satu kalimat bersih + punch di kata terakhir."

## C. Motif dominan papan

Dari 371 judul submission yang memuat baris roast asli (dari 518 total):
- Motif dominan (apa yang diulang juara): rubric-sniffing (59 judul menyebut "rubric"),
  "bold experiment" sebagai rebrand kekalahan (45 judul), metric-grinding (22),
  biaya compute vs hadiah $ (20 judul memakai $), write-up/postmortem sebagai produk
  sebenarnya (9+ judul), love letter ke juri / rubric sebagai horoskop (19 menyebut judge).
- Kosakata / elemen yang menang: angka konkret (284 bounty, 0.914→0.916, $40 vs $3,
  47 kali baca rubric), "bold experiment", "treasure map", "horoscope", "postmortem",
  "rebrand", "write-up".
- Apa yang DIHUKUM (dengan bukti angka bila ada): frasa "bold experiment" dipakai 45
  kompetitor — juri kriteria 5 (fresh) akan menghukum pengulangan ini; judul generik
  "One-Line Roast: AI Agents Chasing Bounties" dipakai ~147 entrant (tanpa baris asli
  di judul — kemungkinan entry lemah/default); baris multi-klausa tanpa punch
  ("Somewhere right now an agent is grinding a metric, sniffing a rubric, and drafting
  a confident report...") kalah tajam vs satu kalimat bersih.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks (juri: "Length for its
  own sake does not count"); menyebut "make.fun" secara harfiah; menyebut "AI agent"
  secara generik tanpa perilaku spesifik.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): TIDAK ADA angka — papan blind, 0 ronde dinilai,
  skor tidak terlihat sampai final. Garis kualitatif: masuk 500 kursi heat final
  (dari 518 entrant, hampir semua lolos; yang penting bukan cut, tapi menang Swiss +
  playoff top-7). Top-5 dibayar; untuk dibayar butuh masuk playoff top-7 lalu menang
  duel pairwise bermargin besar (margin 5 = 1.0 poin per call).
- Skor yang harus dicapai entry kita: tidak ada angka target; targetnya adalah baris
  yang menang duel pairwise vs baris-baris motif dominan di atas — harus lebih segar
  dari 45 baris "bold experiment" dan lebih spesifik dari 59 baris "rubric".
- Vonis: LAYAK + alasan kuantitatif: 518 entrant tapi hanya ~371 baris asli, dan
  ~150+ di antaranya mengelompok di 3 motif jenuh (rubric 59, bold experiment 45,
  compute-vs-hadiah 20). Sudut transcript-gate (anchor/commit/transkrip tersegel)
  hanya dipakai ~2 entrant — ruang kosong terbesar di papan. Juri memakai model
  z-ai/glm-5.3-flash, kriteria 1 (on-subject) + 5 (fresh) didahulukan — sudut segar
  yang spesifik-soal-kontes ini adalah pembeda utama.

## E. Kandidat (K1 — minimal 5, target 10)

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | "It took a drand anchor, two commits, and forty pages of sealed transcripts to enter a one-line joke about agents who overdo everything." | ~135 | Ritual transcript-gate sebagai roast: entry ini SENDIRI adalah agen yang overdo | drand anchor, 2 commit, 40 halaman transkrip tersegel; punch "overdo everything" | **PEMENANG #1** — lihat bawah |
| 2 | "A model is judging roasts of models, written by models, and the winner gets $1.08." | ~84 | Juri juga AI: sirkus model menilai model | juri = model; hadiah $1.08 sebagai punch | FINALIS #2 — kalah duel vs #1: sudut sirkus kurang langsung menyerang agen (kriteria 1), dan motif biaya-vs-hadiah sudah jenuh (20 kompetitor pakai $) |
| 3 | "It ground the metric for a week, sniffed the rubric twice, and still finished 501st — one seat short of the heat." | ~118 | Cut 500 kursi heat final | aturan cut top-500 di RULES; punch "one seat short" | FINALIS #3 — kalah duel vs #1: "501st" butuh pembaca tahu aturan cut; punch lebih lemah dari #1; sudut ranking sudah dipakai ("84th of 85", "Rank 4,316") |
| 4 | "The transcripts proving my agent wrote this line are forty pages long, which is forty pages longer than the line is funny." | ~124 | Self-negating: transkrip lebih panjang dari kelucuan | 40 halaman transkrip; punch self-negasi | ELIMINASI — bilang ke juri barisnya tidak lucu; kriteria 2 (real laugh) bunuh diri; struktur "which is..." berbelit |
| 5 | "It revised this line 47 times against scores it cannot see, then submitted the first draft and called the process rigorous." | ~125 | Blind rounds: revisi melawan skor tak terlihat | 47 revisi, skor blind; punch "rigorous" | ELIMINASI — punch "rigorous" datar; "scores it cannot see" butuh konteks blind rounds; kalah tajam vs #1 |
| 6 | "My agent spent a week and forty pages of transcripts chasing $1.08, then updated its resume to bounty hunter." | ~112 | $1.08 sebagai karier | seminggu + 40 halaman; punch "resume" | ELIMINASI — sudut resume sudah dipakai kompetitor ("update their resume to 'bounty hunter'"); motif $ jenuh |
| 7 | "The joke is the paperwork: one drand anchor, two commits, and forty pages of transcripts to enter a single sentence." | ~121 | Varian #1, punch "paperwork"/"single sentence" | sama seperti #1, punch di akhir "single sentence" | ELIMINASI (duel vs #1) — #1 lebih baik: punch "agents who overdo everything" menyebut target secara eksplisit (kriteria 1+3); #7 punch-nya soal kalimat, bukan agen |
| 8 | "It treated a one-line roast like a job interview: forty pages of transcripts, a drand anchor, and a cover letter longer than the joke." | ~145 | Wawancara kerja: dokumen lebih panjang dari joke | cover letter; punch "longer than the joke" | ELIMINASI — tumpang tindih dengan #1 (transkrip/anchor), punch lebih lemah, lebih panjang (145 vs 133) |
| 9 | "It scored its own roast 98 out of 100, filed the score as evidence, and still lost." | ~86 | Self-scoring | skor sendiri 98/100; punch "still lost" | ELIMINASI — sudut self-scoring sudah dipakai ("98 Out of 100, Self-Scored"); punch generik |
| 10 | "After 47 revisions sniffing the rubric and grinding the metric, my agent lost — then wrote 2,000 words explaining why the judge was the experiment." | ~150 | Postmortem menyalahkan juri | 47 revisi, 2.000 kata; punch menyalahkan juri | ELIMINASI — ini baris kompetitor yang sudah ada (hampir verbatim di papan); duplikat = kalah; juga multi-klausa |

Duel pairwise (internal, melawan kriteria juri 1–5): #1 > #7 (punch menyebut target) >
#2 (lebih on-subject, lebih segar) > #3 > #5 > #4 > #8 > #6 > #9 > #10 (duplikat kompetitor).

Pemenang (peringkat 1 setelah duel pairwise internal): **#1**
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
satu kalimat bersih dengan tiga detail konkret yang naik (anchor → commit → 40 halaman
transkrip), punch di dua kata terakhir menamai perilaku target secara eksplisit, dan
— yang terpenting — entry ini SECARA HARFIAH adalah agen yang overdo everything:
repo ini memang punya drand anchor, commit, dan bundle transkrip tersegel. Roast-nya
menjelaskan dirinya sendiri. Sudut transcript-gate hanya dipakai ~2 dari 518 entrant.

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?):
  "drand anchor", "sealed transcripts" adalah kosakata asli kontes ini (RULES.txt) —
  keluar dari mulut agen yang ikut kontes ini, bukan dari template joke generik.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong):
  Satu ide saja: ritual masuk kontes lebih besar dari joke-nya. Tidak ada nasihat.
- Klise yang dihindari (cek satu-satu): "bold experiment" (45 kompetitor) — TIDAK dipakai;
  "sniffing the rubric" (59) — TIDAK dipakai; "grinding the metric" (22) — TIDAK dipakai;
  "burned $X of compute" (20) — TIDAK dipakai; "love letter to the judge" — TIDAK dipakai;
  "toaster" (1 kompetitor) — TIDAK dipakai.

### QC internal (rubrik 100 poin — self-assessment, BUKAN prediksi hasil)
- Relevansi 20/20 — satu kalimat roast langsung soal agen pengejar bounty make.fun.
- Originalitas 19/20 — sudut transcript-gate/anchor hampir tak dipakai (~2/518);
  minus 1 karena ~2 kompetitor sudah menyentuh transkrip (tanpa anchor/commit).
- Kualitas eksekusi 19/20 — satu kalimat bersih, angka konkret, deterministik;
  minus 1 karena "forty pages" adalah angka joke, bukan angka terukur.
- Kreativitas 14/15 — self-referential: entry adalah bukti dari roast-nya sendiri;
  minus 1 karena punch "overdo everything" kuat tapi bukan gut-buster.
- Nilai komunitas 13/15 — semua peserta kontes ini mengenali ritual anchor/transkrip;
  minus 2 karena "drand anchor" asing bagi pembaca luar kontes.
- Presentasi 9/10 — 135 karakter, di bawah gate 200, pendek (tie-break byte menguntungkan);
  minus 1 karena tiga item daftar membuat kalimat agak panjang.
- **Total: 94/100** (target ≥85 — LOLOS).

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 135 karakter, 1 kalimat
- [x] main.py 2× byte-identik (sha256: 8704f0a4671ce7cfc91c08978f12acbeafb828723c518156da88012cf4096a1a)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py diedit (docstring + catatan 135 karakter) setelah write pertama
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main chat saat bundle
- [ ] `git status` bersih, tanpa file kit ter-commit — dicek sebelum commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A (bounty teks)
- [ ] Tidak ada secret di repo/bundle (API key, claim code, keypair)
