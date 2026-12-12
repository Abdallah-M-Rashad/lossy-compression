# lossy-compression

**Course:** Data Compression
**Problem:** 1 — Predictive coding + Exp-Golomb
**Team number:** _(to be confirmed by the project lead)_

## Overview

A lossy compressor that writes compressed bits to a real file and a decoder
that rebuilds the image or video from that file alone. The method is measured
on the team's own data and compared against the uniform-quantizer baseline
from the lecture, which it must beat.

## Fixed requirements (from the brief)

- Compressed data is written as bits in a real file; the compression ratio is
  computed from the file size on disk: `CR = 8 × pixels / file bits`.
- Everything counts: the decoder may use only the file, so the header
  (width, height, settings), codebook/tree data, and any other parameters are
  stored inside it.
- Every compression step is implemented by the team. Allowed libraries:
  Python, NumPy, OpenCV / imageio / Pillow **only** to read images and frames
  and resize them, and matplotlib. Ready-made compression is not allowed
  (`cv2.imencode`, JPEG/PNG as output, `zlib`, `pickle`, `np.save`,
  scikit-learn/SciPy k-means, …).
- Required top-level names in the submission file (exact names/parameters):
  `TEAM`, `PROBLEM (= 1)`, `DATA`, `SETTINGS` (at least 5 values), and the
  functions `write_bits`, `read_bits`, `encode_image`, `decode_image`,
  `encode_video`, `decode_video`.
- Baseline: uniform quantizer with `k = 1…7` bits per pixel,
  `step = 256 / 2^k`. The method must beat it on the rate–distortion curve.

## Data

Both datasets are prepared by the team:

- **Photos:** at least 20 photos taken by the team, of at least 4 types
  (outdoor, indoor, text/documents, low light, …), converted to grayscale
  (8 bits per pixel), long side at most 512 pixels.
- **Videos:** at least 2 videos of 10 s or more — one from a still camera, one
  from a moving camera — converted to grayscale, 320×180, every 2nd frame
  kept (15 frames/s), at most 15 s.

No photos of people without their agreement, and nothing private.

The submitted file declares one final branch in `DATA` (`"photos"` or
`"videos"`). That branch is recorded by the project lead before the
measurement runs in Section 4; the official measurements and report curve
cover the declared dataset.

## Repository Structure

```
.
├── src/       # codec modules during development     — Sections 1–3
├── data/      # dataset preparation and inventory   — Section 3
├── results/   # measurements and plots              — Section 4
├── docs/
│   └── report.pdf                                  — Section 4
└── README.md
```

## Collaboration

- Section assignments are made by the project lead.
- Each member works in a fork of this repository and submits changes to the
  project lead.
- The project lead reviews submissions and either accepts them or requests
  modifications.
- The final single submission file (`team_<number>.py` or
  `team_<number>.ipynb`) is assembled from the accepted sections before
  submission.

## Submission

1. `team_<number>.py` or `team_<number>.ipynb` — one file with everything.
2. Report (PDF, at most 6 pages) — data thumbnails, rate–distortion curve
   against the baseline (whole dataset and per type or video), CR/RMSE table
   for every setting, answers to the report questions, and who did what.
3. Dataset — Drive link.

## Work Breakdown

| Section | Title | Issue |
|---|---|---|
| 1 | Bitstream & Coding Primitives | [#1](../../issues/1) |
| 2 | Image Codec (DPCM + Exp-Golomb) | [#2](../../issues/2) |
| 3 | Video Codec & Dataset Preparation | [#3](../../issues/3) |
| 4 | Baseline, Measurement, Final Assembly & Report | [#4](../../issues/4) |
