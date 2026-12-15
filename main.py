"""Punctual departure, impossible geography: technically true."""

from pathlib import Path

APOLOGY = "Sorry I'm late:"
FACT = "I left exactly on time for a 9:00 arrival"
TWIST = "unfortunately, I live 47 minutes away."


def compose() -> str:
    return f"{APOLOGY} {FACT} — {TWIST}"


def main() -> None:
    line = compose()
    assert 1 <= len(line) + 1 <= 180
    target = Path("/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("output")
        target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
