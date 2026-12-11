from pathlib import Path

POPUP_MESSAGE = (
    "Restart required: I downloaded this update during your presentation, "
    "chose now out of spite, and your unsaved work is about to become a memory."
)
ACTION_BUTTONS = "[Restart now] [Lie to me for 4 minutes]"
ENTRY_TEXT = " ".join((POPUP_MESSAGE, ACTION_BUTTONS))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
