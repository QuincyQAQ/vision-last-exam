#!/usr/bin/env python3
"""Wide-parameter classical CV anti-shortcut sweep & plate evidence check for Task 3 (art-etching-state-order-001)."""
import json
from pathlib import Path
import cv2, numpy as np

TASK = Path("/home/quincylee/code/Robotics/Antigravity/vision-last-exam/tasks/art-etching-state-order-001")
gt = json.loads((TASK / "tests/gt.json").read_text())["orders"]

imgs = {}
for pk, seq in gt.items():
    imgs[pk] = {}
    for imp in seq:
        im = cv2.imread(str(TASK / f"environment/assets/{pk}/{imp}.jpg"))
        imgs[pk][imp] = im

results = []

def eval_score_fn(family, cfg, fn):
    hits = 0
    taus = []
    for pk, truth in sorted(gt.items()):
        scored = [(fn(imgs[pk][imp]), imp) for imp in truth]
        for rev, sfx in [(False, "asc"), (True, "desc")]:
            pred = [imp for _, imp in sorted(scored, reverse=rev)]
            if not rev:
                pass
        pred_asc = [imp for _, imp in sorted(scored)]
        pred_desc = [imp for _, imp in sorted(scored, reverse=True)]
        # Record both directions separately below
    return

for rev, direction in [(False, "asc"), (True, "desc")]:
    # 1. Grayscale intensity / percentile darkness (8 configs)
    for stat_name, fn in [
        ("mean_gray", lambda im: float(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).mean())),
        ("p10_gray", lambda im: float(np.percentile(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 10))),
        ("p25_gray", lambda im: float(np.percentile(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 25))),
        ("ink_frac_128", lambda im: float((cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) < 128).mean())),
    ]:
        hits = sum(1 for pk, tr in gt.items() if [imp for _, imp in sorted([(fn(imgs[pk][imp]), imp) for imp in tr], reverse=rev)] == tr)
        results.append({"family": "intensity", "config": f"{stat_name}_{direction}", "exact_plates": hits, "reward": int(hits == 8)})

    # 2. Canny / Sobel / Laplacian edge & sharpness sweep (12 configs)
    for lo, hi in [(50, 120), (80, 180), (120, 240)]:
        fn = lambda im, lo=lo, hi=hi: float((cv2.Canny(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), lo, hi) > 0).mean())
        hits = sum(1 for pk, tr in gt.items() if [imp for _, imp in sorted([(fn(imgs[pk][imp]), imp) for imp in tr], reverse=rev)] == tr)
        results.append({"family": "canny", "config": f"canny_{lo}_{hi}_{direction}", "exact_plates": hits, "reward": int(hits == 8)})

    for ksz in [1, 3, 5]:
        fn = lambda im, ksz=ksz: float(cv2.Laplacian(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.CV_64F, ksize=ksz).var())
        hits = sum(1 for pk, tr in gt.items() if [imp for _, imp in sorted([(fn(imgs[pk][imp]), imp) for imp in tr], reverse=rev)] == tr)
        results.append({"family": "laplacian", "config": f"lap_k{ksz}_{direction}", "exact_plates": hits, "reward": int(hits == 8)})

    # 3. Color saturation / chroma / entropy sweep (8 configs)
    for cname, fn in [
        ("hsv_sat_mean", lambda im: float(cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 1].mean())),
        ("hsv_sat_p90", lambda im: float(np.percentile(cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 1], 90))),
        ("lab_chroma", lambda im: float(np.hypot(cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 1].astype(float)-128, cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 2].astype(float)-128).mean())),
        ("gray_std", lambda im: float(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).std())),
    ]:
        hits = sum(1 for pk, tr in gt.items() if [imp for _, imp in sorted([(fn(imgs[pk][imp]), imp) for imp in tr], reverse=rev)] == tr)
        results.append({"family": "color_stats", "config": f"{cname}_{direction}", "exact_plates": hits, "reward": int(hits == 8)})

    # 4. SIFT / ORB keypoint count sweep (4 configs)
    for dname, det in [("SIFT", cv2.SIFT_create(nfeatures=2000)), ("ORB", cv2.ORB_create(nfeatures=2000))]:
        fn = lambda im, det=det: len(det.detect(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None))
        hits = sum(1 for pk, tr in gt.items() if [imp for _, imp in sorted([(fn(imgs[pk][imp]), imp) for imp in tr], reverse=rev)] == tr)
        results.append({"family": "keypoints", "config": f"{dname}_count_{direction}", "exact_plates": hits, "reward": int(hits == 8)})

best = max(results, key=lambda x: x["exact_plates"])
passed = sum(r["reward"] for r in results)
print(f"Task 3 Wide-Parameter Classical CV Sweep: {len(results)} configs tested | passed={passed}/{len(results)} | best={best['exact_plates']}/8 ({best['family']}:{best['config']})")
(TASK / "authoring/cv_sweep_results.json").write_text(json.dumps({
    "total_configs": len(results),
    "configs_passing": passed,
    "best_exact_plates": best["exact_plates"],
    "best_config": f"{best['family']}:{best['config']}",
    "results": results,
}, indent=2) + "\n")
