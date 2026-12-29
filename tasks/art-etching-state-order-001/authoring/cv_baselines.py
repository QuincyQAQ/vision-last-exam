#!/usr/bin/env python3
"""Classical CV anti-shortcut baselines for art-etching-state-order-001 (8-plate suite)."""
import json
from pathlib import Path
import cv2, numpy as np

TASK = Path(__file__).resolve().parent.parent
gt = json.loads((TASK / "tests/gt.json").read_text())["orders"]

for mode in ["darkness_asc", "canny_edge_asc", "laplacian_var_asc", "saturation_asc"]:
    hits = 0
    for pk, truth in sorted(gt.items()):
        scores = []
        for imp in truth:
            im = cv2.imread(str(TASK / f"environment/assets/{pk}/{imp}.jpg"))
            g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
            if mode == "darkness_asc":
                sc = -float(g.mean())
            elif mode == "canny_edge_asc":
                sc = float(np.mean(cv2.Canny(g, 80, 180) > 0))
            elif mode == "laplacian_var_asc":
                sc = float(cv2.Laplacian(g, cv2.CV_64F).var())
            else:
                hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
                sc = float(hsv[:, :, 1].mean())
            scores.append((sc, imp))
        pred = [imp for _, imp in sorted(scores)]
        if pred == truth:
            hits += 1
    print(f"[{mode:20s}] exact_plates={hits}/8 reward={int(hits==8)}")
