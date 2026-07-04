from typing import Dict, Callable


class VintageFXConfig:
    """Simple holder for vintage FX configuration values."""

    def __init__(self):
        self.color_shift_red = -6
        self.color_shift_green = 6
        self.color_shift_blue = 0
        self.gate_weave_intensity = 0.5


class VSFX:
    _vintage_config = VintageFXConfig()

    @classmethod
    def _presets(cls) -> Dict[str, Callable[[float], str]]:
        """Alle VSFX-Presets als FFmpeg-Filter."""
        presets = {}

        # Vintage-Effekte
        presets.update({
            # Scratch-Overlay (erfordert externen Clip)
            "scratch_overlay": lambda d: "__SCRATCH_OVERLAY__",

            # Chromatische Aberration (Farbversatz)
            "chromatic_aberration": lambda d: (
                f"rgbashift=rh={cls._vintage_config.color_shift_red}:"
                f"gh={cls._vintage_config.color_shift_green}:"
                f"bh={cls._vintage_config.color_shift_blue}"
            ),

            # Gate Weave (zufällig)
            "gate_weave": lambda d: (
                f"crop=in_w-{int(30*cls._vintage_config.gate_weave_intensity)}:"
                f"in_h-{int(30*cls._vintage_config.gate_weave_intensity)}:"
                f"(in_w-out_w)/2+{int(6*cls._vintage_config.gate_weave_intensity)}*(rand(0)-0.5):"
                f"(in_h-out_h)/2+{int(4*cls._vintage_config.gate_weave_intensity)}*(rand(0)-0.5)"
            ),

            # Gate Weave (sinusförmig)
            "gate_weave_sine": lambda d: (
                f"crop=in_w-{int(30*cls._vintage_config.gate_weave_intensity)}:"
                f"in_h-{int(30*cls._vintage_config.gate_weave_intensity)}:"
                f"(in_w-out_w)/2+{int(6*cls._vintage_config.gate_weave_intensity)}*sin(t*1.25):"
                f"(in_h-out_h)/2+{int(4*cls._vintage_config.gate_weave_intensity)}*sin(t*1.6)"
            ),
        })
        return presets

    PRESET_NAMES = [
        "scratch_overlay",
        "chromatic_aberration",
        "gate_weave",
        "gate_weave_sine",
    ]

    SECTION_MAP = {
        "scratch": ["glitch_rgb", "vinyl_scratch", "stutter", "gate_weave", "chromatic_aberration", "scratch_overlay"],
        "drop": ["flash_white", "stutter_strong", "gate_weave", "chromatic_aberration", "scratch_overlay"],
    }

    @classmethod
    def build_filter_chain(cls, preset: str, duration: float, w: int, h: int, fps: int, effect_intensity: float = 1.0) -> str:
        """Builds an FFmpeg filter chain string for a named preset.

        This is a lightweight helper that returns a filter string or raises KeyError.
        """
        presets = cls._presets()
        if preset not in presets:
            raise KeyError(f"Unknown VSFX preset: {preset}")
        return presets[preset](duration)


# Small convenience: list available presets
def list_presets() -> Dict[str, str]:
    return {name: VSFX._presets().get(name, lambda d: "")(0) for name in VSFX.PRESET_NAMES}
