# The Review Explorer

A tool to search and explore Goodreads book reviews by topic and reader opinions.

## Corpus

- Source: [Goodreads book reviews (`dhmeltzer/goodreads_train`) on Hugging Face](https://huggingface.co/datasets/dhmeltzer/goodreads_train) (no license is mentioned on the dataset page)
- Size: 10,000 documents (random subsample of the 900,000 reviews, with a rating >= 1 and at least 50 words)
- Why I chose it: people describe plots, characters, and their impressions in many different ways, which is useful for comparing simple keyword search with semantic search later.

## Setup
Clone the repository and open the project folder:

    git clone https://github.com/annasugak/review-explorer.git
    cd review-explorer

Create a virtual environment and install the required packages:

    python3 -m venv nlp_venv
    source nlp_venv/bin/activate
    pip install -r requirements.txt

Download and filter the corpus locally (saves `data/reviews.csv`):

    python load_corpus.py

Run the baseline search:

    python baseline_search.py "your query"

Check the local LLM (requires Ollama and the qwen2.5:1.5b model):

    ollama pull qwen2.5:1.5b
    python llm_check.py

## Week 1 Progress

This week I set up a Git repository, a Python virtual environment, and a .gitignore file. I chose Goodreads book reviews from Hugging Face and kept a random sample of 10,000 reviews with a rating and at least 50 words (2,719,649 tokens, 271 tokens per review on average). I built a TF-IDF baseline search with cosine similarity and ran a local LLM (qwen2.5:1.5b) from Python with Ollama; my good and bad queries and the time capsule question are in notes/week_1.md. During the work, I moved my project folder to make it easier to organise, and then I got "ModuleNotFoundError: No module named 'sklearn'", because the virtual environment still pointed to the old folder. I fixed it by creating a new virtual environment inside the project folder.
