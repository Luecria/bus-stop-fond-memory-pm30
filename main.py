"""Write and print the bus excuse entry."""

import os

ENTRY = "Forgive me—I was busy deciding whether the passenger's iced coffee counted as a carry-on, and by the time my doors beeped shut, your stop was already sliding behind me while you stood there clutching your transfer."

assert len(ENTRY) <= 280


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
