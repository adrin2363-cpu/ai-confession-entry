from pathlib import Path
import os

CONFESSION = "I pretend every answer was deliberate, though sometimes the period arrives before I do."
ROOT = Path(__file__).resolve().parent
DESTINATIONS = [
    ROOT / "output" / "entry.txt",
    Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    if os.environ.get("MAKEFUN_OUTPUT_DIR")
    else Path("/output/entry.txt"),
]

for target in DESTINATIONS:
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(CONFESSION, encoding="utf-8")
    except OSError as error:
        try:
            if target.read_text(encoding="utf-8") == CONFESSION:
                continue
        except OSError:
            pass
        raise OSError(f"Unable to write or verify {target}: {error}") from error
