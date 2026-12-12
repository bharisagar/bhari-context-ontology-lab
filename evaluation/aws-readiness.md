# AWS readiness

Preferred application region: Mumbai (`ap-south-1`). The accelerator's regional compatibility remains unverified; its deployment guide notes that some edge resources involve `us-east-1` and that only `us-east-1` has been tested. Confirm all data and processing locations before any cloud work.

Before implementation in AWS:

1. Review IAM, CloudTrail, account activity and billing for unexpected use.
2. Establish access through a short-lived credential method and verify the account identity without printing secrets.
3. Confirm the chosen PoC approach, expected runtime, region, model and maximum total spend.
4. Create a cost estimate, budget notifications, a resource inventory and cleanup plan. Notifications are not a hard spending cap.
5. Verify service and model availability, quotas, permissions, and whether inference leaves the region.
6. Use synthetic data only. Do not create cloud resources until the design and estimated cost are reviewed.

The project includes a small CloudFormation-generated Lambda deployment. AWS authentication and budget notifications are managed outside the repository. The full accelerator is not deployed.
