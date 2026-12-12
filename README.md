# Personal Context Platform PoC

A local, synthetic-data proof of concept for an AI platform context layer. The project evaluates two paths: a small custom context service intended for a later Mumbai deployment, and AWS's open-source Context Ontology Accelerator. This project is independently named and is not affiliated with a third party.

## What works now

- An ontology defines three types and two permitted relationships.
- A synthetic knowledge graph describes two providers and two services.
- A local API returns a matching service, its provider, and a citation.
- Validation rejects invalid ontology relationships and references.
- Automated tests cover retrieval, missing data, validation, and the API.

This is a deterministic prototype. It does not call an AI model, implement production authentication, or run the accelerator. It is not a production or clinical system.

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

An AI model, workflow, registry, application identity, and persistent audit are future components, not yet implemented. `lambda_handler.py` provides an IAM-authorized Lambda invocation adapter; it does not expose a URL.

See [evaluation/approaches.md](evaluation/approaches.md) for the two-path comparison and [evaluation/aws-readiness.md](evaluation/aws-readiness.md) for the checks before using AWS. The project has a $100 total PoC budget. A deployed Lambda and its logs can incur AWS charges.

## AWS deployment

`infra/build_template.py` generates a CloudFormation template containing a Lambda function, execution role and seven-day log group. The function is invoked through IAM and has no public endpoint. It uses the account's shared Lambda concurrency quota because the initial reservation could not be created with the current account quota. The function has no individual concurrency cap; this is a known cost and availability risk.

Build the template with `python infra/build_template.py`. Verify the account, region, quotas, security controls and cost before deployment. Use `aws lambda invoke` with a JSON event such as `{"service":"wellness consultation"}` to test it. Budget alerts and durable audit logging must be set up separately; alerts are not a hard spending cap.

The GitHub Actions workflow at `.github/workflows/test.yml` runs the local tests when this directory is used as the root of a GitHub repository. It does not deploy to AWS or require credentials.

An optional `answer` mode is being prepared locally. It sends only retrieved synthetic facts to an approved Bedrock model, limits output to 128 tokens and returns source records separately. It is not yet deployed or verified against a live model. Model-generated text can be wrong and must not be used as clinical advice. The selected Asia-Pacific inference profile can process prompts outside the source region.
