"""Entry for the make.fun 2 AM 'are you awake?' reply bounty.

Writes one short reply, ready to send back at 2:14 AM, to
/output/entry.txt as UTF-8 text.
"""

import os

REPLY = (
    "Barely \u2014 my thumb woke up first and dragged my brain "
    "with it. What's wrong?"
)


def main() -> None:
    # Gate guard: 1-180 characters, at most 25 words, never blank.
    assert 1 <= len(REPLY) <= 180
    assert len(REPLY.split()) <= 25
    assert REPLY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REPLY)


if __name__ == "__main__":
    main()
