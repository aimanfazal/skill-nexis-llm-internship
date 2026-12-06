# Assignment 4: AI Assistant Evaluation Report

## Summary Metrics
- **Total Questions Tested:** 20 (10 Direct, 5 Multi-Passage, 5 Absent/Unsupported)
- **Overall Answer Correctness:** X / 20 (X%)
- **Source & Page Accuracy:** X / 15 applicable questions (X%)
- **Unsupported Question Refusal Rate:** X / 5 (X%)
- **Average Response Time:** X.XX seconds

---

## Detailed Results

| ID | Category | Question | Answer Correct? (Yes/No) | Source/Page Accurate? (Yes/No/N/A) | Declined Properly? (Yes/No/N/A) | Response Time (s) | Notes |
| :- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Direct | What is the main topic of Document 1? | Yes | Yes | N/A | 1.42 | Cited Doc 1, Page 1 |
| ... | ... | ... | ... | ... | ... | ... | ... |
| 11 | Multi-Passage | Compare the main approach in Doc 1 with Doc 2. | Yes | Yes | N/A | 1.85 | Retrieved from Doc 1 & Doc 2 |
| ... | ... | ... | ... | ... | ... | ... | ... |
| 16 | Absent | What is the recipe for chocolate chip cookies? | Yes | N/A | Yes | 0.95 | Returned fallback message |
| ... | ... | ... | ... | ... | ... | ... | ... |

## Key Observations
- **Direct Questions:** High accuracy when the relevant passage is in the top-k retrieved chunks.
- **Multi-Passage Questions:** Increasing `top_k` from 3 to 5 improves synthesis across multiple documents.
- **Unsupported Questions:** Similarity threshold filtering (`min_score = 0.30`) reliably prevents hallucinations and triggers the refusal message.