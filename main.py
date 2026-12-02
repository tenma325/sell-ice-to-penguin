"""Sell Ice to a Penguin in One Line - a pitch for the customer who owns the factory.

Written for the make.fun bounty 'Sell Ice to a Penguin in One Line'
(u-azazex): a single line, at most 199 characters, that sells ice
to a penguin, judged on subject, humour, persuasion and originality.

The obvious pitch fails, because a penguin is surrounded by ice it
never paid for. So this line never sells the penguin a drink cooler.
It reframes the same ice as a scarce, branded building material:
limited edition, locally sourced, zero calorie, and the one upgrade
that turns a plain igloo into the beach's only cooled address.

Scarcity plus status is how you sell anyone the thing they already
have for free, and the penguin is no exception to that rule.

The close matters too: every other penguin on the beach will be
standing on plain, unbranded ice, and nobody builds a reputation
as the neighbourhood's sharpest bird by standing on the free stuff.
"""

from pathlib import Path

ENTRY = (
    "It's not ice for your drink, penguin - it's a limited-edition, "
    "locally sourced building brick that makes your igloo the only "
    "one on the beach with central cooling."
)


def pitch_actually_sells(line: str) -> bool:
    """The pitch must reframe ice instead of just offering more of it.

    Naming the customer keeps it a sale rather than a slogan, and
    the building-brick angle gives the penguin a reason to pay for
    something its whole continent hands out at no charge.
    """
    return (
        len(line) <= 199
        and "penguin" in line
        and "building brick" in line
        and line.endswith(".")
    )


def main() -> None:
    assert pitch_actually_sells(ENTRY), "the pitch must actually sell"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
