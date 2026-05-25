"""Explainability helpers."""


def top_symptom_domains(questionnaire_summary: dict) -> list[str]:
    """Return high-level symptom domains from cluster totals."""

    clusters = questionnaire_summary.get("cluster_scores", {})
    return [name for name, value in sorted(clusters.items(), key=lambda item: item[1], reverse=True) if value]

