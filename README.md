# The Review Explorer

A tool to search and explore Goodreads book reviews by topic and reader opinions.

## Corpus

The dataset comes from [Goodreads book reviews (`dhmeltzer/goodreads_train`) on Hugging Face](https://huggingface.co/datasets/dhmeltzer/goodreads_train) (no license is mentioned on the dataset page). From the 900,000 available reviews, I selected 10,000 English reviews that have a rating (`rating >= 1`) and at least 50 words. I chose book reviews because people describe plots, characters, and their impressions in many different ways, which is useful for comparing simple keyword search with semantic search later.

## Setup

Clone the repository and open the folder:

    git clone https://github.com/annasugak/review-explorer.git
    cd review-explorer

Create a virtual environment and install the dependencies:

    python3 -m venv nlp_venv
    source nlp_venv/bin/activate
    pip install -r requirements.txt

Download and filter the corpus into `data/reviews.csv`:

    python load_corpus.py

## Week 1 Progress

Set up the Git repository, Python virtual environment, and data loading script to save 10,000 Goodreads reviews locally.
