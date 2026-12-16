# Creative angle: the printer as a defendant in court. It did not jam
# out of spite -- its owner fed the same crumpled sheet back in again
# and again and called it recycling. A first-person excuse with a
# concrete printer detail (the jam, the crumpled sheet) that lands
# on first reading.

TEXT = (
    "Your Honour, you fed me that crumpled sheet three times and "
    "called it recycling -- of course I jammed."
)

assert "\n" not in TEXT, "entry must be a single line"
assert len(TEXT) <= 160, "entry must be at most 160 characters"

if __name__ == "__main__":
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
