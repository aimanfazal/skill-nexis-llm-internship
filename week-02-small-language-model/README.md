# Week 2: Small Language Models

Week 2 explores how small language models learn patterns in text, from character-level tokenization and vocabulary construction to training and generating text.

## Topics

- Character-level tokenization and vocabulary creation
- Encoding characters into integers and decoding them back into text
- Training and validation splits
- A bigram language model for next-character prediction
- Character-level text generation with a GRU

## Week 2 Materials

- [Assignment 2: Language Model Training](assignment-02-language-model-training/assignment_02_language_model.ipynb)
- [Mini Project 2: Character-Level Text Generator](mini-project-02-char-text-generator/char_text_generator.ipynb)

The assignment uses `tiny_shakespeare.txt`; the mini-project uses `names.txt` and saves the trained model as `char_generator.pt`. These files are located alongside their respective notebooks.

## Run the Notebooks

From the repository root, install the dependencies if you have not already:

```bash
pip install -r requirements.txt
```

Launch Jupyter from each notebook's folder so the notebook can find its data files and save its model in the expected location:

```bash
cd week-02-small-language-model/assignment-02-language-model-training
jupyter notebook assignment_02_language_model.ipynb
```

In another terminal, launch the character text generator:

```bash
cd week-02-small-language-model/mini-project-02-char-text-generator
jupyter notebook char_text_generator.ipynb
```

Run the cells in order. If a data file is absent, its notebook downloads the dataset when run; this requires an internet connection.
