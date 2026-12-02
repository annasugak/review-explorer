# The Review Explorer

A tool to search and explore Goodreads book reviews by topic and reader opinions.

## Corpus
- Source: [Goodreads book reviews (`dhmeltzer/goodreads_train`) on Hugging Face](https://huggingface.co/datasets/dhmeltzer/goodreads_train) (no license is mentioned on the dataset card)
- Size: 10,000 documents (filtered subsample from 900,000 reviews with a rating >= 1 and at least 50 words)
- Why I chose it: People describe books, plots, and emotions using everyday language and many synonyms, which makes reviews great for comparing basic keyword search with semantic search later.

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

## Week 1 Progress
Set up the Git repository, Python virtual environment, and data loading script to save 10,000 Goodreads reviews locally.
