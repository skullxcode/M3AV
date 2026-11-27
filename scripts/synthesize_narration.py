"""Batch-synthesize all narration cues via local F5-TTS using the user's voice reference.

Outputs WAV clips under assets/audio/cues/<CUE_ID>.wav and writes
assets/audio/cues_manifest.json with exact measured durations.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import time
from pathlib import Path

from f5_tts.api import F5TTS
import soundfile as sf

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NARRATION_MD = PROJECT_ROOT / "docs" / "NARRATION.md"
CUES_DIR = PROJECT_ROOT / "assets" / "audio" / "cues"
MANIFEST_PATH = PROJECT_ROOT / "assets" / "audio" / "cues_manifest.json"

DEFAULT_REF_AUDIO = PROJECT_ROOT / "assets" / "audio" / "ref_8s.wav"
DEFAULT_REF_TEXT_FILE = PROJECT_ROOT / "assets" / "audio" / "ref_8s.txt"


def parse_cues_from_narration(md_path: Path) -> list[dict[str, str]]:
    """Extract ordered (cue_id, scene, text) tuples from docs/NARRATION.md."""
    text = md_path.read_text(encoding="utf-8")
    current_scene = ""
    cues: list[dict[str, str]] = []
    cue_pattern = re.compile(r'^\-\s+\*\*(S\d+_\d+)\*\*\s+\([^)]*\):\s+"(.+)"\s*$')
    scene_pattern = re.compile(r"^###\s+(Scene\s+\d+.*)$")

    for line in text.splitlines():
        s_match = scene_pattern.match(line.strip())
        if s_match:
            current_scene = s_match.group(1)
            continue
        c_match = cue_pattern.match(line.strip())
        if c_match:
            cues.append(
                {
                    "id": c_match.group(1),
                    "scene": current_scene,
                    "text": c_match.group(2),
                }
            )
    return cues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref-audio", type=Path, default=DEFAULT_REF_AUDIO)
    parser.add_argument("--ref-text-file", type=Path, default=DEFAULT_REF_TEXT_FILE)
    parser.add_argument("--speed", type=float, default=1.00)
    parser.add_argument("--nfe-step", type=int, default=28)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--only", nargs="*", help="Optional list of cue IDs to synthesize")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    CUES_DIR.mkdir(parents=True, exist_ok=True)
    ref_text = " ".join(args.ref_text_file.read_text(encoding="utf-8").split())
    cues = parse_cues_from_narration(NARRATION_MD)
    if args.only:
        only_set = set(args.only)
        cues = [c for c in cues if c["id"] in only_set]

    print(f"Loaded {len(cues)} cues. Initializing F5TTS model...")
    t0 = time.time()
    tts = F5TTS(model="F5TTS_v1_Base")
    print(f"F5TTS initialized in {time.time() - t0:.2f}s")

    manifest_cues: dict[str, dict] = {}
    if MANIFEST_PATH.exists():
        existing = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        manifest_cues = existing.get("cues", {})

    for idx, cue in enumerate(cues, start=1):
        cue_id = cue["id"]
        out_wav = CUES_DIR / f"{cue_id}.wav"
        if out_wav.exists() and not args.overwrite:
            info = sf.info(str(out_wav))
            dur = float(info.duration)
            print(f"[{idx}/{len(cues)}] {cue_id}: cached ({dur:.2f}s)")
        else:
            t_start = time.time()
            # Pad end with trailing pause ellipsis so F5-TTS never truncates the final syllable,
            # then trim silent tail cleanly while keeping a natural 120ms breath.
            tts_text = cue["text"].rstrip()
            if not tts_text.endswith("..."):
                tts_text = f"{tts_text} ..."
            wav, sr, _ = tts.infer(
                ref_file=str(args.ref_audio),
                ref_text=ref_text,
                gen_text=tts_text,
                speed=args.speed,
                nfe_step=args.nfe_step,
                seed=args.seed,
                remove_silence=False,
                file_wave=str(out_wav),
            )
            import numpy as np
            mag = np.abs(wav)
            thresh = 0.008
            non_silent = np.where(mag > thresh)[0]
            if len(non_silent) > 0:
                end_idx = min(len(wav), int(non_silent[-1] + 0.14 * sr))
                wav = wav[:end_idx]
                fade_len = min(int(0.03 * sr), len(wav))
                wav[-fade_len:] *= np.linspace(1.0, 0.0, fade_len, dtype=wav.dtype)
                sf.write(str(out_wav), wav, sr)
            dur = float(len(wav) / sr)
            print(
                f"[{idx}/{len(cues)}] {cue_id}: synthesized {dur:.2f}s audio in {time.time() - t_start:.2f}s"
            )
        manifest_cues[cue_id] = {
            "id": cue_id,
            "scene": cue["scene"],
            "text": cue["text"],
            "file": str(out_wav.relative_to(PROJECT_ROOT)),
            "duration": round(dur, 4),
        }

    total_speech = sum(item["duration"] for item in manifest_cues.values())
    manifest = {
        "model": "F5TTS_v1_Base",
        "ref_audio": str(args.ref_audio),
        "speed": args.speed,
        "total_speech_duration": round(total_speech, 3),
        "cues": manifest_cues,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {MANIFEST_PATH} (total speech duration: {total_speech:.2f}s)")


if __name__ == "__main__":
    main()
