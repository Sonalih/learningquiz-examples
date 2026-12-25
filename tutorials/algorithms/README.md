# Algorithms in Java and Python

Extra algorithms to go with the [data structures](../data-structures) lessons: search, from binary search to the ranking and vector search behind RAG, and the small algorithms behind prompt engineering. Every example is in both languages, and both print exactly the same output.

Java: JDK 17 or newer (`java File.java`). Python: 3.10 or newer, standard library only (`python example.py`). No AI model or API key is needed.

## Search

| Example | What it shows |
|---|---|
| [Linear and binary search](search/01-linear-and-binary-search) | Looks for prices in 20,000 sorted prices, counting the steps: up to 20,000 for linear search, at most 15 for binary search. |
| [Text search: naive vs KMP](search/02-text-search-kmp) | Finds a pattern in 1,000 characters of text. |
| [Fuzzy search: edit distance](search/03-fuzzy-search-edit-distance) | "Did you mean...?" for typed dish names, with Levenshtein edit distance (dynamic programming), matched against whole names and single words, allowing about one typo per 3 letters. |
| [Ranked search: inverted index and BM25](search/04-ranked-search-bm25) | How search engines rank results: an inverted index of the words in 4 help pages, scored with BM25. |
| [Vector search: cosine similarity](search/05-vector-search-cosine) | What a vector database does for RAG: the nearest dishes to a query vector by cosine similarity, keeping the top k with a heap. |
| [Path search: A*](search/06-path-search-a-star) | The shortest route across a city grid. |

## Prompt engineering

| Example | What it shows |
|---|---|
| [Prompt templates and few-shot examples](prompt-engineering/01-templates-and-few-shot) | Builds a classification prompt from a template, with 0 and with 3 examples. |
| [Fitting a chat into a token budget](prompt-engineering/02-token-budget) | Keeps the system prompt and the newest messages that fit in 60 tokens; the oldest message is dropped. |
| [Building a RAG prompt](prompt-engineering/03-rag-prompt) | Retrieves the matching handbook passage and builds a prompt that must answer only from it, cite it, or say "I don't know". |
| [Validating model output and retrying](prompt-engineering/04-validate-and-retry) | Extracts the JSON from a model reply, checks the fields, and retries with the error. |
