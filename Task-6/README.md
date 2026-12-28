# Task 6 – Week 1 Tech Debrief

## Objective

Present the AWS infrastructure, static website deployment, automation script, and monitoring setup completed during Week 1.

## 1. AWS Infrastructure Overview

- Configured AWS account and IAM security.
- Created and reviewed AWS infrastructure components.
- Documented the infrastructure architecture.
- Worked with VPC, subnets, and networking components.

## 2. Static Website Deployment

- Created an Amazon S3 bucket.
- Configured static website hosting.
- Integrated Amazon CloudFront.
- Configured Origin Access Control (OAC).
- Tested website accessibility through CloudFront.

## 3. Python Automation

- Used Python and Boto3 for AWS automation.
- Retrieved EC2 instance information.
- Automated EC2 inventory reporting.
- Worked with CSV output and AWS API responses.

## 4. Monitoring and Alerts

- Configured Amazon CloudWatch alarms.
- Created CPU utilization monitoring.
- Integrated Amazon SNS email notifications.
- Configured AWS cost monitoring alerts.

## 5. Technical Challenge and Solution

### Challenge

Understanding AWS service integration and troubleshooting monitoring configurations.

### Solution

- Verified IAM permissions.
- Checked AWS service configurations.
- Monitored CloudWatch metrics.
- Verified SNS notification settings.
- Performed practical testing.

## 6. Key Learnings

- AWS IAM and security fundamentals.
- VPC and networking basics.
- S3 and CloudFront deployment.
- Python Boto3 automation.
- CloudWatch monitoring and SNS notifications.
- AWS troubleshooting and documentation.

## 7. Conclusion

Successfully completed the Week 1 DevOps practical activities and gained hands-on experience with AWS infrastructure, deployment, automation, and monitoring.

## Technologies Used

`AWS` `IAM` `VPC` `EC2` `S3` `CloudFront` `Python` `Boto3` `CloudWatch` `SNS`
## 8. AWS Infrastructure Architecture

The following diagram represents the existing AWS infrastructure discovered in the Mumbai region (`ap-south-1`).

### Infrastructure Map

```mermaid
flowchart TB
    AWS["AWS Account"]
    VPC["Default VPC"]

    AWS --> VPC

    VPC --> AZ1["Availability Zone: ap-south-1a"]
    VPC --> AZ2["Availability Zone: ap-south-1b"]
    VPC --> AZ3["Availability Zone: ap-south-1c"]

    AZ1 --> S1["Subnet 1"]
    AZ2 --> S2["Subnet 2"]
    AZ3 --> S3["Subnet 3"]

    VPC --> RT["Route Table"]
    VPC --> IGW["Internet Gateway"]
    VPC --> SG["3 Security Groups"]

    VPC -.-> NAT["NAT Gateway: Not Found"]
```

**Note:** Exact route table associations and routing entries require further verification.

### Detailed Infrastructure Documentation

[View AWS Infrastructure Map (PDF)](../Task-2/Infrastructure-map.pdf)

### Infrastructure Summary

| Component | Count |
|---|---:|
| VPC | 1 |
| Availability Zones | 3 |
| Subnets | 3 |
| Route Tables | 1 |
| Internet Gateway | 1 |
| NAT Gateways | 0 |
| Security Groups | 3 |

## 9. Practical Implementation Evidence

### 9.1 Static Website Deployment – S3 and CloudFront

**Website:** https://d3h1ndyj77c0z5.cloudfront.net

![Website Preview](../Task-3/Screenshots/01-Website-Local-Preview.png)

![S3 HTML Upload](../Task-3/Screenshots/02-S3-HTML-Uploaded.png)

![CloudFront Distribution](../Task-3/Screenshots/03-CloudFront-Distribution-Enabled.png)

![Live Website Test](../Task-3/Screenshots/04-CloudFront-Website-Live-Test.png)

![S3 OAC Policy](../Task-3/Screenshots/05-S3-Bucket-Poilicy-OAC.png)

### 9.2 Python and Boto3 Automation

![Python Script](../Task-4/Screenshots/01-Python-Script-Start.png)

![Python Script Execution](../Task-4/Screenshots/04-Terminal-Execution.png)

![EC2 Inventory Report](../Task-4/Screenshots/05-EC2-Inventory-Report.png)

### 9.3 CloudWatch Monitoring and Alerts

![CPU Alarm Configuration](../Task-5/screenshots/cpu-alarm-config.png)

![CPU Alarm Triggered](../Task-5/screenshots/cpu-alarm-in-alarm.png)

![CPU Alert Email](../Task-5/screenshots/cpu-alert-email.png)

![Cost Alarm Configuration](../Task-5/screenshots/cost-alarm-config.png)

![Cost Alert Email](../Task-5/screenshots/cost-alert-email.png)

### 9.4 AWS Infrastructure Documentation

[View Infrastructure Map PDF](../Task-2/Infrastructure-map.pdf)

[View Task 2 Screenshots](../Task-2/Screenshots/)
