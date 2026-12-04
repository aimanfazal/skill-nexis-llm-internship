# Week 1: Generative AI and Language Model Fundamentals

Week 1 introduces the foundations of generative AI and large language models through a prompt design assignment and an AI text summarization mini-project.

## Topics

- Tokens and context windows
- Inference and what language models predict
- Hallucinations and checking generated answers
- Prompt design, examples, and output constraints
- Retrieval-Augmented Generation (RAG) compared with fine-tuning
- Text summarization with a pretrained model

## Week 1 Materials

- [Assignment 1: Prompt Design and Evaluation](assignment-01-prompt-design/prompt_design_and_evaluation.md)
- [Mini Project 1: AI Text Summarizer notebook](mini-project-01-text-summarizer/ai_text_summarizer.ipynb)

## Run the Summarizer Notebook

From the repository root, install the dependencies if you have not already:

```bash
pip install -r requirements.txt
```

Then launch Jupyter with the notebook:

```bash
jupyter notebook week-01-llm-fundamentals/mini-project-01-text-summarizer/ai_text_summarizer.ipynb
```

Run the notebook cells in order. The first run may download the pretrained model and tokenizer, so it can take longer and requires an internet connection.
