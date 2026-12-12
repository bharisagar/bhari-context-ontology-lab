# Evaluate the two context approaches

## Decision to make

Choose a context implementation for an India-focused platform after comparing a custom context layer with the AWS open-source Context Ontology Accelerator. Managed AWS Context is a separate service and is not being treated as the accelerator.

| Criterion | Custom context layer | Context Ontology Accelerator |
| --- | --- | --- |
| Current status | Minimal local prototype implemented | Not deployed or validated in this project |
| Ontology | Small local JSON model; not OWL/RDF | Review the accelerator's ontology and graph features against requirements |
| Retrieval | Exact service-name lookup with a sample source | Validate supported discovery, retrieval and citations hands-on |
| Mumbai | Local prototype is region-independent; cloud design not yet built | Check every dependency, model, region, AZ and account quota; AWS documentation says only us-east-1 was tested |
| Privacy | No external processing in the local prototype | Verify deployment, metadata and model-processing geography before using sensitive information |
| Cost | No AWS spend for local prototype; cloud cost not estimated | Default stack can incur substantial idle charges; obtain region-specific estimate |
| Operations | Team owns development, security and operations | Team owns deployment, upgrades and operation of the open-source stack |

## Common evaluation scenario

1. Load the same synthetic service and provider sample.
2. Define and validate Provider, Service and offers relationships.
3. Answer which provider offers a specified service, with an identifiable source.
4. Check behavior for missing data and invalid relationships.
5. Evaluate identity, audit, updates, deletion, monitoring, cost and failure behavior.
6. Record setup time, actual resource usage and limitations.

The current local prototype only completes items 1–4 in a basic form. It has no production identity, persistence, audit or high availability. The accelerator remains untested; do not treat its described capabilities as verified results.

## Cost and approval gate

The entire PoC has a $100 AWS budget. Before provisioning either approach: inventory services, confirm regional pricing and planned lifetime, include tax and a reserve, and obtain an explicit deployment decision. Alerts do not enforce a hard cap. The full accelerator is not recommended under this limit without an evidence-based short-run estimate and cleanup plan.

AWS reference: https://github.com/aws/context-ontology-accelerator/blob/main/external-docs/content/deploying.md
