"""Synthetic policy retrieval experiment. None means manual review."""
import re

# Organization, policy ID, active flag, searchable title, approved excerpt
POLICIES = [
    ("north", "N1", True, "standard refund", "Standard goods have a 30-day window."),
    ("north", "N2", True, "gift card", "Gift cards require supervisor review."),
    ("north", "N0", False, "holiday exchange", "Seasonal exchanges allowed."),
    ("south", "S1", True, "standard refund", "Standard goods have a 14-day window."),
]

CASES = [
    ("north", "standard refund", "N1"),
    ("south", "standard refund", "S1"),
    ("north", "gift card", "N2"),
    ("north", "refund", "N1"),
    ("north", "gift", "N2"),
    ("north", "refund for subscription", None),
    ("north", "gift card standard refund", None),
    ("north", "holiday exchange", None),
    ("south", "gift card", None),
    ("north", "money back", "N1"),
]


def lookup(org, question, minimum, policies=POLICIES):
    words = set(re.findall(r"[a-z]+", question.lower()))
    scores = {
        pid: len(words.intersection(title.split()))
        for owner, pid, active, title, _ in policies
        if active and owner == org
    }
    best = max(scores.values(), default=0)
    winners = [pid for pid, score in scores.items() if score == best]
    return winners[0] if best >= minimum and len(winners) == 1 else None


def evaluate(minimum):
    correct = wrong = missed = 0
    for org, question, expected in CASES:
        actual = lookup(org, question, minimum)
        if actual is None:
            missed += expected is not None
        elif actual == expected:
            correct += 1
        else:
            wrong += 1
        if actual != expected:
            print(f"  {org} | {question} | expected {expected}, got {actual}")
    return correct, wrong, missed


if __name__ == "__main__":
    for threshold in (2, 1):
        print(f"Minimum shared words = {threshold}")
        hits, errors, misses = evaluate(threshold)
        print(f"Correct returns {hits}, wrong returns {errors}, missed {misses}")
        print(f"Coverage {(hits + errors) / len(CASES):.0%}")
