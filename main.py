"""Write a short rescue plan for an oversalted pot of vegetable soup."""

import os
from pathlib import Path

PLAN = """1. Ladle out one-third of the soup, about 1 litre, into a tub; freeze it later as salty stock, so nothing is wasted.
2. Boil a kettle. Stir 1 litre hot water into the pot with 200g frozen peas or chopped carrot and 80g red lentils or rice.
3. Simmer 10 minutes, stirring twice, until the lentils or rice are tender; add 200ml more hot water if thick.
4. Taste. Stir in 2 teaspoons lemon juice or vinegar and 1 tablespoon olive oil; simmer 1 minute.
5. Serve over plain rice or bread, with no salty toppings.
Why it works: removing salty liquid and adding unsalted volume truly dilutes the salt; acid and fat soften its taste.
"""


def check_plan() -> None:
    """Keep the plan inside the word and character limits."""
    assert len(PLAN.split()) <= 120
    assert 1 <= len(PLAN) <= 780


def main() -> None:
    check_plan()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(PLAN, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
