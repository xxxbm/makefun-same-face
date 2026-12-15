"""Same-face entry: one reusable image formula, capped at 1000 chars.

The formula locks three things at once -- one named character's face,
one style, one light -- then proves the lock by writing the same
character into three scenes, and ends with a drift checklist a
reader can run over any generated image.
"""
from pathlib import Path

CHARACTER_LOCK = (
    "Character lock (never reword): 'Mara Venn, 34, oval face, left "
    "cheek mole, straight black bob with a blunt fringe, green eyes, "
    "small scar through the right eyebrow'."
)
STYLE_LOCK = (
    "Style lock: 'flat editorial gouache, visible paper grain, palette "
    "of ochre, teal and brick red, no photorealism, no text'."
)
LIGHT_LOCK = (
    "Light lock: 'single soft window light from camera-left, warm "
    "highlight, cool shadow, catchlight at 10 o'clock in both eyes'."
)
TEMPLATE = (
    "Template: [character lock] + [scene slot] + [wardrobe slot] + "
    "[style lock] + [light lock] + 'same face, same proportions, "
    "head-and-shoulders unless the scene slot says otherwise'."
)
EXAMPLES = (
    "Same Mara, three scenes: (1) mending a sail at dawn; (2) arguing "
    "with a parking meter; (3) asleep on a night train -- locks "
    "repeated verbatim in all three prompts."
)
CHECKLIST = (
    "Drift checklist: mole still on the left cheek? fringe blunt, "
    "not wispy? scar through the right brow? palette still ochre/"
    "teal/brick? light still from camera-left with a 10 o'clock "
    "catchlight? Any 'no' means regenerate, never patch the prompt."
)

FORMULA = " ".join(
    [CHARACTER_LOCK, STYLE_LOCK, LIGHT_LOCK, TEMPLATE, EXAMPLES, CHECKLIST]
)
CAP = 1000


def validate_formula(text: str) -> None:
    if len(text) > CAP:
        raise ValueError(f"formula is {len(text)} chars, cap is {CAP}")
    for anchor in ("Mara Venn", "Style lock", "Light lock", "checklist"):
        if anchor not in text:
            raise ValueError(f"formula is missing its {anchor}")


def write_formula(text: str) -> Path:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output destination for same-face")


if __name__ == "__main__":
    validate_formula(FORMULA)
    write_formula(FORMULA)
    print(FORMULA)
