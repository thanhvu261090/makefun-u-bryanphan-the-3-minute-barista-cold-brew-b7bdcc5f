import os

# 180-character concentrate formula: exact 1:5 ratio, sea-salt grind,
# 16h steep, gentle strain (never squeeze = no bitterness), 1:1 dilution.
ENTRY = "100g coarse coffee (sea-salt grind) + 500g cold water (1:5) in jar; stir, cover, steep 16h room temp. Strain gently, never squeeze grounds (bitter). Dilute 1:1 water/milk over ice."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
