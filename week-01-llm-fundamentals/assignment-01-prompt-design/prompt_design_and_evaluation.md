# Prompt Design and Evaluation

## 1. Core LLM Concepts

### Tokens

Large language models (LLMs) do not process text character by character or word by word. Instead, they split it into smaller units called **tokens**. Depending on the tokenizer (such as Byte-Pair Encoding), a token may be a common word, a subword, a character, or punctuation. For example, `"unbelievable"` might be split into `["un", "believ", "able"]`.

In English, one token is roughly three-quarters of a word, or about four characters. Tokens are the basic units LLMs process: input text is converted into token IDs, output is generated one token at a time, and API pricing is often measured per token.

### Context Windows

The **context window** is the maximum number of tokens an LLM can consider at once. It includes the input (such as system instructions, conversation history, and uploaded documents) and the generated output. It is useful to think of this as the model's short-term memory limit.

If a conversation or document exceeds the context window, the model may truncate older tokens or fail to process the request. A larger context window can accommodate more material, such as an entire codebase or a long PDF, but the model's attention may still degrade when important information is buried in a very large prompt.

### Inference

**Inference** is the process of using a trained LLM to generate a response. Unlike training, which updates model weights using data, inference uses fixed weights.

During inference, the model processes the input tokens through its neural network (typically a Transformer) and calculates probabilities over its vocabulary. It then predicts tokens sequentially until it reaches a stopping condition. Decoding settings such as **temperature** and **top-p** affect how the next token is selected.

### Hallucinations

A **hallucination** occurs when an LLM produces information that sounds fluent and plausible but is incorrect, fabricated, or unsupported by the input. LLMs predict likely text rather than look up verified facts, so they may invent citations, fabricate API parameters, or misquote statistics.

Hallucinations can be reduced, but not eliminated, by constraining the requested output, grounding answers in external information through Retrieval-Augmented Generation (RAG), and lowering the temperature.

## 2. Prompt Templates

The following templates cover common tasks. Replace the placeholders, such as `{input_text}`, with the relevant content.

### Summarization

```text
Summarize the text provided below into 3 concise bullet points.
- Focus only on the main findings and final outcomes.
- Do not include personal opinions or information not present in the text.
- Keep the total summary under 60 words.

Text:
"""
{input_text}
"""
```

### Entity Extraction

```text
Extract the following entities from the text below:
1. Person Names
2. Organization Names
3. Dates
4. Monetary Amounts

Return the result strictly as a valid JSON object with keys: "people", "organizations", "dates", and "amounts". If a category has no matches, return an empty list [].

Text:
"""
{input_text}
"""
```

### Classification

```text
Classify the customer support message below into exactly one of the following categories:
- Billing
- Technical Issue
- Account Access
- General Inquiry

Respond with ONLY the category name and nothing else.

Message:
"""
{input_text}
"""
```

### Question Answering

```text
Answer the user's question using ONLY the provided context.
- If the answer is not explicitly stated in the context, respond with: "I cannot answer this based on the provided text."
- Keep the answer to 1–2 sentences.

Context:
"""
{context_text}
"""

Question: {user_question}
```

## 3. Basic and Improved Prompts

