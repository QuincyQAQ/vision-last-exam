#!/usr/bin/env python3
"""Offline deterministic binary {0, 1} verifier for art-etching-state-order-001."""
import argparse
import json
import stat
from pathlib import Path

EXPECTED = {
    "plate_A": {f"A_{i:02d}" for i in range(1, 6)},
    "plate_B": {f"B_{i:02d}" for i in range(1, 6)},
    "plate_C": {f"C_{i:02d}" for i in range(1, 5)},
    "plate_D": {f"D_{i:02d}" for i in range(1, 5)},
    "plate_E": {f"E_{i:02d}" for i in range(1, 5)},
    "plate_F": {f"F_{i:02d}" for i in range(1, 7)},
    "plate_G": {f"G_{i:02d}" for i in range(1, 5)},
    "plate_H": {f"H_{i:02d}" for i in range(1, 5)},
}


def _reject_constant(token: str):
    raise ValueError(f"Non-standard JSON constant not allowed: {token}")


def _strict_object_pairs_hook(pairs):
    data = {}
    stripped_seen = set()
    for key, value in pairs:
        if not isinstance(key, str):
            raise ValueError("JSON object key must be a string")
        if key in data:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        stripped = key.strip()
        if stripped in stripped_seen:
            raise ValueError(f"Whitespace-colliding JSON key: {key!r}")
        stripped_seen.add(stripped)
        data[key] = value
    return data


def validate_payload(data):
    if not isinstance(data, dict) or set(data.keys()) != {"orders"}:
        raise ValueError("Top-level object must contain only the 'orders' key")
    orders = data["orders"]
    if not isinstance(orders, dict) or set(orders.keys()) != set(EXPECTED.keys()):
        raise ValueError("Keys of 'orders' must be exactly plate_A through plate_H")
    out = {}
    for pk, exp_set in EXPECTED.items():
        seq = orders[pk]
        if not isinstance(seq, list) or len(seq) != len(exp_set):
            raise ValueError(f"{pk} must be a list of length {len(exp_set)}")
        if any(type(v) is not str for v in seq) or set(seq) != exp_set:
            raise ValueError(f"{pk} must be a permutation of {sorted(exp_set)}")
        out[pk] = seq
    return out


def kendall_tau(truth_seq, pred_seq):
    pos = {v: i for i, v in enumerate(truth_seq)}
    ranks = [pos[v] for v in pred_seq]
    n = len(ranks)
    conc = sum(1 for i in range(n) for j in range(i + 1, n) if ranks[i] < ranks[j])
    tot = n * (n - 1) // 2
    return (2 * conc - tot) / tot


def judge(gt_data, pred_path: Path):
    truth = validate_payload(gt_data)
    report = {
        "task": "vle/art-etching-state-order-001",
        "passed": False,
        "reward": 0,
        "valid_format": False,
        "error": None,
        "exact_plates": 0,
        "total_plates": len(EXPECTED),
        "per_plate_exact": {},
        "mean_kendall_tau": 0.0,
        "continuous_score": 0.0,
    }
    try:
        info = pred_path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_size == 0 or info.st_size > 65536:
            raise ValueError("Expected a non-empty regular file up to 64 KiB")
        raw = pred_path.read_text(encoding="utf-8")
        submitted = json.loads(
            raw,
            object_pairs_hook=_strict_object_pairs_hook,
            parse_constant=_reject_constant,
        )
        pred = validate_payload(submitted)
    except (OSError, UnicodeDecodeError, ValueError, TypeError, RecursionError, OverflowError) as exc:
        report["error"] = str(exc)[:240]
        return report

    per_plate = {}
    taus = []
    for pk in sorted(EXPECTED.keys()):
        per_plate[pk] = pred[pk] == truth[pk]
        taus.append(kendall_tau(truth[pk], pred[pk]))
    exact_cnt = sum(per_plate.values())
    passed = exact_cnt == len(EXPECTED)
    report.update(
        passed=passed,
        reward=int(passed),
        valid_format=True,
        exact_plates=exact_cnt,
        per_plate_exact=per_plate,
        mean_kendall_tau=round(sum(taus) / len(taus), 4),
        continuous_score=exact_cnt / len(EXPECTED),
    )
    return report


def main():
    parser = argparse.ArgumentParser()
    for arg in ("gt", "pred", "reward", "report"):
        parser.add_argument(f"--{arg}", type=Path, required=True)
    args = parser.parse_args()
    gt_data = json.loads(
        args.gt.read_text(encoding="utf-8"),
        object_pairs_hook=_strict_object_pairs_hook,
        parse_constant=_reject_constant,
    )
    report = judge(gt_data, args.pred)
    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
