"""Snooze-button diplomacy, rendered as a tiny negotiation transcript."""

from dataclasses import dataclass
from pathlib import Path
import os


@dataclass
class Offer:
    minutes: int
    plea: str

    def render(self) -> str:
        return f"+{self.minutes} min: {self.plea}"


BARGAINING_ROUNDS = [
    Offer(5, "just five more minutes, I swear on the pillow"),
    Offer(5, "the blanket has taken a hostage and it is me"),
    Offer(5, "we can both walk away from this beep like adults"),
    Offer(5, "my pillow is acting as mediator and it says yes"),
]


def negotiate(rounds):
    """Escalate politely until the alarm accepts the final terms."""
    transcript = []
    total = 0
    for offer in rounds:
        total += offer.minutes
        transcript.append(offer.render())
    verdict = (
        f"Settlement reached after {total} minutes of hostage "
        "negotiating with a beep: I was not lazy, I was in talks, "
        "and the talks were going great until consciousness returned."
    )
    return transcript, verdict


def main():
    rounds, verdict = negotiate(BARGAINING_ROUNDS)
    excuse = " ".join([*rounds, verdict])
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or ".")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
