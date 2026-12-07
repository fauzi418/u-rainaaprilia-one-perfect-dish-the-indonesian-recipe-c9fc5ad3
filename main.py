#!/usr/bin/env python3
"""Write one Indonesian recipe to entry.txt in the output directory."""

import os
import tempfile

RECIPE = """Ayam Woku Belanga (Manado) — chicken drowned in fiery golden sauce, smelling like a thunderstorm over a spice market. Serves 3-4; 35 min.
800g bone-in chicken. Paste: 8 shallots, 5 garlic, 10 red chilies, 8 bird's-eye chilies, 3cm turmeric, 2cm ginger, 4 candlenuts. Plus 2 lemongrass stalks bruised, 6 kaffir lime leaves torn, 1 pandan leaf knotted, 2 tomatoes wedged, 60g kemangi basil, 3 tbsp oil, 250ml water, 1.5 tsp salt, 1 tsp sugar, juice of 1 lime.
1. Blend paste rough. Fry in oil, medium heat, 6-8 min, stirring, until deep orange and oil splits out — flavor is born here.
2. Lemongrass, lime leaves, pandan, tomatoes; 2 min until tomatoes collapse.
3. Chicken, salt, sugar; toss 5 min medium-high until lacquered.
4. Water, lid, low simmer 15 min. Uncover, reduce 5-7 min until glossy sauce clings, meat pulls from bone.
5. Off heat: kemangi 30 sec, lime, taste hot-salty-sour in that order. Flood hot rice; eat with hands.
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
