"""Assemble exact-synced narration audio, scene videos, final 1080p MP4, and SRT captions."""

from __future__ import annotations

import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np
import srt
from datetime import timedelta

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = PROJECT_ROOT / "assets" / "audio"
CUES_MANIFEST = AUDIO_DIR / "cues_manifest.json"
SUBTITLES_OUT = PROJECT_ROOT / "subtitles" / "gradient_animation.srt"
OUTPUT_DIR = PROJECT_ROOT / "output"

SCENES = [
    ("scene_01_hook", "Scene01Hook", "scene_01"),
    ("scene_02_function_surface", "Scene02FunctionSurface", "scene_02"),
    ("scene_03_partial_derivatives_gradient", "Scene03PartialDerivativesGradient", "scene_03"),
    ("scene_04_steepest_ascent_proof", "Scene04SteepestAscentProof", "scene_04"),
    ("scene_05_interpretation_contours", "Scene05InterpretationContours", "scene_05"),
    ("scene_06_summary_credits", "Scene06SummaryCredits", "scene_06"),
]

QUALITY_DIRS = {
    "low": "480p15",
    "medium": "720p30",
    "high": "1080p30",
}

TARGET_SR = 48000


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    )
    return float(out.strip())


def read_wav_float32(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        frames = wf.readframes(wf.getnframes())
    data = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def resample_linear(samples: np.ndarray, src_sr: int, dst_sr: int) -> np.ndarray:
    if src_sr == dst_sr:
        return samples
    n_out = int(round(len(samples) * dst_sr / src_sr))
    x_old = np.linspace(0.0, 1.0, len(samples), endpoint=False)
    x_new = np.linspace(0.0, 1.0, n_out, endpoint=False)
    return np.interp(x_new, x_old, samples).astype(np.float32)


def write_stereo_wav(path: Path, mono: np.ndarray, sr: int = TARGET_SR) -> None:
    peak = float(np.max(np.abs(mono))) if len(mono) > 0 else 0.0
    if peak > 0.92:
        mono = mono * (0.89 / peak)
    pcm = np.clip(mono * 32767.0, -32768, 32767).astype(np.int16)
    stereo = np.column_stack([pcm, pcm])
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())


def wrap_subtitle_lines(text: str, max_chars: int = 44) -> str:
    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    for w in words:
        if cur and sum(len(x) for x in cur) + len(cur) + len(w) > max_chars:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))
    # Keep at most 2 readable lines per cue chunk if possible
    if len(lines) <= 2:
        return "\n".join(lines)
    mid = len(lines) // 2
    return "\n".join(lines[:mid]) + "\n" + "\n".join(lines[mid:])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="high")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    SUBTITLES_OUT.parent.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(CUES_MANIFEST.read_text(encoding="utf-8"))
    cues_meta = manifest["cues"]

    q_dir = QUALITY_DIRS[args.quality]
    muxed_clips: list[Path] = []
    srt_entries: list[srt.Subtitle] = []
    cum_offset = 0.0
    sub_idx = 1

    for module_name, cls_name, scene_key in SCENES:
        video_path = PROJECT_ROOT / "media" / "videos" / module_name / q_dir / f"{cls_name}.mp4"
        timeline_path = AUDIO_DIR / f"{scene_key}_timeline.json"
        if not video_path.exists():
            raise FileNotFoundError(f"Missing rendered scene video: {video_path}")
        if not timeline_path.exists():
            raise FileNotFoundError(f"Missing timeline file: {timeline_path}")

        vid_dur = ffprobe_duration(video_path)
        timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
        n_samples = int(round(vid_dur * TARGET_SR))
        mix = np.zeros(n_samples, dtype=np.float32)

        for cue_rec in timeline["cues"]:
            cue_id = cue_rec["cue_id"]
            start_sec = float(cue_rec["start"])
            cue_wav = PROJECT_ROOT / cues_meta[cue_id]["file"]
            samples, sr = read_wav_float32(cue_wav)
            samples = resample_linear(samples, sr, TARGET_SR)
            # Peak-normalize each cue gently to consistent level
            cue_peak = float(np.max(np.abs(samples))) if len(samples) > 0 else 0.0
            if cue_peak > 1e-4:
                samples = samples * (0.78 / cue_peak)
            idx0 = int(round(start_sec * TARGET_SR))
            idx1 = min(n_samples, idx0 + len(samples))
            if idx1 > idx0:
                mix[idx0:idx1] += samples[: idx1 - idx0]

            # Build readable SRT entries split cleanly at sentence boundaries if long
            cue_text = cues_meta[cue_id]["text"]
            cue_dur = len(samples) / TARGET_SR
            sentences = [s.strip() for s in cue_text.replace(". ", ".|").replace("? ", "?|").split("|") if s.strip()]
            total_chars = sum(len(s) for s in sentences) or 1
            local_t = start_sec
            for sent in sentences:
                frac = len(sent) / total_chars
                seg_dur = cue_dur * frac
                srt_entries.append(
                    srt.Subtitle(
                        index=sub_idx,
                        start=timedelta(seconds=cum_offset + local_t),
                        end=timedelta(seconds=cum_offset + local_t + max(seg_dur - 0.05, 0.5)),
                        content=wrap_subtitle_lines(sent, max_chars=46),
                    )
                )
                sub_idx += 1
                local_t += seg_dur

        scene_wav = AUDIO_DIR / f"{scene_key}_mix.wav"
        write_stereo_wav(scene_wav, mix, TARGET_SR)

        muxed_path = OUTPUT_DIR / f"temp_{scene_key}_{args.quality}.mp4"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(video_path),
                "-i",
                str(scene_wav),
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                str(TARGET_SR),
                "-shortest",
                str(muxed_path),
            ],
            check=True,
        )
        muxed_clips.append(muxed_path)
        cum_offset += ffprobe_duration(muxed_path)

    SUBTITLES_OUT.write_text(srt.compose(srt_entries), encoding="utf-8")

    concat_list = OUTPUT_DIR / f"temp_concat_{args.quality}.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.resolve()}'" for p in muxed_clips),
        encoding="utf-8",
    )

    out_name = "gradient_animation_final.mp4" if args.quality == "high" else f"gradient_animation_{args.quality}.mp4"
    final_mp4 = OUTPUT_DIR / out_name
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_list),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "18",
            "-preset",
            "medium",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(final_mp4),
        ],
        check=True,
    )

    final_dur = ffprobe_duration(final_mp4)
    print(f"Final video: {final_mp4} (duration={final_dur:.2f}s / {final_dur/60:.2f} min)")
    print(f"Subtitles written to: {SUBTITLES_OUT} ({len(srt_entries)} entries)")


if __name__ == "__main__":
    main()
