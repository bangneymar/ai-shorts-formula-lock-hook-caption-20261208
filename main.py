"""Best AI Shorts Formula entry program.

Writes the winning formula (274 chars) to /output/entry.txt.
Deterministic, no network, no input.
"""

from pathlib import Path

HOOK = "Did my AI make money while I slept? 06:00 alarm, wallet +$12."
CAPTIONS = "WW captions, yellow money words, white rest, lower third."
BEATS = (
    "0-2 Q, 3-8 02:00 claim, 9-14 03:30 swap, 15-20 05:00 stake, "
    "21-25 failure, 26-30 balance+'Tomorrow?'"
)
TOOLS = "CapCut+ElevenLabs, 9:16."
SERIES = "Daily: same Q, yellow, loop."

ENTRY = " ".join([HOOK, CAPTIONS, BEATS, TOOLS, SERIES])


def build_entry() -> str:
    return ENTRY


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_entry(), encoding="utf-8")


def main() -> None:
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
