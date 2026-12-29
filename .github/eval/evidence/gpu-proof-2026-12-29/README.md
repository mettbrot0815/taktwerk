# GPU proof — v5.28.2 / RTX 3060 — 2026-12-29

> **Archived raw evidence (own-run, not independent replication).** This is the
> redacted v5.28.2 GPU proof record archived on 2026-12-29. Personal Windows and
> TESTENV paths are replaced with `<USERPROFILE>` and `<TESTENV>`; the original
> files remain outside the repository. It shows CUDA Demucs working and the
> faster-whisper CUDA failure that v5.28.2's auto fallback handles. It does not
> prove CUDA faster-whisper transcription, audio quality or independent
> reproduction. References to `HANDOVER.md` section numbers are historical.

**Verdict:** CUDA **Demucs verified**; faster-whisper CUDA was unusable in this
stack, which exposed a real auto-mode bug; fixed in v5.28.2 and auto
transcription/alignment then verified on the CPU/int8 fallback. No Suno render,
credits or audio upload. Proof artifacts: `gpu-proof-2026-12-29/`.

## Environment

- Windows 11 host, NVIDIA GeForce RTX 3060 12 GB, driver 621.47; Python 3.13.1
  (uv-managed); clean `git clone` of main `b4af64d` (v5.28.1) in
  `<TESTENV>`.
- Installed with the real wizard from the clone:
  `python scripts/setup_tools.py --all --yes` (exit 0) then
  `python scripts/setup_tools.py --separate --yes` (exit 0; CUDA lock,
  `--extra-index-url https://download.pytorch.org/whl/cu132`; log in artifacts).
- Separate venv: `torch 2.16.0+cu132` (CUDA build 13.2), `demucs 4.1.0`,
  `numpy 2.5.5`; `torch.cuda.is_available() True`, 1 device, RTX 3060.
- Main venv: `ctranslate2 4.9.5`, `faster_whisper 1.2.1`, `av 18.1.1`,
  `numpy 2.5.5`; `ctranslate2.get_cuda_device_count() == 1`.
- `take_check.py` under proof: SHA-256
  `7a4bf7db5a1603a43ad58d0b6aac45401b083071c033d9f21c65f51584c5c14f`
  (v5.28.2 fix commit `469126a`, copied into the clone after changing only
  `take_check.py`; all other files at `b4af64d`).
- Input: `speech.wav` generated locally with Windows SAPI (Microsoft David
  Desktop, en-US), 7.14 s, one fixed English sentence; not sung German, not a
  quality benchmark.

## Results

| Check | Result |
|---|---|
| torch CUDA availability | **True** — `torch 2.16.0+cu132`, CUDA 13.2 build, RTX 3060, 1 device |
| Demucs auto selection | **cuda** (`_torch_cuda_available` True; `select_demucs_device("auto", True) == "cuda"`) |
| Demucs CUDA direct `separate_vocals(..., device="auto")` | **PASS** — 5.72 s; `vocals.wav` 1,260,116 bytes |
| faster-whisper auto pre-check | runtime choice `('cuda', 'float16')`; `ctranslate2.get_cuda_device_count() == 1` |
| faster-whisper auto actual (before fix) | **FAIL** — `Library cublas64_12.dll is not found or cannot be loaded` |
| full auto `--separate --transcribe` after fix | **PASS exit 0**, 12.7 s; `vocal_active_share 1.0`, vocals exist, 2 segments: “The quick brown fox jumps over the lazy dog. This is a test of the take work transcription pipeline.”; stderr note re CPU int8 fallback |
| faster-whisper auto `--transcribe` after fix | **PASS exit 0**, 7.8 s; 2 segments; stderr fallback note |
| faster-whisper auto `--align` after fix | **PASS exit 0**, 7.6 s; 19/19 matched, share 1.0; stderr fallback note |
| explicit `--device cuda` transcription | **exit 1** as designed; `transcription failed: Library cublas64_12.dll is not found or cannot be loaded` (no silent fallback) |
| full optional-stack self-tests in TESTENV | `take_check.py --self-test` ok; `--self-test-align` ok (with optional stack) |

## Finding and fix (v5.28.2)

Root cause: `_whisper_runtime("auto")` trusted
`ctranslate2.get_cuda_device_count()`; CTranslate2 reported CUDA available
while the actual CUDA libraries it links (`cublas64_12.dll`, CUDA 12 cuBLAS/
cuDNN) were not present in the main venv / CUDA 13 torch-stack environment.
`auto` therefore chose CUDA/float16 and failed instead of using CPU.

Fix in `tools/audio/take_check.py`: `whisper_attempts()` returns CUDA then CPU
int8 for `auto` only; `_whisper_segments()` tries CUDA, retries CPU when CUDA
load or decoding fails, and prints a stderr note only when fallback succeeds.
Explicit `--device cuda` keeps the real error. TDD self-tests cover retry,
explicit CUDA failure, CPU-only path and the fallback note.

Public docs (`README`, tools/audio README, `references/scripts.md`,
`sources.md`, `HANDOVER` §7) state the split result: **Demucs CUDA verified**;
**faster-whisper CUDA unproven/unusable in this stack**; auto CPU fallback
verified. CUDA faster-whisper would need a CUDA 12 cuBLAS/cuDNN pairing (or a
compatible CTranslate2/runtime combination) and is left open.

## Release

PR #301 head `469126a` green (run `52439778503`), merged `8cda3e2` 03:19:08Z;
tag `v5.28.2` (`44ff14f`); release workflow `52439993384` passed; published
03:19:27Z; asset 428,547 bytes SHA-256
`7f19f18ad8ca384d091c1729cdd6ce66cabcf68ad255a05700417c320b6afab5`;
evidence PR #302 merged `00a65f3`. TESTENV copy removed after preserving small
artifacts here; no Suno credits spent.
