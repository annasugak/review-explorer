# Week 1 notes

## Good query

Query: "slow pacing"

1. (score 0.240) [Rating: 4/5] I really liked this book and thought it was a fitting conclusion to the trilogy. However, this book suffered from pacing problems...
2. (score 0.204) [Rating: 4/5] I vacillated between loving this book and being annoyed with it at times due to it's pacing...
3. (score 0.199) [Rating: 3/5] This was another free ebook I found through Book Bub, so my expectations were low going into it...
4. (score 0.183) [Rating: 2/5] One of the problems that I had with this book is that it went back and forth too much...
5. (score 0.170) [Rating: 2/5] I think this is a book for people who read the previous books. I got about 30% into this book and find it so boring...

Why it is good: most of the top results really talk about the pacing of the book.

## Bad query

Query: "boring ending"

1. (score 0.291) [Rating: 4/5] This book spoke volumes to me for so many reasons that would be boring to anyone not well acquainted with me...
2. (score 0.254) [Rating: 2/5] It's a formally inventive book about a loosely connected network of people...
3. (score 0.243) [Rating: 2/5] I really didn't enjoy this volume. It was boring...
4. (score 0.215) [Rating: 2/5] I RECEIVED AN ADVANCED COPY OF THIS BOOK FROM THE PUBBLISHER VIA GOODREADS FIRST READS...
5. (score 0.210) [Rating: 2/5] I like paranormal romances, even when they are cheesy and crap...

Why it is bad: TF-IDF only matches words, not meaning. The first result is a positive review: the word "boring" is used in another context, and it is not about the ending. A review that says "disappointing conclusion" or "dull last chapters" would not be found, because it does not contain the words "boring" or "ending".

## Time capsule

Question: What do Goodreads readers most often complain about in fantasy book reviews?

Answer (qwen2.5:1.5b):
Goodreads is a social reading platform where users can share their thoughts and opinions on books, including fantasy genres. Readers often use various categories to rate and comment on books, from "books for the whole family" to "books for adults," and from "romance" to "fantasy" and "science fiction." In terms of fantasy books, readers tend to focus on certain aspects, such as the plot, the characters, the writing, and the overall world-building. However, the specific complaints can vary based on the book or the reviewer's personal preferences. For example, some readers may be upset with the story's pacing, the character development, or the plot twists. Others may be disappointed with the book's writing style, its world-building, or the author's ability to create a unique world.

Comment: the answer is very general. It lists possible problems but gives no examples or evidence from real reviews. In Week 5, RAG will answer the same question using my corpus.
