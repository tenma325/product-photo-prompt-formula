# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tenma325/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tenma325/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

This repository holds my entry for the make.fun bounty [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

A single reusable AI image prompt, kept under 120 words,
that helps a small seller turn an ordinary product shot
into a calm, studio-quality e-commerce photograph.
Every photographic choice is already decided and labelled,
so the seller only names the product and its finish.

**Entry:** Prompt: Studio e-commerce photo of [PRODUCT] in [MATERIAL/COLOUR], centred on a [BACKGROUND: seamless matte white / warm beige] surface, lit by [LIGHTING: large softbox at 45 degrees left, gentle fill right], shot at [ANGLE: 45-degree three-quarter / eye-level front] with a [LENS: 85mm f/8, sharp focus], [STYLE: clean minimalist, soft shadow, true colours, no props]. Example: ceramic soy-sauce dish in speckled cream, on seamless matte white, softbox at 45 degrees left, 45-degree three-quarter view, 85mm f/8, clean minimalist.

## About this entry

I wrote this formula for sellers who are not photographers.
Most product photos fail quietly: the light is uneven,
the background argues with the object, and the angle hides
the very detail a buyer came to inspect and trust.
By freezing those choices into named slots, the prompt
removes guesswork before the image model ever starts.
A maker can photograph a mug on Monday and a ring on
Friday with the same sentence and the same quiet mood.
The filled soy-sauce dish example proves the slots close
neatly, leaving a prompt that is short, honest, and reusable.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt` and prints the same text to standard output.
Before writing, it checks the entry stays under 120 words, all six slots are present, and the filled example reuses the template settings.
A small signature helper also summarises the entry by its character length and word count for easy cataloguing.

## License

MIT — see `LICENSE`.

Swap only the product slot, and the formula is ready for the next item in your shop.
