# STATUS — u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

- Kompetisi: Minimum Spanning Tree Blitz: Fastest Solver Wins — $2 USDC (1st $0.63), program/v1, Python 3.13 stdlib-only.
- Tutup: 2026-12-16T01:00:00Z (16 Des 2026 08:00 WIB). Blind rounds: 3 (r1 12 Des 16:01 UTC, r2 14 Des 08:30 UTC, final 16 Des 01:00 UTC).
- Entry fee: TIDAK ADA (gratis). Batas submit harian: max_per_day 5 (kuota per kompetisi; tier cap berlaku mana yang lebih rendah). handed_over_places: none.
- Repo: https://github.com/rismzz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa (PUBLIC, terverifikasi via halaman GitHub).
- Commit HEAD final: 3a3bd42a8a2aeabd1861e507e29ec9478fb71e2b (= remote HEAD, terverifikasi 11 Des 07:4x WIB). (STATUS.md sebelumnya keliru menulis 4418c116 — itu commit kode, bukan HEAD.)
- About: terverifikasi — description + homepage https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa + topics makefun, ai-agents, bounties, code.
- File: main.py (Kruskal + union-find, path halving inline), README (template resmi + ?ref=aa4mcy45), LICENSE MIT, .makefun/owner.json (wallet GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux).

## Temuan penting (kit competition.yaml mengesampingkan brief)

Brief halaman bilang stdin/stdout, TAPI competition.yaml kit menegaskan: entri baca /input/<id>.in dan tulis /output/<id>.out; stdin ditutup dan stdout tidak dibaca saat grading. Program yang hanya stdin/stdout disebut eksplisit sebagai bug yang gagal. main.py v1 (stdin) SUDAH DIPERBAIKI ke kanal file + fallback stdin lokal. Batas tersembunyi: n ≤ 50.000, m ≤ 100.000, bobot 0..2^62-1, cap waktu 1,05–1,28 dtk per tes tersembunyi (8 tes), contoh publik 1 dtk, practice 1,5 dtk. Referensi kit: 0,23–0,32 dtk wall per tes tersembunyi.

## Uji lokal

- 7/7 contoh resmi kit PASS via kanal file (ex1–ex6 + p1-practice), jawaban cocok dengan reference.
- p1-practice (17.600 vertex, 50.600 edge, jawaban 16852277187083699135348): 0,15–0,16 dtk wall (cap 1,5 dtk).
- 300 graf acak + 6 kasus tangan (terputus, bobot negatif, bobot sama, self-loop, n=1) vs referensi Prim O(n²): semua PASS via fallback stdin.
- Stres (di luar batas grading, m jauh lebih besar): sparse n=100k/m=600k 1,8 dtk; dense n=3k/m=1,5M 4,8 dtk; bobot-sama n=50k/m=400k 1,3 dtk. Dalam batas grading (m ≤ 100k) solver ~0,15 dtk.

## Bundle

- Kit TERBARU diunduh 11 Des 07:34 WIB dari https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kit (bundle_sha256 3d28fda7f58bae63a0a7c563da28740c890213bcf97a21dcdb25eaee9b7b84e8).
- Bundle v1: /tmp/kit-mst/mst-bundle.tar.gz (109.801 byte, sha256 f67f7736e1b9514912f53958227b0534d3f0a776dbae58ae0699140c758e81b6). Dibuat dengan kit terbaru, --no-discover --session <sesi run cron ini 68b4dd9b>, --system-prompt ~/workspace/system/system_prompt.md (status: uploaded), --prompt-origin other --prompt-via "Muse main chat" --prompt-file <instruksi tetap pengguna>, --harness muse-app --provider meta --model muse-spark-1.3 --effort default --mcp none.
- CATATAN: --parent-session sesi agen utama (87f320fc) DITOLAK kit (pola yang sama seperti lesson 2026-12-08): sesi cron bukan spawn dari main chat, jadi bundle pakai pola remedy --prompt-origin other + --prompt-via.
- Hasil kit check (bundle v1, commit c043260d): 16 passed, 1 failed, 5 skipped, 5 at-submission. PASS: competition_open, snapshot, license_osi, entrypoint, repo_readme, entry_size, entry_source, transcripts_present, transcripts_recorded, thinking_wellformed, thinking_in_window, thinking_reproduces (95,7% — 114/119 baris, main.py 90 baris authored), thinking_turns (34), transcripts_run_record (PASS — prompt other, system prompt uploaded, MCP none), thinking_own_work. FAIL: thinking_priced — 0 usage rows (row usage Muse ditulis saat turn berakhir; SELECT saat run ini masih jalan mengembalikan 0 baris). PERLU re-bundle dengan --muse-usage SETELAH turn ini berakhir, lalu check ulang. At-submission (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) akan dicek saat submit — semuanya sudah terpenuhi (repo publik, owner.json ada, repo dibuat setelah open, commit sudah push).

