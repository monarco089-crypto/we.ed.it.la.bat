import subprocess
from typing import List


class Renderer:
    def __init__(self, cfg):
        self.cfg = cfg

    def _prores_available(self) -> bool:
        # Placeholder: detect ProRes encoder availability
        return False

    def _run(self, cmd: List[str], output_path: str, timeout: int = 600) -> bool:
        try:
            subprocess.run(cmd, check=True, capture_output=True, timeout=timeout)
            return True
        except Exception as e:
            # In real code, use structured logging
            print(f"FFmpeg failed: {e}")
            return False

    def _render_with_scratch_overlay(self, clip_path: str, start_time: float, duration: float,
                                    output_path: str, stutter: bool, stutter_reps: int,
                                    stutter_frac: float, chroma_key: bool, overlay_path: str) -> bool:
        """
        Rendert ein Segment mit Scratch-Overlay-Effekt.

        Args:
            overlay_path (str): Pfad zum Scratch-Overlay-Clip (mit Greenscreen)
            chroma_key (bool): Soll Chroma-Key angewendet werden?
        """
        w, h = self.cfg.target_width, self.cfg.target_height
        fps = self.cfg.fps

        # Basis-Filter für Hauptvideo
        base_vf = (
            f"scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,"
            f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black,fps=fps={fps}"
        )

        if stutter:
            return self._render_stutter_with_overlay(
                clip_path, start_time, duration, output_path,
                stutter_reps, stutter_frac, chroma_key, overlay_path
            )

        # FFmpeg-Filter für Overlay
        filter_complex = (
            f"[0:v]trim=start={start_time:.3f}:duration={duration:.3f},"
            f"setpts=PTS-STARTPTS,{base_vf}[base];"
            f"[1:v]colorkey={self.cfg.vintage_fx.scratch_color}:"
            f"{self.cfg.vintage_fx.scratch_similarity}:"
            f"{self.cfg.vintage_fx.scratch_blend},"
            f"scale={w}:{h},setpts=PTS-STARTPTS[over];"
            f"[base][over]overlay[out]"
        )

        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{start_time:.3f}",
            "-i", str(clip_path),
            "-stream_loop", "-1", "-i", str(overlay_path),
            "-t", f"{duration:.3f}",
            "-filter_complex", filter_complex,
            "-map", "[out]",
        ]

        # Codec-Einstellungen
        if chroma_key and self._prores_available():
            cmd += ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le"]
        else:
            cmd += [
                "-c:v", self.cfg.video_codec,
                "-preset", self.cfg.preset,
                "-crf", str(self.cfg.crf),
                "-pix_fmt", "yuv420p",
                "-an"
            ]
        cmd.append(str(output_path))

        return self._run(cmd, output_path, timeout=600)
