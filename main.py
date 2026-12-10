import os

ENTRY = "DIY inspired-by Sauvage (not the original): Make 100 g eau de toilette. Weigh 72 g perfumer's alcohol, 18 g fragrance concentrate, 10 g distilled water. For concentrate (18 g): bergamot oil 5.4 g, Sichuan pepper 0.9 g, lavender 2.7 g, star anise 0.7 g, nutmeg 0.7 g, geranium 1.4 g, ambroxan 3.6 g, cedarwood 1.8 g, labdanum 0.8 g. Dissolve ambroxan and labdanum in alcohol first, warm gently, then add oils in listed order, stir, add water slowly. Seal in dark glass, macerate 3-4 weeks cool and dark, shake daily week one, filter, rest 48 hours. Patch-test, avoid eyes and broken skin, keep from flame and children; citrus oils can sensitize in sun, so apply under clothing. Label with date and batch."
MIN_CHARS, MAX_CHARS = 700, 980


def main():
    count = len(ENTRY)
    assert MIN_CHARS <= count <= MAX_CHARS, f"char gate failed: {count} not in {MIN_CHARS}-{MAX_CHARS}"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(count)


if __name__ == "__main__":
    main()
# gate check: entry length is validated above before writing the output file
