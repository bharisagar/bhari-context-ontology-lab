# Personal Context Platform PoC

A local, synthetic-data proof of concept for an AI platform context layer. The project evaluates two paths: a small custom context service intended for a later Mumbai deployment, and AWS's open-source Context Ontology Accelerator. This project is independently named and is not affiliated with a third party.

## What works now

- An ontology defines three types and two permitted relationships.
- A synthetic knowledge graph describes two providers and two services.
- A local API returns a matching service, its provider, and a citation.
- Validation rejects invalid ontology relationships and references.
- Automated tests cover retrieval, missing data, validation, and the API.

This is a deterministic local prototype. It does not call an AI model, deploy AWS resources, implement production authentication, or run the accelerator. It is not a production or clinical system.

## Run locally

Requires Python 3.10 or newer; no external packages are needed.

```powershell
cd context-platform-poc
python -m unittest discover -s tests -v
python app.py
```

In another PowerShell window:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/context -ContentType 'application/json' -Body '{"service":"wellness consultation"}'
```

Press Ctrl+C to stop the server. It binds to the local machine only. The local API has no authentication and must not be exposed publicly or used with real personal data.

## How it maps to the architecture

```text
Question / application
       |
       v
Context API -> validated ontology -> synthetic knowledge graph
       |                                  |
       +---- response + citation <--------+
```

An AI model, workflow, registry, identity, persistent audit, and AWS deployment are future components, not yet implemented.

See [evaluation/approaches.md](evaluation/approaches.md) for the two-path comparison and [evaluation/aws-readiness.md](evaluation/aws-readiness.md) for the checks before using AWS. The project has a $100 total PoC budget; no cloud resources are created by this project.

The GitHub Actions workflow at `.github/workflows/test.yml` runs the local tests when this directory is used as the root of a GitHub repository. It does not deploy to AWS or require credentials.
