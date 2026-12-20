# 118 · Clause Finder

Uses BM25 to rank contract clauses against a buyer’s question. The score shows how each passage compares with the strongest match.

**Author** [Girish Vuyyuru](https://github.com/gireeshvuyyuru501-design) · [GitHub repository](https://github.com/gireeshvuyyuru501-design/118-clause-finder) · [MIT license](LICENSE)

## Tools and verification

- Python 3.10+ and its standard HTTP server for local analysis
- HTML, CSS and JavaScript for the browser interface
- Python unittest and Playwright for automated checks
- Optional Ollama summaries with `qwen2.5:3b`. Verification used a mock. The ranking runs independently of Ollama.

## Screenshots

| [Sample input](example.json) | [Second scenario](scenario.json) |
| --- | --- |
| [![118 · Clause Finder sample results](demo.png)](demo.png) | [![118 · Clause Finder results after changing inputs](scenario.png)](scenario.png) |

## Business problem
Contract reviewers need to locate the most relevant clause for a buyer question without pretending a search result is legal advice.

## Solution
The app ranks the included contract sections and returns the strongest textual matches with reviewable scores.

## Architecture
Browser interface → local Python HTTP handler → Clause Finder engine → ranked JSON response.

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Section 4** at 100 on a 0–100 scale (Relative relevance). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
BM25 ranking with k1=1.5 and b=0.75, scaled to the strongest hit. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
Lexical matching misses synonyms. Relative scores are not probabilities or legal advice. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.
