You are given 36 impressions from **eight** distinct historical intaglio copperplate printmaking series (`plate_A` through `plate_H`). Each series consists of multiple progressive **states** pulled from the **same physical copperplate** as the printmaker successively reworked the plate (adding etched lines, burin cross-hatching, drypoint shading, stippling, aquatint tones, background elements, or plate inscriptions, and occasionally burnishing/erasing earlier passages or re-biting worn lines, while earlier drypoint burr wore down across printings; one impression may also be a horizontally reversed counterproof):

- `/workspace/plate_A/`: 5 impressions (`A_01.jpg` through `A_05.jpg`)
- `/workspace/plate_B/`: 5 impressions (`B_01.jpg` through `B_05.jpg`)
- `/workspace/plate_C/`: 4 impressions (`C_01.jpg` through `C_04.jpg`)
- `/workspace/plate_D/`: 4 impressions (`D_01.jpg` through `D_04.jpg`)
- `/workspace/plate_E/`: 4 impressions (`E_01.jpg` through `E_04.jpg`)
- `/workspace/plate_F/`: 6 impressions (`F_01.jpg` through `F_06.jpg`)
- `/workspace/plate_G/`: 4 impressions (`G_01.jpg` through `G_04.jpg`)
- `/workspace/plate_H/`: 4 impressions (`H_01.jpg` through `H_04.jpg`)

Within each plate directory, the impressions have been randomly shuffled. Different impressions of the same plate may be printed on different paper tones, with heavier or lighter inking, or as monochrome vs. color aquatint trial proofs—so overall image darkness or color saturation alone does **not** determine chronological state order.

For each of the eight plates (`plate_A` through `plate_H`), reconstruct the exact **chronological order from earliest state to latest state**.

Write your final answer to `/workspace/answer.json` using the exact JSON schema below:

```json
{
  "orders": {
    "plate_A": ["<A_XX>", "<A_XX>", "<A_XX>", "<A_XX>", "<A_XX>"],
    "plate_B": ["<B_XX>", "<B_XX>", "<B_XX>", "<B_XX>", "<B_XX>"],
    "plate_C": ["<C_XX>", "<C_XX>", "<C_XX>", "<C_XX>"],
    "plate_D": ["<D_XX>", "<D_XX>", "<D_XX>", "<D_XX>"],
    "plate_E": ["<E_XX>", "<E_XX>", "<E_XX>", "<E_XX>"],
    "plate_F": ["<F_XX>", "<F_XX>", "<F_XX>", "<F_XX>", "<F_XX>", "<F_XX>"],
    "plate_G": ["<G_XX>", "<G_XX>", "<G_XX>", "<G_XX>"],
    "plate_H": ["<H_XX>", "<H_XX>", "<H_XX>", "<H_XX>"]
  }
}
```

Requirements and grading rules:

- The top-level JSON object must contain only the `"orders"` key, containing all 8 keys `"plate_A"` through `"plate_H"`.
- Each plate's value must be a list containing every impression ID of that plate exactly once, ordered from earliest state to latest state.
- Strict binary pass/fail (`{0, 1}`): reward is `1` if and only if **all 8 out of 8** plate sequences exactly match the catalogue raisonné chronological state order; otherwise reward is `0`.
- Per-plate exact match count (`exact_plates / 8`) and mean Kendall tau are logged in `/logs/verifier/report.json`.
