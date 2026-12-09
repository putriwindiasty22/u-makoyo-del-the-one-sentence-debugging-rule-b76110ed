ENTRY = "When a bug reproduces on one machine only, stop reading code and diff the environments \u2014 runtime version, env vars, config, and seed data \u2014 because the bug is in the drift, not the logic."

assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
