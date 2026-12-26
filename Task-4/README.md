# AWS EC2 Inventory & Cost Estimation Automation

## Project Overview

This project automates AWS EC2 instance inventory collection and
provides an estimated compute cost summary using Python and Boto3.

The script identifies running EC2 instances, filters them using
AWS resource tags, calculates illustrative hourly and monthly
compute costs, and exports the inventory into a CSV report.

## Objectives

- Automate EC2 instance discovery.
- Identify running compute resources.
- Filter instances using Environment tags.
- Estimate hourly and monthly compute costs.
- Generate structured CSV inventory reports.
- Support basic AWS cost optimization activities.

## Technology Stack

- Python 3.12
- AWS CLI v2
- AWS SDK for Python (Boto3)
- Amazon EC2
- AWS STS
- Linux / Ubuntu WSL
- Git and GitHub

## Project Structure

```text
Task-05-Python-Boto3-Automation/
│
├── ec2_cost_report.py
├── ec2_inventory_report.csv
├── README.md
└── screenshots/
```

## Architecture & Workflow

1. Authenticate with AWS using the configured CLI login session.
2. Establish a Boto3 connection with the AWS EC2 service.
3. Retrieve instances in the configured AWS region.
4. Identify instances in the running state.
5. Filter resources using Environment=Dev.
6. Calculate estimated hourly and monthly compute costs.
7. Export the inventory into a CSV file.
8. Display a cost summary in the terminal.

## Configuration

The following parameters can be modified in the Python script:

| Parameter | Value |
|---|---|
| AWS Region | ap-south-1 |
| Tag Key | Environment |
| Tag Value | Dev |
| Monthly Hours | 730 |
| Output Format | CSV |

## Prerequisites

- Python 3.12+
- AWS CLI v2
- Boto3
- Authenticated AWS CLI session
- Appropriate read-only EC2 permissions

## Installation

Install Boto3:

```bash
python3 -m pip install boto3
```

Verify AWS authentication:

```bash
aws sts get-caller-identity
```

## Execution

Run the automation:

```bash
python3 ec2_cost_report.py
```

Verify the generated report:

```bash
cat ec2_inventory_report.csv
```

## Sample Execution Result

The automation was executed successfully against the
Mumbai AWS region (ap-south-1).

Running EC2 Instances: 0

Matching Instances: 0

Estimated Hourly Cost: $0.0000

Estimated Monthly Cost: $0.00

CSV report generated successfully.

## Cost Estimation Methodology

Monthly estimated compute cost is calculated using:

Monthly Cost = Hourly Rate × 730 Hours

The configured instance rates are illustrative reference values.
They are not live AWS pricing quotations.

Actual costs may vary depending on instance family, operating
system, tenancy, pricing model, region, discounts, storage,
data transfer and applicable taxes.

## Security Considerations

- AWS credentials are not hardcoded.
- AWS CLI authentication is used.
- No access keys or secret keys are stored in this repository.
- The script performs read-only EC2 inventory operations.
- No EC2 resources are launched or modified.

## Limitations

- Only running EC2 instances are inventoried.
- Only instances matching the configured tag are included.
- Instance pricing is limited to configured reference rates.
- Additional AWS infrastructure costs are not included.

## Future Enhancements

- Integrate AWS Pricing API for regional price lookups.
- Support multiple AWS regions.
- Add configurable tag filters.
- Generate JSON and HTML reports.
- Add automated cost alerts.

## Conclusion

This project demonstrates practical AWS automation using
Python and Boto3. It provides visibility into running compute
resources and supports basic cloud cost monitoring and
optimization.

---

**Developed as part of the WeIntern DevOps Internship.**
