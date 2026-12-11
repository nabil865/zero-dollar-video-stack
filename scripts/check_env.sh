#!/bin/sh
# Report the render environment before blaming a tool.
set -eu
echo "ffmpeg: $(ffmpeg -version 2>/dev/null | head -n 1 || echo missing)"
echo "node:   $(node --version 2>/dev/null || echo missing)"
echo "python: $(python3 --version 2>/dev/null || echo missing)"
echo "RAM:"; free -h 2>/dev/null | head -n 2 || true
echo "GPU:"; (nvidia-smi -L 2>/dev/null || echo "none detected (software rendering)") 
echo "disk:"; df -h . | tail -n 1
