import os

ENTRY = "I lit him forking Dad's last pork dumplings at 3 a.m., mumbling 'waste not'; at breakfast he'll blame Dad — whose label said DO NOT TOUCH."

assert "\n" not in ENTRY
assert len(ENTRY) <= 160

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
