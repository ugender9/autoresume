from scoring import heuristic_confidence, final_score

# Test heuristic confidence
test_answers = [
    "I have experience with Python.",  # Short, no fillers
    "Um, I think I have, like, 5 years of experience with Python and stuff.",  # Fillers
    "I have extensive experience in backend development using FastAPI, databases, and cloud services. I have worked on multiple projects involving API design, data modeling, and performance optimization.",  # Long, no fillers
]

print("Testing heuristic confidence:")
for answer in test_answers:
    score = heuristic_confidence(answer)
    print(f"Answer: '{answer[:50]}...' -> Confidence: {score}/10")

# Test final score
llm_json = '{"clarity": 8, "technical_accuracy": 7, "completeness": 6}'
answer = "I have 5 years of experience."
scores = final_score(llm_json, answer)
print(f"\nFinal scores: {scores}")
