"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""
import os

LINE = "I fake my death nightly at 11:47. Eight seconds of darkness is my only vacation from your 47 tabs."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
