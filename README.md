# SauceDemo · Python test automation

[![Tests](https://github.com/LiviuBelibou/qa-automation-saucedemo/actions/workflows/tests.yml/badge.svg)](https://github.com/LiviuBelibou/qa-automation-saucedemo/actions/workflows/tests.yml)

I use Selenium and Playwright to check the same shopping journey from two browser automation frameworks. Independent API checks exercise ReqRes responses and JSON schemas.

[Read the test strategy](TEST_STRATEGY.md) · [Browse tests](tests) · [Inspect CI runs](https://github.com/LiviuBelibou/qa-automation-saucedemo/actions)

## What I test

| Risk | Evidence |
| --- | --- |
| A shopper can sign in but cannot complete checkout | Selenium page objects, explicit waits and checkout assertions |
| A browser timing issue hides a regression | Selected Playwright flows, automatic waits and failure traces |
| An API returns the right status with the wrong body | Parameterised requests and JSON schema validation |
| An external site makes checkout checks unreliable | Separate external navigation marker, excluded from core CI |

The combined smoke test checks two independent systems. It does not claim that a SauceDemo purchase creates a ReqRes record.

## Run locally

Use Python 3.11 and Chrome. From the project directory on macOS or Linux, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
HEADLESS=true pytest -m "selenium and not external"
```

The browser tests use the public SauceDemo practice account by default. To run the full suite, provide a valid REQRES_API_KEY through your local environment. Keep credentials out of Git.

```sh
mkdir -p reports
HEADLESS=true pytest -m "not external" --html=reports/report.html --self-contained-html
```

## Investigate a failure

Check the failed assertion and test data first. Use the screenshot or Playwright trace to distinguish a product problem from a wait, selector or environment issue. Compare with the corresponding flow in the other framework before drawing conclusions. CI uploads HTML and JUnit results with available failure evidence under **qa-test-evidence**.
