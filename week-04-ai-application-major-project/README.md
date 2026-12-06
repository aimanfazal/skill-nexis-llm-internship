# Week 4: AI Application and Major Project

Week 4 brings the internship concepts together in a multi-document study assistant and evaluates its answers across direct, multi-passage, and unsupported questions.

## Topics

- Building an interactive user interface with Gradio
- Multi-document Retrieval-Augmented Generation (RAG)
- Citing source documents and page numbers
- Summarizing selected study documents
- Generating practice questions from study material
- Measuring response latency
- Evaluating the assistant with a 20-question test set

## Week 4 Materials

- [Assignment 4: AI Assistant Evaluation Report](assignment-04-ai-assistant-evaluation/evaluation_report.md)
- [Major Project: Study Assistant app](major-project-study-assistant/app.py)
- [Major Project: Evaluation script](major-project-study-assistant/evaluate.py)
- Evaluation questions: [`test_questions.json`](assignment-04-ai-assistant-evaluation/test_questions.json)
- Sample PDFs are in [`major-project-study-assistant/sample_docs/`](major-project-study-assistant/sample_docs/)

## Setup

From the repository root, install the project dependencies if you have not already:

```bash
pip install -r requirements.txt
```

The app and evaluation script use paths relative to the project folder. Run both commands from that folder:

```bash
cd week-04-ai-application-major-project/major-project-study-assistant
python app.py
```

The Gradio app loads the PDFs in `sample_docs/` on startup. To run the evaluation in a separate terminal, first navigate to the same project folder and run:

```bash
python evaluate.py
```

The first run may download embedding and language models, so it requires an internet connection and can take some time.
