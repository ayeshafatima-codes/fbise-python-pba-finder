"""
diagnostics.py
Scoring and Weakness Finder logic for FBISE Python PBA Practice & Weakness Finder.

Rules followed strictly from the Master Blueprint:
- Keep objective scores separate from self-assessment
- Require at least 3 completed questions before preliminary diagnosis
- Show attempt counts beside percentages
- Never claim overall Python ability from small samples
- Distinguish: Needs Improvement / Preliminary / Not Assessed
"""

from collections import defaultdict

def calculate_accuracy(correct, attempted):
    """Return accuracy percentage or None if no attempts."""
    if attempted == 0:
        return None
    return round((correct / attempted) * 100, 1)


def initialize_stats():
    """Return empty statistics structure."""
    return {
        "objective": {
            "attempted": 0,
            "correct": 0,
            "incorrect": 0
        },
        "self_assessment": {
            "got_it": 0,
            "needs_practice": 0
        },
        "by_topic": defaultdict(lambda: {
            "attempted": 0,
            "correct": 0,
            "incorrect": 0,
            "got_it": 0,
            "needs_practice": 0,
            "question_ids": []
        }),
        "completed_ids": set(),
        "incorrect_ids": [],
        "needs_practice_ids": []
    }


def record_objective_answer(stats, question, is_correct):
    """Record an objectively marked answer. Prevents duplicate scoring."""
    qid = question["id"]
    if qid in stats["completed_ids"]:
        return stats  # already recorded

    stats["completed_ids"].add(qid)
    topic = question["topic_id"]

    stats["objective"]["attempted"] += 1
    stats["by_topic"][topic]["attempted"] += 1
    stats["by_topic"][topic]["question_ids"].append(qid)

    if is_correct:
        stats["objective"]["correct"] += 1
        stats["by_topic"][topic]["correct"] += 1
    else:
        stats["objective"]["incorrect"] += 1
        stats["by_topic"][topic]["incorrect"] += 1
        stats["incorrect_ids"].append(qid)

    return stats


def record_self_assessment(stats, question, rating):
    """
    Record self-assessment.
    rating: "got_it" or "needs_practice"
    """
    qid = question["id"]
    if qid in stats["completed_ids"]:
        return stats

    stats["completed_ids"].add(qid)
    topic = question["topic_id"]

    stats["by_topic"][topic]["attempted"] += 1
    stats["by_topic"][topic]["question_ids"].append(qid)

    if rating == "got_it":
        stats["self_assessment"]["got_it"] += 1
        stats["by_topic"][topic]["got_it"] += 1
    else:
        stats["self_assessment"]["needs_practice"] += 1
        stats["by_topic"][topic]["needs_practice"] += 1
        stats["needs_practice_ids"].append(qid)

    return stats


def get_topic_diagnosis(topic_stats):
    """
    Return diagnosis for a single topic.
    - Needs Improvement: enough attempts + low performance
    - Preliminary: some attempts but limited evidence
    - Not Assessed: fewer than 3 attempts
    """
    attempted = topic_stats["attempted"]
    if attempted < 3:
        return "Not Assessed", "Fewer than 3 completed questions. Not enough evidence yet."

    # Combine objective correctness and self-assessment needs_practice
    correct = topic_stats["correct"]
    needs = topic_stats["needs_practice"]
    total_relevant = correct + topic_stats["incorrect"] + needs + topic_stats["got_it"]

    if total_relevant == 0:
        return "Not Assessed", "No scored attempts yet."

    # Simple evidence-based rule
    success_rate = (correct + topic_stats["got_it"]) / total_relevant

    if attempted >= 5 and success_rate < 0.6:
        return "Needs Improvement", f"Based on {attempted} attempts. Focus on this topic."
    elif success_rate < 0.7:
        return "Preliminary", f"Based on {attempted} attempts. More practice recommended."
    else:
        return "On Track", f"Based on {attempted} attempts. Keep practising to stay strong."


def generate_weakness_report(stats, topics_dict):
    """
    Generate a full weakness report.
    Returns a list of dictionaries ready for display.
    """
    report = []
    for topic_id, topic_name in topics_dict.items():
        tstats = stats["by_topic"][topic_id]
        diagnosis, message = get_topic_diagnosis(tstats)

        accuracy = None
        if tstats["correct"] + tstats["incorrect"] > 0:
            accuracy = calculate_accuracy(tstats["correct"], tstats["correct"] + tstats["incorrect"])

        report.append({
            "topic_id": topic_id,
            "topic_name": topic_name,
            "attempted": tstats["attempted"],
            "correct": tstats["correct"],
            "incorrect": tstats["incorrect"],
            "got_it": tstats["got_it"],
            "needs_practice": tstats["needs_practice"],
            "accuracy": accuracy,
            "diagnosis": diagnosis,
            "message": message
        })

    # Sort: Needs Improvement first, then Preliminary, then others
    order = {"Needs Improvement": 0, "Preliminary": 1, "On Track": 2, "Not Assessed": 3}
    report.sort(key=lambda x: order.get(x["diagnosis"], 99))
    return report


def get_revision_question_ids(stats):
    """Return unique list of question IDs that need revision."""
    ids = list(dict.fromkeys(stats["incorrect_ids"] + stats["needs_practice_ids"]))
    return ids
