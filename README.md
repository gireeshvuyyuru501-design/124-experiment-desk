# 124 · Experiment Desk

Which variant has the strongest lower bound? A local decision-support prototype for Product analytics by Girish Vuyyuru.

## Business problem
Product analysts need a sample-size-aware comparison of experiment variants rather than ranking by observed rate alone.

## Solution
The app computes Wilson lower bounds and ranks variants that are most defensible under uncertainty.

## Architecture
Browser interface → local Python HTTP handler → Experiment Desk engine → ranked JSON response.

## Technology stack
Python 3.10+, standard-library HTTP server, HTML/CSS/JavaScript, Playwright for browser verification.

![Live sample run](demo.png)

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Guided tour** at 71.12 on a 0–100 scale (Lower bound). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Ranks conversion rates by the lower endpoint of a 95% Wilson score interval. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
Intervals are per arm. Ranking does not establish statistical significance or causality. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

MIT · Girish Vuyyuru

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.

![Changed inputs and results](scenario.png)
