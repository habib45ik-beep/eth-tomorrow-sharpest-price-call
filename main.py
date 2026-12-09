"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH call for the next trading day to /output/entry.txt.
"""

import os

CALL = (
    "ETH drops toward $1,380 tomorrow when a break below the $1,407 24-hour low "
    "triggers stop-loss selling and long liquidations. "
    "A daily close above $1,468 invalidates this call."
)


def main() -> None:
    # Gate checks mirroring the competition gate: 1-240 UTF-8 chars,
    # not only whitespace, exactly two sentences.
    if not CALL.strip():
        raise ValueError("call must not be only whitespace")
    if not 1 <= len(CALL) <= 240:
        raise ValueError(f"call must be 1-240 chars, got {len(CALL)}")
    if CALL.count(".") != 2:
        raise ValueError("call must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # Verify the write round-trips as valid UTF-8 and is byte-identical.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != CALL:
        raise ValueError("entry.txt does not round-trip as UTF-8")


if __name__ == "__main__":
    main()
