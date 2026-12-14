import os

TEXT = """LOCK IT — Pip, 9: round face, copper bob, freckles, teal dungarees, red scarf, 3-heads tall, clay-render.
1 SHEET: front/side/back + 6 expressions + palette (#0E7C86/#C0392B/#F2C894); save 3 hero refs; anchors pasted verbatim, never redesigned.
2 SHOT: "[anchors] + [action/place], [wide/mid/close], 35mm, soft window light, clean silhouette; NEG: extra fingers, new outfit, text, morphing."
3 CONTINUITY: same seed + refs/LoRA (0.8) every shot; fixed wardrobe/props/background list; last frame = next first frame; cut on movement.
4 SOUND: one voice profile (bright, slight lisp); guide track first, 0.3s pauses, lip-sync to phonemes; room tone −30dB, music ducked −12dB under lines, SFX only on contact.
5 QC/EXPORT: check face/hair/scarf per shot; inpaint hands, deflicker, upscale 2×, interpolate 24fps; export 1080p H.264, −14 LUFS.
FIX: drift→raise ref weight, lower motion; flicker→reseed+deflicker; bad lips→shorten line, re-sync."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
