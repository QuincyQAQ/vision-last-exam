# Authoring Notes — `art-etching-state-order-001`

## Design & Provenance

- **Domain / Capability / Modality:** `D10 Arts & Media` × `I. Micro-Perception` × `multi_image`
- **Source:** National Gallery of Art Open Data (`NationalGalleryOfArt/opendata`, Washington, D.C., `CC0-1.0` Public Domain dedication). All 36 images are primary NGA IIIF museum scans of historical copperplate impressions with zero living-human photographs (`strict_zero_face`) and zero audio (`audio_removed = true`).
- **Curated 8-Plate Series (36 images, `8.5 MiB` total, all `<= 1024 px`, EXIF/XMP stripped, outer margin annotations removed while preserving full copperplate work):**
  1. `plate_A` — Mary Cassatt, *In the Omnibus* (Mathews & Shapiro no. 7; 5 states: `ii, iii, iv, vi, vii / vii`)
  2. `plate_B` — Thomas Butts, Jr. after William Blake, *Lear and Cordelia* (Bindman 412; 5 states: `i–v / v`)
  3. `plate_C` — James McNeill Whistler, *La Marchande de Moutarde* (MacDonald et al. no. 20; 4 states: `i, ii, iii, v / v`; platemark-aligned so lower-left copperplate printer inscription `Imp. Delatre. Rue S. Jacques 171.` distinguishing states i -> ii/iii -> v is completely preserved)
  4. `plate_D` — Rembrandt van Rijn, *Clement de Jonghe* (New Hollstein no. 264; 4 states: `i–iv / x`, with State ii being an authentic NGA-documented reversed counterproof)
  5. `plate_E` — Rembrandt van Rijn, *Self-Portrait Etching at a Window* (New Hollstein no. 240; 4 states: `iii, iv, vi, viii / ix`)
  6. `plate_F` — Mary Cassatt, *Peasant Mother and Child* (Mathews & Shapiro no. 17; 6 states: `ii, v, vii, viii, ix, x / x`)
  7. `plate_G` — Mary Cassatt, *Afternoon Tea Party* (Mathews & Shapiro no. 13; 4 states: `i, ii, iv, v / v`)
  8. `plate_H` — Mary Cassatt, *The Fitting* (Mathews & Shapiro no. 9; 4 states: `i, iv, vi, vii / vii`)
- **Random-Guess Probability:** `1 / (5! × 5! × 4! × 4! × 4! × 6! × 4! × 4!) = 1 / 8.26 × 10^13` (`<< 5%`).

## Solvability Reason

All ground-truth state sequences come directly from museum-curated catalogue raisonné state records published by the National Gallery of Art (`objects_text_entries.csv` / `published_catalogs`), and every consecutive state transition within each plate is recorded directly on the shared physical copperplate via irreversible or localized plate reworkings visible in the high-resolution `<= 1024 px` impressions. Specifically, a solver can reconstruct each plate's unique chronological chain by co-registering impressions of the same plate (horizontally un-flipping counterproofs where present) and inspecting microscopic structural additions, deletions, and wear—such as progressive burin/hatching additions in Blake (`plate_B`) and Rembrandt (`plate_D`, `plate_E`), Whistler's plate-etched `Imp. Delatre. Rue S. Jacques 171.` inscription added in State ii, retained with reinforced doorway shading in State iii, and burnished out by State v (`plate_C`), and Cassatt's sequential plate geometry, aquatint grain, background wallpaper/patterning, and garment aquatint additions across monochrome and color trial proofs (`plate_A`, `plate_F`, `plate_G`, `plate_H`; for example, in `plate_G`, State v adds new aquatint tone on the hostess's collar/sleeves, a rose curtain ground, tufted sofa upholstery, and a shoulder cape band over State iv despite being pulled in paler pastel ink). Because paper tone, ink wipe heaviness, and monochrome vs. vivid vs. pastel trial-proof inking vary non-monotonically across states, global darkness, edge density, and color saturation shortcuts fail while careful physical plate-work causality uniquely determines all eight permutations.

## Classical CV Anti-Shortcut Baselines (`authoring/cv_baselines.py` & `authoring/cv_sweep.py`)

| Baseline Heuristic | Exact Plates | Reward |
| --- | :---: | :---: |
| `darkness_asc` (mean inverse grayscale intensity) | `1 / 8` | `0` |
| `canny_edge_asc` (Canny edge pixel density) | `0 / 8` | `0` |
| `laplacian_var_asc` (Laplacian sharpness variance) | `0 / 8` | `0` |
| `saturation_asc` (mean HSV saturation) | `2 / 8` | `0` |
| **Wide-parameter sweep (`cv_sweep.py`, 32 configs)** | **`0 / 32` pass (best `2 / 8`)** | **`0`** |

Full 32-config sweep logs (intensity mean/p10/p25/ink-fraction, 3-threshold Canny, 3-kernel Laplacian, HSV saturation mean/p90, Lab chroma, grayscale std, SIFT/ORB keypoint counts in both ascending and descending directions) are recorded in `authoring/cv_sweep_results.json`. Per-plate catalogue raisonné physical causality proofs (including `plate_G` `G_01` vs `G_02`) are documented in `authoring/evidence.md`.

## Frontier Model Airgapped Self-Evaluation (`authoring/blind_eval/`)

- **Archived Outputs:** `authoring/blind_eval/answer.json` and `authoring/blind_eval/report.json`.

- **Model / Protocol:** Gemini (Antigravity agentic subagent, fresh isolated `/tmp/vle_blind_eval_task3_v2/` workspace, strictly airgapped, `web_search = 0`, using local Python ECC image alignment + 3x/4x magnified diff crops across all 8 plates / 36 impressions).
- **Outcome:** **`reward = 0`** (`exact_plates = 7 / 8`, `continuous_score = 0.875`, `mean_kendall_tau = 0.9583`).
- **Failure Analysis:** After ~22 minutes of systematic multi-crop ECC inspection, the model solved `plate_A`, `plate_B`, `plate_C`, `plate_D`, `plate_E`, `plate_F`, and `plate_H`, but failed `plate_G` by swapping `G_01` (State `iv/v`, vivid blue/gold-painted trial proof) and `G_02` (State `v/v`, pale pastel-inked final state). Misled by the high color saturation of `G_01`, it inverted the causal plate-work direction and missed the newly added State `v/v` copperplate aquatint passages in `G_02` (the hostess's toned collar and sleeves, rose curtain ground, left sofa tufting, and background wallpaper aquatint). This demonstrates a genuine, fair micro-perception bottleneck (`reward = 0`) even for a frontier multimodal agent writing custom alignment code.
