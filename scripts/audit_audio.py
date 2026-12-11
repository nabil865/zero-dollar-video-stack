#!/usr/bin/env python3
"""Transcribe final audio and compare against expected lines.

Usage: python3 audit_audio.py <video-or-audio> [expected.txt]
Uses faster-whisper if installed (pip install faster-whisper); the base model downloads on first run if not cached. The point is
catching silent TTS drift on dates, numbers, and names before publishing:
read the transcript against your subtitles line by line.
"""
import subprocess, sys, tempfile, os

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: python3 audit_audio.py <video-or-audio> [expected.txt]")
    src = sys.argv[1]
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "audio.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src,
                        "-ar", "16000", "-ac", "1", wav], check=True)
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            sys.exit("faster-whisper not installed: pip install faster-whisper")
        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(wav)
        print("--- transcript ---")
        for s in segments:
            print(f"[{s.start:6.2f}s] {s.text.strip()}")
    if len(sys.argv) > 2:
        print("--- expected ---")
        print(open(sys.argv[2]).read())

if __name__ == "__main__":
    main()
