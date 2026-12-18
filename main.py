"""Kitchen Perfumery: an inspired-by Libre recipe.

The entry text is a complete beginner recipe for one 30 g bottle:
every material weighed in grams, the public Libre notes arranged
as top, heart and base, short mixing and maceration steps, and a
patch-test safety note. It is an original interpretation built
from the published note list, not the proprietary formula, and
it must fit the 800-character gate, so every line earns its place.
"""

from pathlib import Path

# Title and yield first: a beginner should know the bottle size
# before weighing anything. Thirty grams fills a standard small
# spray bottle and keeps every amount on a kitchen scale's range.
TITLE = "Lavender Hour (inspired by Libre) - one 30 g bottle"

# Top notes are the bright opening: lavender leads, mandarin
# sweetens it, blackcurrant bud adds a tart green snap in a tiny
# dose, and petitgrain keeps the citrus leafy rather than juicy.
TOP = "Top: lavender oil 1.50 g, mandarin oil 0.75 g, blackcurrant bud absolute 0.12 g, petitgrain oil 0.38 g"

# Heart notes carry the floral middle the scent is known for:
# orange blossom for clean white flowers, jasmine for warmth.
# The lavender above bridges into this layer, as in the original
# note pyramid, so it is weighed once and works twice.
HEART = "Heart: orange blossom absolute 0.75 g, jasmine absolute 0.50 g"

# Base notes are what remains on skin hours later: musk for soft
# closeness, vanilla for sweetness, cedar for dry structure and
# a whisper of ambergris accord for salty depth. Synthetic
# accords stand in for musk and ambergris so a beginner can buy
# them cheaply and no animal material is needed.
BASE = "Base: musk accord 0.75 g, vanilla absolute 0.50 g, cedarwood oil 0.38 g, ambergris accord 0.12 g"

# The carrier is listed last with its own gram weight, bringing
# the bottle to exactly 30.00 g at roughly a fifth fragrance --
# strong enough to notice, gentle enough for a first attempt.
CARRIER = "Perfumer's alcohol 24.25 g"

# Mixing order matters for a beginner: heavy base materials go
# in first so nothing volatile evaporates while weighing, the
# alcohol goes in last, and maceration is just a capped bottle
# in a dark cupboard with a daily shake -- no special equipment.
METHOD = (
    "Method: weigh base, then heart, then top into a clean glass "
    "bottle; add the alcohol, cap and swirl until clear. Rest in "
    "a dark cupboard 14 days, shaking gently daily, then rest 2 "
    "more days, filter through a coffee filter into a 30 ml spray."
)

# One clear safety note, as required: patch test first, and stop
# if the skin objects. Alcohol also means keeping the bottle
# away from flames, which the same sentence covers.
SAFETY = (
    "Safety: patch-test a drop on your inner elbow and wait 24 "
    "hours before wearing; stop if it itches or reddens, and "
    "keep away from flames and eyes."
)

# Every published note must be named in the recipe, or the entry
# fails the brief before a judge weighs its clarity.
REQUIRED_NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
]


def assemble_entry():
    """Stack title, layers, method and safety into one recipe."""
    lines = [TITLE, TOP, HEART, BASE, CARRIER, METHOD, SAFETY]
    return "\n".join(lines)


def check_entry(text):
    """Refuse anything outside the 800-character gate or off-brief."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-800")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"recipe is missing the {note} note")
    if text.count(" g") < 11:
        raise ValueError("every ingredient needs a gram amount")
    if "patch-test" not in lowered:
        raise ValueError("recipe needs its patch-test safety note")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
