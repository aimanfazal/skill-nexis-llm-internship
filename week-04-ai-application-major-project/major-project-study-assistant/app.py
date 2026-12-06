import os
import time
import torch
import gradio as gr
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer, util
from transformers import pipeline

# --- Load Models ---
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
generator = pipeline("text2text-generation", model="google/flan-t5-base", max_new_tokens=200)

# --- Global Knowledge Base State ---
knowledge_base = {
    "docs": {},        # {filename: full_text}
    "chunks": [],      # [{"doc": filename, "page": int, "text": str}]
    "embeddings": None
}


def process_pdfs(file_paths):
    """Loads and chunks valid PDFs, handling invalid or empty uploads."""
    if not file_paths:
        return "⚠️ No files provided. Please upload at least one valid PDF.", gr.update(choices=[])

    new_chunks = []
    loaded_docs = {}
    errors = []

    for path in file_paths:
        filename = os.path.basename(path)
        if not filename.lower().endswith(".pdf"):
            errors.append(f"{filename} (not a PDF)")
            continue

        try:
            reader = PdfReader(path)
            doc_text = []
            for page_num, page in enumerate(reader.pages, start=1):
                text = " ".join((page.extract_text() or "").split())
                if not text:
                    continue
                doc_text.append(text)

                # Chunking (500 chars, 100 overlap)
                start = 0
                while start < len(text):
                    end = start + 500
                    new_chunks.append({
                        "doc": filename,
                        "page": page_num,
                        "text": text[start:end]
                    })
                    if end >= len(text):
                        break
                    start += 400

            if doc_text:
                loaded_docs[filename] = " ".join(doc_text)
            else:
                errors.append(f"{filename} (no extractable text / scanned image)")
        except Exception as e:
            errors.append(f"{filename} (corrupted or unreadable: {e})")

    if not new_chunks:
        return f"❌ Failed to load any valid text. Errors: {', '.join(errors)}", gr.update(choices=[])

    knowledge_base["docs"] = loaded_docs
    knowledge_base["chunks"] = new_chunks
    knowledge_base["embeddings"] = embed_model.encode(
        [c["text"] for c in new_chunks], convert_to_tensor=True
    )

    status = f"✅ Loaded {len(loaded_docs)} document(s) ({len(new_chunks)} chunks)."
    if errors:
        status += f"\n⚠️ Skipped: {', '.join(errors)}"

    return status, gr.update(choices=list(loaded_docs.keys()), value=list(loaded_docs.keys())[0])


def answer_question(message, history):
    """RAG Q&A with source/page citations, refusal handling, and latency tracking."""
    start_time = time.time()

    if not message or not message.strip():
        return "Please enter a valid question."

    if knowledge_base["embeddings"] is None or not knowledge_base["chunks"]:
        return "⚠️ Please load at least one study document first."

    # Retrieve top 3 passages
    q_emb = embed_model.encode(message, convert_to_tensor=True)
    scores = util.cos_sim(q_emb, knowledge_base["embeddings"])[0]
    top_results = torch.topk(scores, k=min(3, len(knowledge_base["chunks"])))

    retrieved = []
    for score, idx in zip(top_results.values, top_results.indices):
        chunk = knowledge_base["chunks"][idx]
        retrieved.append({
            "doc": chunk["doc"],
            "page": chunk["page"],
            "score": round(score.item(), 4),
            "text": chunk["text"]
        })

    # Refuse unsupported questions
    if not retrieved or retrieved[0]["score"] < 0.30:
        latency = round(time.time() - start_time, 2)
        return f"I could not find this in the document.\n\n*(Response time: {latency}s)*"

    # Build grounded prompt
    context = "\n".join([f"[{r['doc']} - Page {r['page']}] {r['text']}" for r in retrieved])
    prompt = (
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say 'I could not find this in the document.'\n\n"
        f"Context:\n{context}\n\nQuestion: {message}\nAnswer:"
    )

    answer = generator(prompt)[0]["generated_text"].strip()
    sources = sorted(list(set(f"{r['doc']} (Page {r['page']})" for r in retrieved)))
    latency = round(time.time() - start_time, 2)

    return f"{answer}\n\n**Sources:** {', '.join(sources)}\n*(Response time: {latency}s)*"


def summarize_document(doc_name):
    """Generates a concise summary of the selected document."""
    if not doc_name or doc_name not in knowledge_base["docs"]:
        return "⚠️ Please select a valid loaded document."

    text = knowledge_base["docs"][doc_name][:2000]  # First ~2000 chars for fast local summary
    prompt = f"Summarize the following study material in 3-4 clear sentences:\n\n{text}\n\nSummary:"
    summary = generator(prompt)[0]["generated_text"].strip()
    return f"### Summary of `{doc_name}`\n{summary}"


def generate_practice_questions(doc_name):
    """Generates 5 practice questions from the selected document."""
    if not doc_name or doc_name not in knowledge_base["docs"]:
        return "⚠️ Please select a valid loaded document."

    text = knowledge_base["docs"][doc_name][:2000]
    questions = []
    # Generate 5 distinct questions by sampling different segments
    segment_size = max(300, len(text) // 5)
    for i in range(5):
        segment = text[i * segment_size : (i + 1) * segment_size]
        if not segment.strip():
            continue
        prompt = f"Generate one short study question based on this text:\n\n{segment}\n\nQuestion:"
        q = generator(prompt)[0]["generated_text"].strip()
        questions.append(f"{i + 1}. {q}")

    return f"### 5 Practice Questions for `{doc_name}`\n" + "\n".join(questions)


# --- Auto-load sample_docs/ if present ---
sample_dir = "sample_docs"
initial_files = []
if os.path.isdir(sample_dir):
    initial_files = [
        os.path.join(sample_dir, f)
        for f in os.listdir(sample_dir)
        if f.lower().endswith(".pdf")
    ]

# --- Gradio UI ---
with gr.Blocks(title="AI Study & Knowledge Assistant") as demo:
    gr.Markdown("# 📚 AI Study & Knowledge Assistant")
    gr.Markdown("Upload your course PDFs, ask questions with page citations, summarize notes, and generate practice questions.")

    with gr.Row():
        with gr.Column(scale=1):
            file_upload = gr.File(
                label="Upload Study PDFs (3+ recommended)",
                file_count="multiple",
                file_types=[".pdf"]
            )
            load_btn = gr.Button("Load Documents", variant="primary")
            status_box = gr.Textbox(label="Status", interactive=False, lines=3)

            gr.Markdown("### Document Tools")
            doc_selector = gr.Dropdown(label="Select Document", choices=[])
            sum_btn = gr.Button("Summarize Selected Document")
            quiz_btn = gr.Button("Generate 5 Practice Questions")
            tool_output = gr.Markdown()

        with gr.Column(scale=2):
            gr.ChatInterface(
                fn=answer_question,
                title="Chat with Your Notes",
                description="Ask any question about the loaded documents."
            )

    load_btn.click(process_pdfs, inputs=[file_upload], outputs=[status_box, doc_selector])
    sum_btn.click(summarize_document, inputs=[doc_selector], outputs=[tool_output])
    quiz_btn.click(generate_practice_questions, inputs=[doc_selector], outputs=[tool_output])

    if initial_files:
        demo.load(lambda: process_pdfs(initial_files), outputs=[status_box, doc_selector])

if __name__ == "__main__":
    demo.launch()