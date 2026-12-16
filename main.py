# Creative angle: courtroom defence in the printer's own voice — it
# did not malfunction at all; it faithfully obeyed a print queue that
# someone filled by hammering the Print button, so obedience is the alibi.

TEXT = "Your Honor, I didn't malfunction — I faithfully printed all 47 copies of page one that someone queued by hitting Print again and again."

assert "\n" not in TEXT
assert len(TEXT) <= 160, len(TEXT)

if __name__ == "__main__":
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
