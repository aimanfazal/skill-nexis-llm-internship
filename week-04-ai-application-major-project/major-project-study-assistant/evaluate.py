import json
import time
import os
from app import process_pdfs, answer_question

sample_dir = "sample_docs"
pdfs = [os.path.join(sample_dir, f) for f in os.listdir(sample_dir) if f.endswith(".pdf")]
status, _ = process_pdfs(pdfs)
print(status, "\n")

with open("../assignment-04-ai-assistant-evaluation/test_questions.json", "r") as f:
    questions = json.load(f)

for item in questions:
    t0 = time.time()
    ans = answer_question(item["question"], [])
    dt = round(time.time() - t0, 2)
    print(f"Q{item['id']} [{item['category']}] ({dt}s): {item['question']}")
    print(f"   -> {ans}\n")