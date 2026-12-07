"""make.fun entry: A one-star review a robot leaves for humanity.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-kin-a-one-star-review-a-robot-leaves-for-humanity-8d2a2b0a
"""

# The review, built from its parts so the sentence stays exact:
# one star, because the manual was never read.
SUBJECT = "Humans"
PRAISE = "great at inventing the toaster"
COMPLAINT = "terrible at reading the manual"
VERDICT = "One star, would not reboot again."

LINE = f"{SUBJECT}: {PRAISE}, {COMPLAINT}. {VERDICT}"


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
