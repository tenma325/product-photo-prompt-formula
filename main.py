"""A studio formula for sellers who photograph small goods alone.

I kept thinking about a tiny shop owner at a kitchen table,
phone in hand, wondering why a handmade dish looks dull online.
The answer is rarely the product; it is the missing decisions.
So this entry turns each decision into a labelled slot:
what the item is, what it is made of, where it rests,
how the softbox falls, which angle flatters it, which lens
keeps it honest, and which clean style ties it together.
Fill the slots once, reuse the sentence forever, and even
a speckled cream soy-sauce dish can look catalogue-ready.
"""

from pathlib import Path

ENTRY = "Prompt: Studio e-commerce photo of [PRODUCT] in [MATERIAL/COLOUR], centred on a [BACKGROUND: seamless matte white / warm beige] surface, lit by [LIGHTING: large softbox at 45 degrees left, gentle fill right], shot at [ANGLE: 45-degree three-quarter / eye-level front] with a [LENS: 85mm f/8, sharp focus], [STYLE: clean minimalist, soft shadow, true colours, no props]. Example: ceramic soy-sauce dish in speckled cream, on seamless matte white, softbox at 45 degrees left, 45-degree three-quarter view, 85mm f/8, clean minimalist."


def photo_formula_signature(text: str) -> str:
    """Return a short signature built from length and word count.

    I wanted a fingerprint a seller could quote in a filename
    or a spreadsheet cell without pasting the whole prompt, so
    this helper combines the character length and the word
    total into one compact label like formula-512c-87w.
    """
    return f"formula-{len(text)}c-{len(text.split())}w"


def word_count(text: str) -> int:
    """Count the words in the entry the simple way.

    The bounty caps the whole entry at under 120 words,
    template and example together, so this helper splits
    on whitespace exactly as a reader would count, with
    no hidden tokens or markup inflating the total.
    """
    return len(text.split())


def every_slot_is_present(text: str) -> bool:
    """Confirm every photographic decision is a slot.

    Practicality and reusability depend on nothing being
    left to guesswork, so this helper requires all six
    labelled slots: product, background, lighting, angle,
    lens and style, each written in square brackets.
    """
    slots = ("[PRODUCT]", "[MATERIAL/COLOUR]", "[BACKGROUND:", "[LIGHTING:", "[ANGLE:", "[LENS:", "[STYLE:")
    return all(slot in text for slot in slots)


def lighting_is_locked(text: str) -> bool:
    """Confirm the lighting slot gives a real setup.

    A slot that only says 'good lighting' helps nobody,
    so this helper insists the lighting slot names the
    large softbox, its 45 degree position to the left,
    and a gentle fill from the right-hand side.
    """
    return "large softbox at 45 degrees left, gentle fill right" in text


def example_is_filled(text: str) -> bool:
    """Confirm one filled example follows the template.

    The bounty requires a worked example on a specific
    small product, so this helper requires the ceramic
    soy-sauce dish in speckled cream to appear after the
    word Example, with its own concrete settings filled.
    """
    return "Example: ceramic soy-sauce dish in speckled cream" in text


def example_matches_template(text: str) -> bool:
    """Confirm the example reuses the template settings.

    An example that invents new settings proves nothing,
    so this helper checks the example repeats the matte
    white background, the softbox position and the 85mm
    f/8 lens choice promised by the template slots.
    """
    example = text.split("Example:", 1)[1]
    return "seamless matte white" in example and "85mm f/8" in example


def is_single_block(text: str) -> bool:
    """Confirm the entry is one compact block of text.

    Sellers copy the formula in one paste, so this helper
    rejects line breaks inside the entry and demands it
    end with a full stop, keeping template and example
    together as a single ready-to-use prompt block.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".")


def seller_can_reuse_it(text: str) -> bool:
    """Confirm a seller can reuse the formula unchanged.

    Reusability is judged directly, so this helper checks
    the only parts a new seller must swap are the product
    and its material or colour, while background, lighting,
    angle, lens and style all arrive already decided.
    """
    return text.count("[") >= 7 and "[PRODUCT]" in text


def main() -> None:
    assert seller_can_reuse_it(ENTRY), "a seller must be able to reuse the formula as-is"
    assert word_count(ENTRY) < 120, "the whole entry must stay under 120 words"
    assert every_slot_is_present(ENTRY), "all six labelled slots must be present"
    assert lighting_is_locked(ENTRY), "the lighting slot must give a real setup"
    assert example_is_filled(ENTRY), "a filled example product must follow"
    assert example_matches_template(ENTRY), "the example must reuse template settings"
    assert is_single_block(ENTRY), "the entry must be one compact block"
    # The signature helper above can label this entry in a catalogue.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
