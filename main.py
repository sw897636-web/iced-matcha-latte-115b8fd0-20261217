import os

ENTRY = (
    "Sift 4g ceremonial matcha into a bowl. "
    "Add 60g water at 78°C and whisk briskly in a zigzag motion for 20 seconds "
    "until smooth and foamy, with no clumps. Stir in 8g honey while warm "
    "until fully dissolved. "
    "Put 100g ice in a glass, add 180g cold whole milk, then slowly "
    "pour the matcha in a thin stream over the ice so it layers on top. Stir before drinking. "
    "Tip: keep matcha to water at 1:15 (4g to 60g) so the flavour stays "
    "clear through the milk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
