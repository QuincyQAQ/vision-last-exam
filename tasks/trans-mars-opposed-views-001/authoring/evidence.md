# Solvability & Anti-Shortcut Evidence — `trans-mars-opposed-views-001`

## 1. Physical Geometry & 180°-Opposed Overlap Proof

Every pair `(front_XX, rear_YY)` comes from consecutive Mars 2020 Perseverance waypoints (`M20_waypoints.json`, geographically separated by `>= 25 m` across sols `52–1913`) where the rover drove forward `3.08–13.99 m` (`fwd >= 0.72 * dist`, `|ΔYaw| <= 33.1°`). Because `FRONT_HAZCAM_LEFT_A` looks forward before the drive and `REAR_HAZCAM_LEFT` looks 180° backward right after the drive, both views capture the exact same traversed Martian terrain patch under left↔right reversal and near↔far depth inversion—zero uncalibrated monocular scale/slope ambiguity is required to uniquely match the 12 sites.

| Pair (`front` ↔ `rear`) | Sols (`Dist / Fwd / ΔYaw`) | Visually Verifiable 180°-Opposed Shared Ground Landmarks |
| :--- | :---: | :--- |
| `front_01` ↔ `rear_07` | `1910→1913` (`5.60m / 5.59m / +18.7°`) | Transverse horizontal wheel-track band running across foreground of `front_01` reappears in upper-center background of `rear_07` with rover's fresh tracks exiting it; identical angular pebble scatter. |
| `front_02` ↔ `rear_08` | `1101→1102` (`13.66m / 10.14m / +2.6°`) | Sculpted wind-blown sand dunes with curving transverse tracks and embedded dark angular rocks visible from opposite dune-crest faces. |
| `front_03` ↔ `rear_11` | `91→99` (`7.42m / 5.62m / -19.5°`) | Distinctive curving ridge of dark/pale slab boulders flanking a sandy trough in `front_03` reappears on the opposite side of the curving rover tracks in `rear_11`. |
| `front_04` ↔ `rear_12` | `999→1000` (`13.99m / 13.95m / +2.7°`) | Dense field of rounded pale/grey cobbles & faceted boulders across a gentle dusty slope; identical cobble size distribution & bright rounded boulder cluster seen from 180° behind. |
| `front_05` ↔ `rear_01` | `72→73` (`9.83m / 8.26m / -33.1°`) | Coarse scattered angular dark rocks on bright compacted regolith right-of-center in `front_05` mirror onto the left flank of the departing tracks in `rear_01`. |
| `front_06` ↔ `rear_05` | `52→65` (`7.02m / 5.49m / -2.3°`) | Prominent cluster of large pale fractured boulders in center-foreground of `front_06` reappears along the upper-left side of the departing tracks in `rear_05` under opposite shadow angle. |
| `front_07` ↔ `rear_02` | `1156→1157` (`13.53m / 10.07m / -3.4°`) | Large rounded pale boulder & rippled sandy slope in `front_07` reappear immediately adjacent to the rover's fresh uphill wheel track on the left of `rear_02`. |
| `front_08` ↔ `rear_03` | `1790→1792` (`3.08m / 2.87m / +6.3°`) | Short `3.08 m` drive: bright mottled regolith patch, fine dark gravel scatter, and nearby blocky grey outcrop share near-complete foreground overlap in `front_08` and `rear_03`. |
| `front_09` ↔ `rear_04` | `1668→1669` (`4.78m / 4.32m / -18.0°`) | Distinct patchy pale bedrock mottling in foreground + smooth sand flank with curving track imprints directly shared across `4.78 m` in `front_09` and `rear_04`. |
| `front_10` ↔ `rear_09` | `694→695` (`9.98m / 9.94m / +0.3°`) | Smooth pale sandy uphill ridge crest with a long straight wheel track running up the right side of `front_10` reappearing straight down the left side of `rear_09`. |
| `front_11` ↔ `rear_06` | `285→286` (`7.77m / 7.44m / +1.3°`) | Pronounced diagonal sand ripples on the left + fine angular gravel field on the right of `front_11` mirror cleanly to diagonal ripples on the right + gravel on the left of `rear_06`. |
| `front_12` ↔ `rear_10` | `123→124` (`8.19m / 8.14m / +1.2°`) | Signature isolated angular boulder (dark shadowed face on upper-right of `front_12`) reappears as the sunlit bright back face on the upper-left right outside the wheel track in `rear_10`. |

## 2. Wide-Parameter Classical CV Anti-Shortcut Sweep (`authoring/cv_sweep.py`)

Across **36 classical CV configurations** with Hungarian 1-to-1 assignment (`authoring/cv_sweep_results.json`):
- **RGB / HSV / Lab color histograms** (`full`, `center_ground`, `mid_ground` × cosine / chi-squared; 18 configs): best **`3 / 12`** (`reward = 0`).
- **SIFT & ORB keypoint matching** (`direct`, `hflip`, `rot180` × Lowe ratio `0.75 / 0.85`; 12 configs): best **`3 / 12`** (`reward = 0`).
- **Normalized cross-correlation** (`direct`, `hflip`, `rot180` × grayscale / Sobel gradient; 6 configs): best **`2 / 12`** (`reward = 0`).
- **Summary:** **`0 / 36` classical CV configurations pass** (`best = 3 / 12`, `reward = 0`).
