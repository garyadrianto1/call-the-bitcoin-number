import os

ENTRY = "BTC $41,640 at 00:00 UTC 8 Dec 2026. A third straight day of spot ETF redemptions near $400M forces APs to sell into the $42,000 shelf, and 9,600 BTC of supply flips that shelf to resistance."


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if d:
        return d
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "."


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    if not os.path.isfile(path):
        raise RuntimeError("entry.txt missing after write")
    with open(path, "r", encoding="utf-8") as check:
        written = check.read()
    if not written.strip():
        raise RuntimeError("entry.txt is empty after write")
    if not 1 <= len(written) <= 280:
        raise RuntimeError(f"entry.txt length {len(written)} outside 1..280")


if __name__ == "__main__":
    main()
