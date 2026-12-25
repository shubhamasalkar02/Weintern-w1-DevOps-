## WeIntern – Week 1 | Task 1: AWS Cloud Account & Security Setup

### Objective

Set up and secure an AWS environment, configure IAM and MFA, install AWS CLI, and verify AWS CLI authentication.

### Environment

- Cloud Provider: Amazon Web Services (AWS)
- Environment Type: Personal AWS Account
- AWS Region: ap-south-1 (Mumbai)
- AWS CLI Version: 2.44.8
- Operating System: Windows 11

Tasks Completed

## 1. AWS Account Login

- Successfully accessed the AWS Management Console.
- Verified the login identity as Root User.

## 2. Root Account Security

- Enabled Multi-Factor Authentication (MFA) for the Root User.

## 3. IAM Configuration

- Verified the existing IAM User.
- Checked assigned permissions.
- Enabled MFA for the IAM User.

## 4. AWS CLI Installation

- Installed AWS CLI v2.44.8.
- Verified the installation using the version command.

## 5. AWS CLI Authentication

- Completed browser-based AWS CLI authentication.
- Configured the AWS region as ap-south-1.

## 6. Identity Verification

Executed:
```bash
aws sts get-caller-identity
```
Successfully verified the authenticated AWS identity.

### Environment Note

Practical implementation was performed using a personal AWS account because separate WeIntern Sandbox access credentials or a portal link were not provided.

### Security Practices

- Enabled MFA for Root and IAM User.
- Avoided sharing credentials and secret keys.
- Used AWS CLI authentication.
- Masked sensitive account information in public screenshots.

### Screenshots

Refer to the "Screenshots" folder for implementation evidence.

Outcome

Successfully configured AWS account security, installed AWS CLI, authenticated the CLI, and verified the AWS identity.

Author

Shubham Asalkar
