import os

ENTRY = (
    "HOOK 0-2s: 06:00 alarm+balance up;'AI farmed while I slept-win?' "
    "CAP: word-by-word white/black outline low; $+times yellow=proof. "
    "2-8 swap 02:00|8-15 stake 03:30|15-22 fail 05:00|22-27 balance|"
    "27-30 '2x tomorrow?' TOOLS: CapCut, ElevenLabs v3, 9:16. "
    "NEXT: frame+caps+new loop"
)


def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
