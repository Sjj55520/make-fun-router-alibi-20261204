import pathlib
from os import getenv

ALIBI = "I didn't drop your call; I briefly retired to a farm where no one asks me to reboot during a wedding."


def state() -> str:
    wording = " ".join(ALIBI.strip().split())
    output = pathlib.Path(getenv("MAKEFUN_OUTPUT_DIR", "output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(wording + "\n", encoding="utf-8")
    return wording


if __name__ == "__main__":
    print(state())
