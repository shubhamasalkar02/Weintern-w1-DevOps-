#!/usr/bin/env python3

"""
AWS EC2 Cost Estimation & Inventory Automation

Features:
- Lists running EC2 instances
- Filters instances using tags
- Displays instance information
- Estimates hourly and monthly costs
- Exports inventory to CSV

Note:
Pricing rates are configurable estimates, not live AWS quotes.
"""

import boto3
import csv
import sys
from datetime import datetime
from botocore.exceptions import ClientError, BotoCoreError


# ---------------- CONFIGURATION ----------------

AWS_REGION = "ap-south-1"

# Change these values when required
FILTER_TAG_KEY = "Environment"
FILTER_TAG_VALUE = "Dev"

HOURS_PER_MONTH = 730

# Illustrative On-Demand Linux rates in USD/hour.
# Update these rates from AWS Pricing before reporting actual costs.
INSTANCE_PRICES = {
    "t2.micro": 0.0116,
    "t3.micro": 0.0104,
    "t3.small": 0.0208,
    "t3.medium": 0.0416,
    "t2.small": 0.023,
    "t2.medium": 0.0464,
}

OUTPUT_FILE = "ec2_inventory_report.csv"


# ---------------- AWS CONNECTION ----------------

def get_ec2_client():
    return boto3.client("ec2", region_name=AWS_REGION)


# ---------------- FETCH INSTANCES ----------------

def get_running_instances(ec2):

    print("\nScanning running EC2 instances...")

    response = ec2.describe_instances(
        Filters=[
            {
                "Name": "instance-state-name",
                "Values": ["running"]
            }
        ]
    )

    instances = []

    for reservation in response["Reservations"]:
        instances.extend(reservation["Instances"])

    return instances


# ---------------- TAG FILTER ----------------

def filter_by_tag(instances):

    filtered = []

    for instance in instances:

        tags = {
            tag["Key"]: tag["Value"]
            for tag in instance.get("Tags", [])
        }

        if tags.get(FILTER_TAG_KEY) == FILTER_TAG_VALUE:
            filtered.append(instance)

    return filtered


# ---------------- COST ESTIMATION ----------------

def estimate_cost(instance_type):

    hourly_cost = INSTANCE_PRICES.get(instance_type)

    if hourly_cost is None:
        return None, None

    monthly_cost = hourly_cost * HOURS_PER_MONTH

    return hourly_cost, monthly_cost


# ---------------- DISPLAY REPORT ----------------

def display_report(instances):

    total_hourly = 0.0
    total_monthly = 0.0
    unknown_types = set()

    print("\n" + "=" * 65)
    print("        AWS EC2 COST OPTIMIZATION REPORT")
    print("=" * 65)

    print(f"Region: {AWS_REGION}")
    print(f"Tag Filter: {FILTER_TAG_KEY}={FILTER_TAG_VALUE}")
    print(f"Running Instances: {len(instances)}")

    if not instances:
        print("\nNo matching running EC2 instances found.")

    for instance in instances:

        instance_id = instance["InstanceId"]
        instance_type = instance["InstanceType"]
        state = instance["State"]["Name"]

        tags = {
            tag["Key"]: tag["Value"]
            for tag in instance.get("Tags", [])
        }

        hourly, monthly = estimate_cost(instance_type)

        print("\n-----------------------------------")
        print(f"Instance ID : {instance_id}")
        print(f"Type        : {instance_type}")
        print(f"State       : {state}")
        print(f"Tags        : {tags}")

        if hourly is not None:
            print(f"Hourly Cost : ${hourly:.4f}")
            print(f"Monthly Cost: ${monthly:.2f}")

            total_hourly += hourly
            total_monthly += monthly

        else:
            print("Cost        : Pricing rate not configured")
            unknown_types.add(instance_type)

    print("\n" + "=" * 65)
    print("               COST SUMMARY")
    print("=" * 65)

    print(f"Matching Instances : {len(instances)}")
    print(f"Estimated Hourly   : ${total_hourly:.4f}")
    print(f"Estimated Monthly  : ${total_monthly:.2f}")
    print(f"Monthly Hours Used : {HOURS_PER_MONTH}")

    if unknown_types:
        print(f"Unknown Price Types: {', '.join(sorted(unknown_types))}")

    print("\nNote: Estimates exclude storage, data transfer,")
    print("taxes, discounts and other EC2-related charges.")
    print("Rates are illustrative, not live AWS pricing.")

    print("=" * 65)


# ---------------- CSV EXPORT ----------------

def export_csv(instances):

    fields = [
        "InstanceId",
        "InstanceType",
        "State",
        "Environment",
        "HourlyCostUSD",
        "MonthlyCostUSD"
    ]

    with open(OUTPUT_FILE, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for instance in instances:

            tags = {
                tag["Key"]: tag["Value"]
                for tag in instance.get("Tags", [])
            }

            hourly, monthly = estimate_cost(
                instance["InstanceType"]
            )

            writer.writerow({
                "InstanceId": instance["InstanceId"],
                "InstanceType": instance["InstanceType"],
                "State": instance["State"]["Name"],
                "Environment": tags.get("Environment", ""),
                "HourlyCostUSD": hourly if hourly is not None else "",
                "MonthlyCostUSD": monthly if monthly is not None else ""
            })

    print(f"\nCSV report saved: {OUTPUT_FILE}")


# ---------------- MAIN FUNCTION ----------------

def main():

    print("\nAWS EC2 Automation Started")
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    try:

        ec2 = get_ec2_client()

        instances = get_running_instances(ec2)

        matching_instances = filter_by_tag(instances)

        display_report(matching_instances)

        export_csv(matching_instances)

        print("\nAutomation completed successfully!")

    except (ClientError, BotoCoreError) as error:

        print("\nAWS Error:", error)
        sys.exit(1)

    except Exception as error:

        print("\nUnexpected Error:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
