# Phone voice entry: charged to 100%, now at 3%, needs a nap. Revised in two passes.
TEXT = "You charged me to 100% at 2 a.m., then used me as a flashlight, a mirror, and a pillow — I'm at 3% and honestly, I respect the hustle but I need a nap."


def main():
    print(TEXT)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
