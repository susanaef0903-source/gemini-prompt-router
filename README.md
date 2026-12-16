# Gemini Prompt Router

**Susana Fernandez Rivera · Google Cloud workshop · December 2026**

Could I change which model handles a question without changing the question or redeploying the gateway?

I tested a Python router that asks the Gemini Decisions API to estimate whether a fast model can handle a developer prompt. If the score meets a chosen threshold, the router selects the fast model. Otherwise it selects the reasoning model. Google Cloud API Gateway maps those choices to Gemini 3.5 Flash Lite and Gemini 4 Neon.

## The most useful test

The same SQL question received a fast score of **50.72%** in both runs. A 30% threshold selected Flash Lite. Raising it to 85% selected Neon. Open **demo.html** and move the threshold to see where the choice changes.

| Recorded request | Fast score | Threshold | Route | Decision time | Generation time |
| :--- | ---: | ---: | :--- | ---: | ---: |
| Python syntax | 99.60% | 70% | Fast | 1,147 ms | 1,110 ms |
| Distributed ledger | 14.48% | 70% | Reasoning | 297 ms | 7,185 ms |
| SQL optimization | 50.72% | 30% | Fast | 295 ms | 3,019 ms |
| Same SQL prompt | 50.72% | 85% | Reasoning | 1,034 ms | 24,696 ms |

Both authenticated gateway routes returned HTTP 200. A request without the key returned HTTP 401. The original FastAPI interface also returned HTTP 200.

## Limits of the evidence

These are four observations. Both SQL answers were truncated. The higher threshold trial called the router function directly with a smaller generation budget after rate limiting. The model selection changed as expected. These trials do not establish cost savings, answer quality or a general speed difference.

## Run locally

Open **demo.html** for an interactive simulation using saved probabilities. Python 3.11 or newer can replay the four decisions with `python router.py`. Run `python -m unittest -v` to check the boundary, invalid inputs and the recorded switch. Neither command requires a key or network access.

## Optional live mode

The original workshop infrastructure was removed. This portfolio edition extracts the routing logic into a command line client. The original FastAPI server and deployment scripts are not required for offline use.

1. For live testing, use a private Python environment and run `python -m pip install -r requirements.txt`. Versions reflect the workshop environment.
2. Review `openapi.template.yaml` and replace `PROJECT_ID` with your own project identifier before configuring a compatible gateway. Verify current model availability, permissions and billing. Live calls can incur charges.
3. Provide `GEMINI_API_KEY`, `GATEWAY_API_KEY` and `GATEWAY_URL` securely in your environment. The gateway URL is the HTTPS origin without a path.
4. Run `python router.py --live "Explain Python lists" --threshold 0.70`. Live mode sends the prompt to Google. The revised client has been tested offline only.

Based on the [Google model routing codelab](https://codelabs.developers.google.com/routing-models-api-gateway-decisions-api). Built in Cloud Shell with AI assistance.
