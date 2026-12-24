#!/bin/bash
# Installs the free narrator voice and drawing tools.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi opencv-python-headless scipy pillow 2>/dev/null
mkdir -p ~/voice; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s ~/voice/voices.bin ] || curl -fsSL -o ~/voice/voices.bin $B/voices-v1.0.bin
[ -s ~/voice/model.onnx ] || curl -fsSL -o ~/voice/model.onnx $B/kokoro-v1.0.onnx
fc-list : family | grep -qx Anton || echo "WARNING: Anton font missing, captions will use a fallback"
