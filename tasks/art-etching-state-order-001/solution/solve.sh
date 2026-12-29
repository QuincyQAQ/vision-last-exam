#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{
  "orders": {
    "plate_A": [
      "A_01",
      "A_05",
      "A_04",
      "A_03",
      "A_02"
    ],
    "plate_B": [
      "B_05",
      "B_02",
      "B_01",
      "B_03",
      "B_04"
    ],
    "plate_C": [
      "C_01",
      "C_03",
      "C_02",
      "C_04"
    ],
    "plate_D": [
      "D_02",
      "D_01",
      "D_03",
      "D_04"
    ],
    "plate_E": [
      "E_03",
      "E_02",
      "E_01",
      "E_04"
    ],
    "plate_F": [
      "F_05",
      "F_03",
      "F_04",
      "F_02",
      "F_01",
      "F_06"
    ],
    "plate_G": [
      "G_04",
      "G_03",
      "G_01",
      "G_02"
    ],
    "plate_H": [
      "H_02",
      "H_03",
      "H_01",
      "H_04"
    ]
  }
}
EOF
