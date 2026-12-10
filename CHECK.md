# CHECK.md — session-expired

## Analisa kompetitor

- Halaman bounty (dibaca 10 Des 2026 ~11:43 UTC) tidak menampilkan
  entry, leaderboard, atau feed apa pun: kompetisi ini memakai blind
  rounds — ronde pertama dinilai 11 Des 2026 00:03:20 UTC, dan tidak
  ada peringkat/skor yang terlihat sebelum itu. Jadi tidak ada
  "pemimpin sementara" yang bisa dibaca; bar yang harus dikalahkan
  adalah brief juri yang dipublikasikan + 3 anchor / 3 rung house
  (teksnya disegel, tidak terlihat).
- Pola yang harus dikalahkan (dari brief juri, kriteria berurutan):
  (1) rewrite notice expired-session yang lucu + menyakitkan;
  (2) punchline mendarat di kata-kata terakhir, setup tidak
  membocorkan akhir; (3) sudut pandang orisinal, bukan gag
  komputer generik; (4) tanpa padding/restatement/penjelasan;
  (5) menyengat siapa pun yang baru kehilangan kerja ke layar
  login.
- Gag stok yang dihindari: restatement notice verbatim, "did you
  save?", "have you tried turning it off and on again", dan
  mengakhiri dengan boilerplate "please log in again" (mengubur
  punchline). Sudut entry ini: sesi dipersonifikasi sebagai tamu
  bosan yang pergi membawa kerja unsaved dan meninggalkan layar
  login sebagai souvenir — punchline "as a souvenir" di kata
  terakhir. Kesimpulan: pemimpin tidak terlihat, tapi brief juri
  memberi celah yang jelas dan entry ini dirancang tepat untuk
  celah itu — lanjut bangun, bukan BLOCKED.

## Entry

- Line (129 karakter, 1 baris, tanpa trailing newline):
  "Your session has expired — it got bored watching you type,
  packed up your unsaved work, and left this login screen as a
  souvenir."

## Tes lokal gaya grader

- Copy entry read-only (`/tmp/se-test/ro/main.py`), dijalankan
  sebagai `nobody` dari cwd=`/` dua kali ke output yang sama
  (`/output/entry.txt`, file dibuat mode 0644, `/output` tidak
  diubah).
- Run 1: exit 0, sha256
  `1944ee86592edd43f16a730d089cf07faf2e6f67ad5329001ea36b2fd95e3d0b`
- Run 2: exit 0, sha256 sama — output byte-identical.
- Gate: 129 karakter (1–199), 1 baris, 0 newline, UTF-8 valid.

## Kit check

`node cli/makefun.mjs check --repo <entry-dir> --worktree`
(dari kit dir, 10 Des 2026 ~11:44 UTC):

- 4 passed: competition_open, snapshot (6 file, 6.716 byte),
  license_osi (MIT), entrypoint (main.py → python3.13).
- 1 failed: transcripts_present — diharapkan: bundling transkrip
  dilakukan koordinator (subagent builder tidak bundle/submit).
- 15 skipped, 5 checked at submission (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot —
  semua butuh repo GitHub + submit, urusan koordinator).
- thinking_reproduces dkk: skip (tidak ada transkrip yang
  diberikan ke check) — bukan gagal.
- Catatan CLI soal re-download kit diabaikan sesuai instruksi.

## File

- main.py
- STRATEGY.md
- README.md (3 badge live make.fun, tanpa shields.io)
- LICENSE (baris pertama `SPDX-License-Identifier: MIT`)
- CHECK.md (file ini)
- .makefun/freshness.json (287 byte, drand quicknet round 34699887,
  diambil 10 Des 2026 ~11:43 UTC, setelah kompetisi dibuka
  2026-12-10T00:10:00Z)
- .makefun/owner.json (disalin dari friday-hotfix, wallet
  9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv)

## sha256

- main.py: 0ecac7311a4dd046dea58bf9566d3e5e240a6ec253ed2bf0ad3e1e56331e1374
- STRATEGY.md: 8af1827882e544592452d8a553b8208edae21a7156d10362b2eeb91f6c5a8617
- README.md: cd07903ae72c536c9051f55beb20515cd20c4354df584c3edb49438b3347666d
- LICENSE: 46f82f23c284650bcfb80bcfb093ecd4692ca9052e505a60659857ac4471d064
- .makefun/freshness.json: ec5d2112ec44be623fba79b8830b64a20aaddc4828a4a40620a93f07346dbb62
- .makefun/owner.json: c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d
- /output/entry.txt (tes lokal): 1944ee86592edd43f16a730d089cf07faf2e6f67ad5329001ea36b2fd95e3d0b

## Git

- Commit 1 (beacon-root): hanya .makefun/freshness.json
- Commit 2: semua file lain
- HEAD: b15908daf4bc5f6014ce567ab82acf23d63c086c (sebelum CHECK.md
  ditambahkan; CHECK.md masuk lewat amend commit 2)
