"""Main orchestrator for weedit - minimal CLI stub."""
import argparse
from dataclasses import dataclass


@dataclass
class FakeCfg:
    target_width: int = 1280
    target_height: int = 720
    fps: int = 30
    vintage_fx = type("V", (), {"scratch_color": "0x00FF00", "scratch_similarity": 0.15, "scratch_blend": 0})()
    video_codec: str = "libx264"
    preset: str = "fast"
    crf: int = 23


def main():
    parser = argparse.ArgumentParser(description="WE.ED.IT - KI-gestützter Video-Editor (stub)")
    parser.add_argument("--mp3", help="Path to input audio file")
    parser.add_argument("--clips", help="Path to clips folder")
    parser.add_argument("--output", help="Output video path")
    parser.add_argument("--vintage", action="store_true", help="Enable vintage effects (stub)")
    args = parser.parse_args()

    cfg = FakeCfg()

    print("WE.ED.IT stub running")
    print(f"audio: {args.mp3}, clips: {args.clips}, output: {args.output}, vintage={args.vintage}")


if __name__ == "__main__":
    main()
