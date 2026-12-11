#!/bin/sh
# Two-pass loudness normalization to about -14 LUFS (short-form platforms).
# Usage: ./loudnorm.sh input.mp4 output.mp4
set -eu
if [ $# -ne 2 ]; then
  echo "usage: $0 input output" >&2
  exit 2
fi
IN="$1"; OUT="$2"
MEASURE=$(ffmpeg -i "$IN" -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1)
# Extract the measured_* fields from the JSON block ffmpeg prints.
VALS=$(printf '%s' "$MEASURE" | python3 -c '
import json, re, sys
text = sys.stdin.read()
blocks = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", text, re.S)
if not blocks:
    sys.exit("loudnorm measurement not found")
d = json.loads(blocks[-1])
print(":".join([
    "measured_I=" + d["input_i"],
    "measured_TP=" + d["input_tp"],
    "measured_LRA=" + d["input_lra"],
    "measured_thresh=" + d["input_thresh"],
    "offset=" + d["target_offset"],
]))
')
ffmpeg -y -v error -i "$IN" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11:$VALS:linear=true" -c:v copy "$OUT"
echo "wrote $OUT"
