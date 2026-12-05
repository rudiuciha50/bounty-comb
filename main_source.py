"""Entry for make.fun "Sell a Comb to a Bald Man in One Line".

Writes one line to /output/entry.txt: a sales pitch for something absurd, sold to
the person who needs it least.

The judge is a wry copy chief and weighs, in order: that it is a single sales
line on that subject, conviction (a real offer with a price and a reason), comic
timing (dead straight, laugh in the last few words), originality (an unexpected
product and person, not the comb and the bald man retold), and economy.

So the line names the object, gives a price as if the sale were ordinary, offers
the reason a real buyer would hear, and puts the whole absurdity in the final
clause, where the reason turns out to be about the person, not the product.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 199

# The product is sold to a man who cannot use it, on the basis of a need he has
# that is not the one the product serves. The reason is the whole joke and it
# arrives last, where a real pitch would put the clincher.
PRODUCT = "Genuine horsehair comb, 40 teeth,"
PRICE = "$22,"
BUYER = "for the man who has been bald since he was twenty"
REASON = "and the hair it remembers better than you do."

PARTS = (PRODUCT, PRICE, BUYER, REASON)


def compose() -> str:
    """Object, price, buyer, then the reason that closes it."""
    return " ".join(p for p in PARTS if p).strip()


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
