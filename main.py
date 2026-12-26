# Writes the make.fun entry to /output/entry.txt.
from pathlib import Path


def main():
    fragments = [
        "Job: payment reminder, gentle/firm/final, [amount] and [days] kept exactly.\n",
        "First work (68):\n",
        "Gentle: Hello, [amount] was due [days] days ago. Paid? Thank you. If not, payment this week helps; reply either way.\n",
        "Firm: Hello, [amount] is [days] days overdue. Pay this week, or reply today with your pay date.\n",
        "Final: Hello, [amount] is unpaid [days] days past due. Pay today, or reply today to agree a next step.\n",
        "Lead: missing subject lines; final needs one clear, threat-free next step.\n",
        "Second work (88):\n",
        "Subject: Friendly note on [amount]\n",
        "Gentle: Hello, [amount] was due [days] days ago. Paid? Thank you. If not, payment this week helps; reply either way.\n",
        "Subject: [amount], [days] days overdue\n",
        "Firm: Hello, [amount] is [days] days overdue. Pay this week, or reply today with your pay date.\n",
        "Subject: Final reminder: [amount]\n",
        "Final: Hello, [amount] is unpaid [days] days past due. Pay today; if you cannot, reply today and we agree a date together.\n",
        "Note: no consequence invented; none was given.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 1000, len(text)
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
