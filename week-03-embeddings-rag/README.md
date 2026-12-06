# Week 3: Embeddings, Semantic Search, and RAG

Week 3 covers retrieving relevant information from PDF documents and using it to answer questions with source references.

## Topics

- Text embeddings and cosine similarity
- Extracting text from PDFs
- Chunking documents while preserving page references
- Evaluating retrieval results across chunk sizes
- Retrieval-Augmented Generation (RAG)
- Handling questions that are outside the document or lack supporting evidence

## Week 3 Materials

- [Assignment 3: Document Retrieval Evaluation](assignment-03-document-retrieval/assignment_03_retrieval_eval.ipynb)
- [Mini Project 3: Chat with Your Notes](mini-project-03-chat-with-notes/chat_with_your_notes.ipynb)

Each notebook uses the PDF stored beside it: `sample_document.pdf` for the assignment and `sample_notes.pdf` for the mini-project.

## Run the Notebooks

From the repository root, install the dependencies if you have not already:

```bash
pip install -r requirements.txt
```

Launch each notebook from its own folder so it can find its PDF:

```bash
cd week-03-embeddings-rag/assignment-03-document-retrieval
jupyter notebook assignment_03_retrieval_eval.ipynb
```

In another terminal, launch the mini-project:

```bash
cd week-03-embeddings-rag/mini-project-03-chat-with-notes
jupyter notebook chat_with_your_notes.ipynb
```

Run the cells in order. The first run may download embedding and language models, so it requires an internet connection and may take some time.
