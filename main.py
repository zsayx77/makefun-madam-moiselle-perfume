import os

TEXT = (
    "Blend 10ml perfumer's alcohol, 2 drops each orange, mandarin, bergamot, "
    "orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, 1 drop each "
    "patchouli, white musk, vanilla, vetiver, tonka, opoponax. Macerate 4 "
    "weeks, shaking weekly. Patch-test; never use undiluted oils."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
