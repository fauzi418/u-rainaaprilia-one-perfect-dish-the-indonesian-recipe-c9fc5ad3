#!/usr/bin/env python3
"""Write one Indonesian recipe to entry.txt in the output directory."""

import os
import tempfile

RECIPE = """Ayam Woku Belanga (Manado) — chicken drowned in a fiery golden sauce that smells like a thunderstorm over a spice market. Serves 3-4; 35 min.
800g bone-in chicken, skin on. Paste: 8 shallots, 5 garlic, 10 red chilies, 8 bird's-eye chilies, 3cm turmeric, 2cm ginger, 4 candlenuts. Plus 2 lemongrass stalks bruised, 6 kaffir lime leaves torn, 1 pandan leaf knotted, 2 tomatoes wedged, 60g kemangi basil, 3 tbsp oil, 250ml water, 1.5 tsp salt, 1 tsp sugar, juice of 1 lime.
1. Blend paste rough, not smooth. Fry in oil over medium heat 6-8 min, stirring, until deep orange and the oil splits out — this is where the flavor is born.
2. Lemongrass, lime leaves, pandan, tomatoes in; 2 min until tomatoes collapse.
3. Chicken, salt, sugar; toss 5 min on medium-high until every piece is lacquered.
4. Water in, lid on, low simmer 15 min. Lid off, reduce 5-7 min until sauce clings glossy and meat pulls from the bone.
5. Off heat: kemangi 30 seconds, lime juice, taste — it should hit hot, salty, sour in that order. Flood hot rice with sauce; eat with hands.
"""


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("recipe must be 1-1000 non-blank characters")
    data = text.encode("utf-8")
    data.decode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
