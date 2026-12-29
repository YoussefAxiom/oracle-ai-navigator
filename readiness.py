"""Oracle AI Success Navigator Essentials: an AI-adoption readiness scorecard.

The course walks through assessing an organisation before starting an AI
project. This turns those dimensions into a scored checklist that returns a
readiness level and the weakest areas to fix first.
"""
from dataclasses import dataclass, field

WEIGHTS = {
    "data": 0.30,
    "use_case": 0.25,
    "skills": 0.20,
    "governance": 0.15,
    "infrastructure": 0.10,
}

LEVELS = [(0.80, "ready"), (0.60, "piloting"), (0.40, "early"), (0.0, "not ready")]


@dataclass
class Assessment:
    scores: dict = field(default_factory=dict)

    def set(self, dimension: str, score: int) -> None:
        """Score a dimension 0-4, where 0 is absent and 4 is mature."""
        if dimension not in WEIGHTS:
            raise KeyError(dimension)
        if not 0 <= score <= 4:
            raise ValueError("score must be between 0 and 4")
        self.scores[dimension] = score

    def weighted(self) -> float:
        """Overall readiness from 0.0 to 1.0. Unassessed dimensions score 0."""
        total = sum(WEIGHTS[d] * self.scores.get(d, 0) / 4 for d in WEIGHTS)
        return round(total, 4)

    def level(self) -> str:
        value = self.weighted()
        for threshold, name in LEVELS:
            if value >= threshold:
                return name
        return "not ready"

    def gaps(self, limit: int = 3) -> list:
        """Dimensions that cost the most points, worst first."""
        missing = [
            (WEIGHTS[d] * (4 - self.scores.get(d, 0)) / 4, d)
            for d in WEIGHTS
        ]
        missing.sort(reverse=True)
        return [d for weight, d in missing if weight > 0][:limit]


def roadmap(assessment: Assessment) -> list:
    """One first action per gap, in priority order."""
    actions = {
        "data": "Inventory data sources and fix the quality of the one dataset the pilot needs.",
        "use_case": "Pick a single measurable use case with a baseline you can compare against.",
        "skills": "Name one owner and give them a short hands-on course plus a real task.",
        "governance": "Write the data-handling and human-review rules before the pilot starts.",
        "infrastructure": "Choose the smallest environment that can run the pilot end to end.",
    }
    return [actions[d] for d in assessment.gaps()]
