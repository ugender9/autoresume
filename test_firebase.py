import requests
import time

# Test Firebase data storage
def test_firebase_storage():
    # First, get a question
    question_res = requests.get("http://localhost:8000/question?role=Backend%20Developer&type=technical")
    if question_res.status_code == 200:
        question_data = question_res.json()
        print(f"Question: {question_data['question']}")

        # Submit an answer
        answer_data = {
            "role": "Backend Developer",
            "answer": "This is a test answer to check Firebase storage functionality.",
            "question": question_data['question']
        }

        answer_res = requests.post("http://localhost:8000/answer", json=answer_data)
        if answer_res.status_code == 200:
            response_data = answer_res.json()
            print(f"Scores: {response_data['scores']}")
            print("✅ Answer submitted successfully!")

            # Check if Firebase is enabled
            if 'report' in response_data:
                print("✅ Firebase is enabled and PDF was generated")
            else:
                print("ℹ️ Firebase may not be enabled or PDF generation failed")

        else:
            print(f"❌ Failed to submit answer: {answer_res.status_code}")
    else:
        print(f"❌ Failed to get question: {question_res.status_code}")

if __name__ == "__main__":
    test_firebase_storage()
