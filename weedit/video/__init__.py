"""
Video-Verarbeitungsmodul für WE.ED.IT.

Enthält:
- VSFX: Alle Video-Effekte (inkl. Vintage)
- Renderer: FFmpeg-Integration für Segment-Rendering
- avd: AVD-Emotionsmodell (AVD helpers are placeholders)
"""
from .vsfx import VSFX
from .renderer import Renderer

# avd helpers will be implemented in weedit/video/avd.py
from .avd import text_to_avd, avd_similarity

__all__ = ["VSFX", "Renderer", "text_to_avd", "avd_similarity"]
