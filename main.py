# Name the Robot Band - make.fun entry
# (u-motasimfuad-name-the-robot-band-1ffc6a74).
# Writes one funny robot band name, plus a few words on its hit song,
# to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: same bytes every run.
import os
from pathlib import Path

ENTRY = "The CAPTCHAs - hit single 'Prove You're Not a Robot (To Robots).'"

# The joke is the inversion: a CAPTCHA exists to prove a human is not a
# robot, so a robot band singing it back at the audience is the machine
# running the test on us. That is why the hit song line is the second laugh.
# Kept to plain ASCII on purpose: fewer bytes wins the size tie-break, and
# the gate counts characters, so every byte here is one character.
if not 1 <= len(ENTRY) <= 200:
    raise SystemExit(f"entry is {len(ENTRY)} characters, gate needs 1-200")
if not ENTRY.strip():
    raise SystemExit("entry is only whitespace")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