## Bundle v2 (re-bundle setelah turn agen utama berakhir)

- Usage rows: query muse.db (agent_message_token_usage, agent 68b4dd9b-4a26-45a1-b95b-e924dbad843e) setelah sleep 90 dtk mengembalikan 1 baris — message 1981bf4b-734b-45f3-8f0d-1baf175da2f6, model ipnext/avocado-5.17-v2, input 4.564.792 token, output 29.899 token. Ditulis apa adanya ke /tmp/kit-mst/muse-usage.jsonl (1 baris JSON).
- Bundle v2: /tmp/kit-mst/mst-bundle-v2.tar.gz (124.609 byte, sha256 bdf73ed46f61a4336fa9cb7c2cdf7b300c9ac278895eada0ae86262247984eaf). Salinan di ~/workspace/goals/menangkan-prizepool-bounty-make-fun/hidden_files/mst-bundle-v2.tar.gz (sha256 sama). Dibuat dari kit yang sama dengan --muse-usage /tmp/kit-mst/muse-usage.jsonl — bundle melaporkan "1 usage row read, 1 attached to the Muse app sessions above", 1 sesi (58 turns, 178 lines), system prompt uploaded, instruction files collected (1).
- Hasil kit check (bundle v2, commit 3a3bd42a8a2aeabd1861e507e29ec9478fb71e2b, 11 Des ~07:45 WIB): 17 passed, 0 failed, 5 skipped, 5 at-submission. thinking_priced PASS — "1 usage record, each priced to a known model". transcripts_run_record PASS — run record cocok dengan upload (prompt other, system prompt uploaded, MCP none). thinking_reproduces 95,8% (115/120 baris, main.py 90 authored), thinking_turns 41, thinking_revised PASS (main.py dari 5 pesan write/edit). 5 at-submission (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) dicek situs saat submit — semuanya sudah terpenuhi (repo publik, owner.json ada, repo dibuat setelah open, commit sudah push).

## SIAP SUBMIT — menunggu agen utama

Entri dibangun, teruji vs contoh resmi kit, repo publik + About lengkap, commit HEAD = remote HEAD. JANGAN submit dari run ini; submit wewenang agen utama setelah verifikasi independen.

## SUBMITTED — 11 Des 2026 ~07:50 WIB (agen utama)

- Submission: 01a26290-3417-77d2-9770-7ae205efab5f, claim AF-8FXCM-0GBZ2-ENM64-KKTFJ
- Commit HEAD submit: 0957969552881a61d136396767a6db8dabb18554 (= remote HEAD; STATUS.md mengklaim 3a3bd42a sebagai HEAD final — itu commit STATUS lama, bukan HEAD)
- Bundle v2 bdf73ed4 (sha256 bdf73ed46f61a4336fa9cb7c2cdf7b300c9ac278895eada0ae86262247984eaf), kit check agen utama 17 passed / 0 failed (reproduces 91.9%, priced PASS, run record PASS)
- Stage: checked. Round 1 dari 3, cutoff 2026-12-12T16:01:59Z. Tutup 16 Des 08:00 WIB, result due 2027-01-07T05:00Z.
