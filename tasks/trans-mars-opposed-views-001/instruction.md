You are given 24 real wide-angle hazard-avoidance camera images collected by the NASA Mars 2020 Perseverance rover across **12 geographically disjoint** forward driving segments in Jezero Crater:

- `/workspace/front/front_01.jpg` through `/workspace/front/front_12.jpg`: 12 **pre-drive Front Left Hazcam** views captured looking **forward** over the upcoming Martian terrain right before each drive.
- `/workspace/rear/rear_01.jpg` through `/workspace/rear/rear_12.jpg`: 12 **post-drive Rear Left Hazcam** views captured looking **backward** (approximately 180° opposite) over the **exact same Martian terrain patch** right after Perseverance drove ~3–14 m forward across it.

Both directories have been independently and randomly shuffled, so `front_01.jpg` does **not** correspond to `rear_01.jpg`.

Physical geometry note:
- Because the rover drove forward across the patch and then photographed it looking backward from the opposite end, each true `(front_XX, rear_YY)` pair views the same ground terrain under an approximate **180° viewpoint reversal**: left and right are mirrored, near and far ground distances are depth-inverted, 3D boulders and outcrops expose their opposite faces under potentially different solar illumination angles, and fresh rover wheel tracks plus the rover's shadow appear across the traversed patch in the `rear` view.

Your task is to recover the exact **1-to-1 bijection** pairing every `front_XX` image with its true post-drive `rear_YY` counterpart from the same drive segment.

Write your final answer to `/workspace/answer.json` using the exact JSON schema below (placeholder IDs shown):

```json
{
  "matches": {
    "front_01": "<rear_ID>",
    "front_02": "<rear_ID>",
    "front_03": "<rear_ID>",
    "front_04": "<rear_ID>",
    "front_05": "<rear_ID>",
    "front_06": "<rear_ID>",
    "front_07": "<rear_ID>",
    "front_08": "<rear_ID>",
    "front_09": "<rear_ID>",
    "front_10": "<rear_ID>",
    "front_11": "<rear_ID>",
    "front_12": "<rear_ID>"
  }
}
```

Requirements and grading rules:

- The top-level JSON object must contain only the `"matches"` key.
- `"matches"` must map every key `"front_01"` through `"front_12"` to a unique value from `"rear_01"` through `"rear_12"` (a valid 1-to-1 bijection).
- Strict binary pass/fail (`{0, 1}`): reward is `1` if and only if **all 12 out of 12** pairs exactly match the ground-truth drive segments; otherwise reward is `0`.
- Partial match count (`matched / 12`) is logged in `/logs/verifier/report.json`.
