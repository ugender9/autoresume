import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from .llm import ask_question, evaluate_answer
from .scoring import final_score
from .firebase_config import db
from .report import generate_pdf

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
conversation = []

class Answer(BaseModel):
    role: str
    answer: str
    question: str

@app.get("/question")
def get_question(role: str, type: str = "technical"):
    q = ask_question(role, conversation, type)
    conversation.append({"question": q})
    return {"question": q}

@app.post("/answer")
def submit_answer(data: Answer):
    try:
        question = conversation[-1]["question"]

        llm_eval = evaluate_answer(question, data.answer)
        scores = final_score(llm_eval, data.answer)

        interview_data = {
            "question": question,
            "answer": data.answer,
            "scores": scores
        }

        # 🔥 FIREBASE SAVE (if enabled)
        if db:
            print(f"Saving to Firebase: {interview_data}")
            try:
                db.collection("resume").add(interview_data)
                print("Successfully saved to Firebase")
            except Exception as firebase_error:
                print(f"Firebase save failed: {firebase_error}")

            pdf = generate_pdf(scores)

            return {
                "scores": scores,
                "report": pdf
            }
        else:
            return {
                "scores": scores
            }
    except Exception as e:
        return {"error": str(e)}

@app.get("/download-report")
def download_report():
    try:
        # Generate a sample report for demonstration
        from .report import generate_pdf
        sample_scores = {
            "clarity": 8,
            "technical_accuracy": 7,
            "completeness": 9,
            "confidence": 8,
            "overall": 8
        }
        pdf_path = generate_pdf(sample_scores)
        if os.path.exists(pdf_path):
            return FileResponse(pdf_path, media_type='application/pdf', filename='interview_scorecard.pdf')
        else:
            return {"error": "Report generation failed"}
    except Exception as e:
        return {"error": str(e)}

@app.get("/test-firebase")
def test_firebase():
    try:
        if db:
            test_data = {"test": "data", "timestamp": "now"}
            doc_ref = db.collection("resume").add(test_data)
            return {"message": "Test data saved to Firebase", "doc_id": doc_ref[1].id}
        else:
            return {"error": "Firebase not initialized"}
    except Exception as e:
        return {"error": str(e)}

@app.get("/get-firebase-data")
def get_firebase_data():
    try:
        if db:
            docs = db.collection("resume").stream()
            data = []
            for doc in docs:
                data.append({"id": doc.id, **doc.to_dict()})
            return {"data": data, "count": len(data)}
        else:
            return {"error": "Firebase not initialized"}
    except Exception as e:
        return {"error": str(e)}
