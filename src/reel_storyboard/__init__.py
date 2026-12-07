"""reel-storyboard — storyboard rules for short-form video.

Voiceover and on-screen text are two separate scripts: the voiceover
tells a story, the on-screen text is 1-4 words per cut. This package
builds storyboards from an idea and checks them against those rules —
the voiceover is never the caption (overlap < 0.60), pauses are real
silences, on-screen text stays short. Pure Python, no dependencies,
no network, no API keys.
"""

from .storyboard import (
    EXAMPLE_KAL_SE,
    EXAMPLE_YEAR_END,
    MAX_ON_SCREEN_WORDS,
    MAX_OVERLAP,
    MIN_PAUSES,
    MIN_PAUSE_SECONDS,
    RULES,
    build,
    check_storyboard,
    load_json,
    on_screen_words,
    overlap_ratio,
    pause_map,
    total_pause_seconds,
    voiceover_text,
    voiceover_words,
)

__all__ = [
    "EXAMPLE_KAL_SE",
    "EXAMPLE_YEAR_END",
    "MAX_ON_SCREEN_WORDS",
    "MAX_OVERLAP",
    "MIN_PAUSES",
    "MIN_PAUSE_SECONDS",
    "RULES",
    "build",
    "check_storyboard",
    "load_json",
    "on_screen_words",
    "overlap_ratio",
    "pause_map",
    "total_pause_seconds",
    "voiceover_text",
    "voiceover_words",
]

__version__ = "0.1.0"
