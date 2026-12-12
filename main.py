import os

NOTE = (
    "Please, take your time — since March I've memorized your footsteps "
    "passing my dry soil, and my leaves droop lower each time in applause."
)


def validate(note):
    assert 1 <= len(note) <= 200, len(note)
    assert "\n" not in note and note.strip(), "one non-empty line"
    return note


def main():
    note = validate(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(note)


if __name__ == "__main__":
    main()
