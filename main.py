"""Build the make.fun payment reminder entry."""
from pathlib import Path


def main():
    fragments = [
        "Job: rewrite a payment reminder three ways - gentle, firm, final - keeping [amount] and [days] exactly.\n",
        "First work (score 68):\n",
        "Gentle: Hello, a friendly note that [amount] was due [days] days ago. If already paid, thank you; if not, payment this week would help. Please reply either way.\n",
        "Firm: Hello, [amount] is now [days] days overdue. Please pay this week, or reply today with the date you will pay.\n",
        "Final: Hello, [amount] remains unpaid [days] days after its due date. Please pay today, or reply today so we can agree the next step.\n",
        "Shift Lead: One thing missing - each version needs a subject line, and the final must name one clear next step without threatening.\n",
        "Second work (score 88):\n",
        "Subject: A friendly note on [amount]\n",
        "Gentle: Hello, a friendly note that [amount] was due [days] days ago. If already paid, thank you; if not, payment this week would help. Please reply either way.\n",
        "Subject: [amount], [days] days overdue\n",
        "Firm: Hello, [amount] is now [days] days overdue. Please pay this week, or reply today with the date you will pay.\n",
        "Subject: Final reminder: [amount]\n",
        "Final: Hello, [amount] remains unpaid [days] days after its due date. Please pay today; if you cannot, reply today and we will agree a payment date together.\n",
        "Note: No consequence was invented, because none was given.",
    ]
    entry = "".join(fragments)
    assert 1 <= len(entry) <= 1000, len(entry)
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