| # | Task | Basic Prompt | Improved Prompt | Why It Works Better |
| --- | --- | --- | --- | --- |
| 1 | Summarization | `Summarize this article.` | `Summarize the text below into 3 bullet points under 50 words total. Focus only on key outcomes. Text: """{text}"""` | Adds a strict length cap, bullet format, and content focus. |
| 2 | Entity Extraction | `Find the names and dates in this text.` | `Extract all person names and dates from the text below. Return ONLY valid JSON with keys "names" and "dates". Text: """{text}"""` | Enforces a machine-readable JSON schema and prevents conversational filler. |
| 3 | Classification | `What is the sentiment of this review?` | `Classify the review below as exactly ONE of: Positive, Negative, or Neutral. Output only the label. Review: """{text}"""` | Constrains the label space and stops the model from writing full-sentence explanations. |
| 4 | Question Answering | `Answer this question: {question}` | `Answer the question using ONLY the provided context. If the answer is not present, say "Not found in context." Context: """{context}""" Question: {question}` | Prevents hallucinations by grounding the answer in the provided text. |
| 5 | Code Generation | `Write a Python function to sort a list.` | `Write a Python 3 function using type hints that sorts a list of dictionaries by a given key. Include a docstring and handle missing keys gracefully.` | Specifies the language version, input types, edge-case handling, and documentation. |
| 6 | Explanation | `Explain transformers.` | `Explain the Transformer architecture to a 2nd-year CS student in under 150 words using a simple analogy. Avoid heavy math notation.` | Sets the target audience, length limit, and style. |
| 7 | Email Rewriting | `Make this email better.` | `Rewrite the email below to be polite, concise, and professional, keeping it under 80 words. Preserve all dates and action items. Email: """{text}"""` | Defines tone and word count while preserving critical facts. |
| 8 | Data Formatting | `Turn this into a table.` | `Convert the comma-separated data below into a Markdown table with columns: Name, Role, and Department. Sort alphabetically by Name. Data: """{text}"""` | Specifies the output format, column headers, and sort order. |
| 9 | Reasoning / Math | `Solve this word problem: {problem}` | `Solve the word problem below. Show your step-by-step reasoning first, then state the final numerical answer on a new line prefixed with "Final Answer:". Problem: """{problem}"""` | Requests an explanation before the final answer. |
| 10 | Few-Shot Style Matching | `Write a product tagline for a smart water bottle.` | `Write 1 tagline (under 8 words) for a smart water bottle matching this style: Example 1: "Hydration, automated." Example 2: "Drink smarter, live better."` | Uses examples and a word limit to guide tone and rhythm. |

## 4. Correctness and Instruction-Following Errors

The log below records observed failures with basic prompts and how the improved prompts addressed them.

| Example # | Task | Error Type | Observed Failure (Basic Prompt) | Resolution (Improved Prompt) |
| --- | --- | --- | --- | --- |
| 1 | Summarization | Instruction-following | Output was 140 words in a single dense paragraph instead of a short summary. | Requiring "3 bullet points under 50 words" kept the output to 42 words. |
| 2 | Entity Extraction | Instruction-following | The model added a conversational intro/outro ("Here are the names...") and missed a date format. | Specifying "Return ONLY valid JSON" eliminated filler and standardized the output. |
| 3 | Classification | Instruction-following | The model returned a full sentence ("The sentiment of this review is mostly positive...") instead of a single label. | Adding "Output only the label" produced exact `Positive`, `Negative`, or `Neutral` labels. |
| 4 | Question Answering | Correctness (hallucination) | When the answer was not in the text, the model guessed using outside knowledge. | Adding the fallback instruction ("Not found in context") eliminated fabricated answers. |
| 5 | Code Generation | Correctness | Generated code crashed with a `KeyError` when a dictionary in the list was missing the sort key. | Explicitly requiring `.get()` or other missing-key handling fixed the runtime error. |
| 8 | Data Formatting | Instruction-following | Output used an ASCII/bulleted list instead of a Markdown table and was not sorted. | Naming the exact column headers and sort order produced a valid, sorted table. |
| 9 | Reasoning / Math | Correctness | The model jumped straight to an incorrect arithmetic result on a multi-step word problem. | Requiring step-by-step reasoning before "Final Answer:" fixed the calculation. |

## 5. Prompting, RAG, and Fine-Tuning

| Approach | How It Works | Best Used For | Key Limitations |
| --- | --- | --- | --- |
| **Prompting** | Guides a pre-trained model at inference time with instructions, constraints, and few-shot examples, without changing its weights. | Formatting, tone control, classification, summarization, and general reasoning tasks. | Limited by the context window; cannot permanently teach the model new private facts. |
| **RAG (Retrieval-Augmented Generation)** | Searches an external knowledge base (such as a vector database or PDFs) at query time and adds relevant content to the prompt as context. | Up-to-date information, private or company documents, and reducing hallucinations with citations. | Depends on retrieval quality; answers suffer if the search misses the right document. |
| **Fine-Tuning** | Continues training a model on a curated dataset to update its weights and specialize its behavior. | Consistent output style, domain-specific jargon, or specialized task patterns at scale. | Expensive, requires clean labeled data, and still needs RAG for fast-changing facts. |

> **Rule of thumb:** Start with **prompting** because it is usually the fastest and least expensive option. Add **RAG** when the model needs external or up-to-date facts. Use **fine-tuning** when prompting and RAG cannot reliably achieve the required style or domain behavior.
