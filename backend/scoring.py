import json
import re

def heuristic_confidence(answer):
    fillers = re.findall(r"\b(uh|um|maybe|i think)\b", answer.lower())
    length = len(answer.split())

    score = 7
    if length > 80:
        score += 1
    if len(fillers) > 2:
        score -= 1

    return min(max(score, 1), 10)


def final_score(llm_json, answer):
    scores = json.loads(llm_json)
    scores["confidence"] = heuristic_confidence(answer)
    scores["overall"] = round(sum(scores.values()) / 4, 2)
    return scores
