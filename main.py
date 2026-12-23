"""One Image Prompt That Always Works.

A reusable prompt needs three anchors that survive any subject: an action
(mid-task, so hands and posture tell a story), honest light (available
light, so nothing looks staged), and one battered object in the foreground
that gives every frame the same lived-in signature. The mug is that object:
small enough to belong anywhere, worn enough to be believed.
"""

import os

PROMPT = (
    "Photograph any subject mid-task in available light, a chipped "
    "enamel mug in the foreground, background soft, nobody posing."
)
DETAIL = "Forced detail: that chipped enamel mug, tea-stained inside, in every frame."


def main() -> None:
    assert len(PROMPT) <= 140, len(PROMPT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROMPT + "\n" + DETAIL + "\n")
    print(PROMPT)
    print(DETAIL)


if __name__ == "__main__":
    main()
