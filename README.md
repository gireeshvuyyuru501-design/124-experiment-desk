# 124 · Experiment Desk

Ranks experiment variants by the lower bound of a 95% Wilson interval for conversion. This accounts for sample size when comparing observed rates.

**Author** [Girish Vuyyuru](https://github.com/gireeshvuyyuru501-design) · [GitHub repository](https://github.com/gireeshvuyyuru501-design/124-experiment-desk) · [MIT license](LICENSE)

## Tools and verification

- Python 3.10+ and its standard HTTP server for local analysis
- HTML, CSS and JavaScript for the browser interface
- Python unittest and Playwright for automated checks
- Optional Ollama summaries with `qwen2.5:3b`. Verification used a mock. The ranking runs independently of Ollama.

## Screenshots

| [Sample input](example.json) | [Second scenario](scenario.json) |
| --- | --- |
| [![124 · Experiment Desk sample results](demo.png)](demo.png) | [![124 · Experiment Desk results after changing inputs](scenario.png)](scenario.png) |

## Business problem
Product analysts need a sample-size-aware comparison of experiment variants rather than ranking by observed rate alone.

## Solution
The app computes Wilson lower bounds and ranks variants that are most defensible under uncertainty.

## Architecture
Browser interface → local Python HTTP handler → Experiment Desk engine → ranked JSON response.

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Guided tour** at 71.12 on a 0–100 scale (Lower bound). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Ranks conversion rates by the lower endpoint of a 95% Wilson score interval. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
Intervals are per arm. Ranking does not establish statistical significance or causality. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.
