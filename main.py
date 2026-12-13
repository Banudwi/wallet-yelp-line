#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending (make.fun entry).

Draft shape, built against the judge criteria in order:
1. Yelp-style review: opens with a two-star rating, so the wallet is
   reviewing its owner like a disappointing small business.
2. Setup + sting: the setup is a forgotten $12.99 gym subscription paid
   for three months; the sting is that the gym's loyalty now belongs
   to the wallet, not the owner.
3. Wallet voice: first person and weary ("I've paid", "to me"), but
   warm rather than cruel -- the joke is affectionate, not an attack.
4. Specificity: a concrete amount ($12.99), a counted repetition
   (three months, applying the lesson from the failed GPS and Phone
   drafts, which lacked counted repetition), and a named human who
   reacts (trainer Sari, who mails the card -- the turn is a human
   consequence, not a measurement or an explanation).
5. Fresh angle: not the stock "I'm empty / he swiped me again" line;
   the wallet has accidentally become the gym's only loyal member.

Rejected candidates:
- Wife Dina confiscating the wallet into her purse after a forgotten
  $7.99 free trial: cute, but the sting explained safety instead of
  landing as a human consequence, and the free-trial angle is common.
- Delivery driver Budi knocking softer over five nights of $18
  emergency snacks: counted and named, but late-night food delivery
  is the first idea everyone has, and a judging mother is stock.

Character count: the entry below is 146 characters, inside the
110-170 target and the gate's 1-199 character limit. It is a single
line of English, written as UTF-8 to entry.txt.
"""

import os

ENTRY = (
    "★★☆☆☆ I've paid $12.99 for three months for a gym he visits "
    "only in dreams; trainer Sari mailed a 'we miss you' card to me, "
    "his only loyal member."
)


def validate_entry(entry: str) -> None:
    """Enforce the bounty gate: one line, 1-199 characters."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(
            f"ENTRY must be 1-199 characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
