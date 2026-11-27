"""Shared timing and narration cue loader so animation beats sync to real speech."""

from __future__ import annotations

import json
from typing import Callable, Dict

from manim import Scene

from config import AUDIO_DIR, CUES_MANIFEST_PATH


def load_cue_durations() -> Dict[str, float]:
    """Load measured audio durations (seconds) per cue ID if synthesized; otherwise return defaults."""
    defaults = {
        "S1_01": 6.5, "S1_02": 6.5, "S1_03": 8.0, "S1_04": 8.0,
        "S2_01": 6.5, "S2_02": 8.0, "S2_03": 7.5, "S2_04": 9.5, "S2_05": 8.5, "S2_06": 9.5,
        "S3_01": 7.5, "S3_02": 10.5, "S3_03": 12.0, "S3_04": 12.0, "S3_05": 7.5, "S3_06": 9.0, "S3_07": 13.0,
        "S4_01": 8.0, "S4_02": 9.0, "S4_03": 8.5, "S4_04": 6.5, "S4_05": 9.5, "S4_06": 7.5,
        "S4_07": 8.5, "S4_08": 8.5, "S4_09": 7.0, "S4_10": 8.5, "S4_11": 8.5, "S4_12": 8.5,
        "S5_01": 10.0, "S5_02": 9.0, "S5_03": 10.5, "S5_04": 11.5, "S5_05": 7.5, "S5_06": 10.5, "S5_07": 12.0,
        "S6_01": 7.0, "S6_02": 13.0, "S6_03": 5.5,
    }
    if CUES_MANIFEST_PATH.exists():
        data = json.loads(CUES_MANIFEST_PATH.read_text(encoding="utf-8"))
        for cue_id, info in data.get("cues", {}).items():
            if "duration" in info:
                defaults[cue_id] = float(info["duration"])
    return defaults


class CueTimeline:
    """Locks Manim animation beats to exact spoken cue durations and records timestamps."""

    def __init__(self, scene: Scene, scene_key: str) -> None:
        self.scene = scene
        self.scene_key = scene_key
        self.durations = load_cue_durations()
        self.records: list[dict] = []

    def run_cue(
        self,
        cue_id: str,
        anim_fn: Callable[[float], None],
        pre_wait: float = 0.0,
        post_pause: float = 0.65,
    ) -> None:
        if pre_wait > 0.0:
            self.scene.wait(pre_wait)
        cue_start = float(self.scene.time)
        cue_dur = float(self.durations[cue_id])
        anim_fn(cue_dur)
        elapsed = float(self.scene.time) - cue_start
        if elapsed < cue_dur:
            self.scene.wait(cue_dur - elapsed)
        self.records.append(
            {
                "cue_id": cue_id,
                "start": round(cue_start, 4),
                "duration": round(cue_dur, 4),
                "end": round(cue_start + cue_dur, 4),
            }
        )
        if post_pause > 0.0:
            self.scene.wait(post_pause)

    def save(self) -> None:
        AUDIO_DIR.mkdir(parents=True, exist_ok=True)
        out_path = AUDIO_DIR / f"{self.scene_key}_timeline.json"
        payload = {
            "scene_key": self.scene_key,
            "total_duration": round(float(self.scene.time), 4),
            "cues": self.records,
        }
        out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
