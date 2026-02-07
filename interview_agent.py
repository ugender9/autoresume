import json
import random
from datetime import datetime

class InterviewAgent:
    def __init__(self):
        self.questions = [
            "Can you explain what a REST API is?",
            "How would you optimize a slow database query?",
            "Describe your experience with version control systems.",
            "What is the difference between supervised and unsupervised learning?",
            "How do you handle errors in your code?"
        ]
        self.responses = []
        self.scores = {}

    def ask_questions(self):
        print("Welcome to the Auto Scorecard Interview Agent!")
        print("Please answer the following questions:\n")

        for i, question in enumerate(self.questions, 1):
            print(f"Question {i}: {question}")
            answer = input("Your answer: ")
            self.responses.append({"question": question, "answer": answer})
            print()

    def score_clarity(self, answer):
        # Heuristic: Count words, check for structure
        word_count = len(answer.split())
        if word_count > 20:
            return min(10, word_count // 10)  # Scale up to 10
        return max(1, word_count // 2)

    def score_technical_accuracy(self, answer):
        # Simple keyword matching (in real app, use NLP)
        tech_keywords = ["api", "database", "query", "git", "machine learning", "error", "exception"]
        matches = sum(1 for keyword in tech_keywords if keyword.lower() in answer.lower())
        return min(10, matches * 2)

    def score_completeness(self, answer):
        # Check if answer addresses the question (heuristic)
        if len(answer) > 50 and ("because" in answer.lower() or "example" in answer.lower()):
            return 8
        elif len(answer) > 20:
            return 6
        else:
            return 4

    def score_confidence(self, answer):
        # Heuristic: Length and use of assertive language
        assertive_words = ["i know", "i can", "definitely", "surely"]
        matches = sum(1 for word in assertive_words if word in answer.lower())
        base_score = min(10, len(answer) // 10)
        return min(10, base_score + matches)

    def calculate_scores(self):
        for response in self.responses:
            answer = response["answer"]
            self.scores[response["question"]] = {
                "clarity": self.score_clarity(answer),
                "technical_accuracy": self.score_technical_accuracy(answer),
                "completeness": self.score_completeness(answer),
                "confidence": self.score_confidence(answer)
            }

    def generate_report(self):
        report = {
            "interview_date": datetime.now().isoformat(),
            "questions_and_scores": self.scores,
            "overall_average": {
                dim: sum(scores[dim] for scores in self.scores.values()) / len(self.scores)
                for dim in ["clarity", "technical_accuracy", "completeness", "confidence"]
            }
        }
        return report

    def export_report(self, filename="scorecard_report.json"):
        report = self.generate_report()
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"Scorecard report exported to {filename}")

    def run_interview(self):
        self.ask_questions()
        self.calculate_scores()
        self.export_report()

if __name__ == "__main__":
    agent = InterviewAgent()
    agent.run_interview()
