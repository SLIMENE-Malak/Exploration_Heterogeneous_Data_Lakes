"""Métriques TA / CTA / CPA. Seul evaluation/ lit data/ground_truth/."""

from src.schemas import MetricsReport


def evaluate(predictions, references) -> MetricsReport:
    raise NotImplementedError
