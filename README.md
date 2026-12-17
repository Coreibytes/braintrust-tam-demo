# Bringing an enterprise onto Braintrust

**Portfolio demo by Habib Ferdous, December 2026.** Built for a Technical Account Manager role: what I would do with a book of enterprise accounts. It puts evals and tracing into a customer's release process, reads production traces for risk, and makes the case to engineers, executives and security.

**See it:** https://coreibytes.github.io/braintrust-tam-demo/ (five tabs: posting map, release gate, book of accounts, production patterns, enterprise pitch with a business case).

**Read it:** [docs/TAM_ONBOARDING.md](docs/TAM_ONBOARDING.md), a 30/60/90 onboarding plan with stakeholders, discovery questions, account-health signals and risks.

## What is real and what is not
- Real: the eval on Braintrust's Python SDK (39 cases, ten scorers with failure reasons), the trace exporter, PII masking, dataset sync, production-logging helpers, the CI gate with a regression baseline, and the planted regressions on the page (real observations, changed and re-scored).
- Synthetic: the six customer accounts and the production week, labelled as such on the page. The account health rules are real code with tests.
- Run for real (17 December 2026) against a Braintrust project: dataset sync, the experiment with all scorers and traces, and production logging with feedback. Screenshots are on the page.
- Not yet run: the PR comment from Braintrust's GitHub Action (needs the key stored as a repository secret).

## The agent
The agent under test is [Coreibytes/support-agent-evals](https://github.com/Coreibytes/support-agent-evals): a governed support agent (policy engine, RBAC, PII handling, audit, routing, 39 gated evals) with no third-party dependencies. This repo uses it as an engine at a pinned commit, so nothing Braintrust-specific is in the agent's repo.

## Run it
```
pip install -r requirements-braintrust.txt
make engine     # clone the agent at the pinned commit
make check      # lint, tests, eval with gates, and the page data matches the run
make eval       # offline eval + gates (logs to Braintrust when BRAINTRUST_API_KEY is set)
make dataset    # preview the dataset upsert
bt eval braintrust_demo/eval_northlight.py
```
