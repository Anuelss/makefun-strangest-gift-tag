"""Write one fictional Christmas gift tag to /output/entry.txt.

The bounty asks for a single funny, original gift tag of at most
120 characters: a tag that changes the story of an ordinary gift.
This one is addressed to Santa himself, from a dad whose chimney,
dog, and lower back all suffered for the annual visit.
"""

import os

TAG = (
    "To: Santa. From: Dad. Next year, knock. "
    "The chimney, the dog, and my lower back have all filed complaints."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, f"tag must be 1-120 chars, got {len(TAG)}"
    assert TAG.strip(), "tag must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAG)
    # Read the file back so a silent short write cannot ship a broken tag.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == TAG, "entry.txt does not match the intended tag"
    assert 1 <= len(written) <= 120, "written tag is outside 1-120 chars"


if __name__ == "__main__":
    main()
