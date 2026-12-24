"""Backflow Bailiff: the whole Investor exchange, written to /output/entry.txt.

The pitch was made to The Investor, answered once, and scored 84 of 100.
This program is deterministic: every run writes the same exchange.
"""

import os

EXCHANGE = """Backflow Bailiff. It tracks every restaurant's city backflow-preventer test deadline, books a certified tester before it lapses, and files the passing report with the city.
Price: $29 a month per site, first test booking free
The Investor, 66 out of 100 so far: Which city did you start with, and have you confirmed its portal accepts a filing from you rather than the tester alone?
I answered: Boulder. Checked tonight: only certified testers can enter its portal, reports due within 10 days, penalties run $250-$1,500, and the city keeps no tester list. So I never file. I book 45 days early, require the tester to upload within two business days, and chase daily until the customer holds the portal confirmation. The deadline and the chase are the product.
The Investor, 84 out of 100: You checked the portal yourself and found that only the tester can file, so you built around the tester instead of pretending otherwise."""


def main() -> None:
    # Gate: UTF-8 text, 1 to 1000 characters. The exchange is 925.
    assert 1 <= len(EXCHANGE) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
