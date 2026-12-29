#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{
  "matches": {
    "front_01": "rear_07",
    "front_02": "rear_08",
    "front_03": "rear_11",
    "front_04": "rear_12",
    "front_05": "rear_01",
    "front_06": "rear_05",
    "front_07": "rear_02",
    "front_08": "rear_03",
    "front_09": "rear_04",
    "front_10": "rear_09",
    "front_11": "rear_06",
    "front_12": "rear_10"
  }
}
EOF
