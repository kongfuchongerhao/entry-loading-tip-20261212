"""Write one loading-screen tip for real life to /output/entry.txt."""

import os

TIP = (
    "Tip: Date your leftovers, so future you can bin them by calendar "
    "instead of smell-based forensic investigation."
)


def main() -> None:
    # The harness reads /output/entry.txt; the env override only lets a
    # local run write somewhere writable for a quick self-check.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
