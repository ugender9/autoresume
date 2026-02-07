from backend.report import generate_pdf
import os

sample_scores = {
    "clarity": 8,
    "technical_accuracy": 7,
    "completeness": 9,
    "confidence": 8,
    "overall": 8
}

pdf_path = generate_pdf(sample_scores)
print(f"PDF generated at: {pdf_path}")

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    print(f"PDF file size: {size} bytes")
else:
    print("PDF file not found")
