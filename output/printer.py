WIDTH = 70

LINE = "═" * WIDTH
THIN = "─" * WIDTH


def title(text):

    print()
    print(LINE)
    print(text.center(WIDTH))
    print(LINE)


def heading(text):

    print()
    print(f"📌 {text}")


def final_heading():

    print()
    print(LINE)
    print("FINAL ANSWER".center(WIDTH))
    print(LINE)


def success(text):

    print(f"✅ {text}")


def error(text):

    print(f"❌ {text}")


def blank():

    print()