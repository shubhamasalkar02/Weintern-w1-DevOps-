# Task 5: CPU and Cost Alerts using Amazon CloudWatch

## Objective
Configure CPU and cost threshold alerts for a development sandbox, verify the notifications, and document the setup.

## Services Used
Amazon EC2 · Amazon CloudWatch · Amazon SNS · AWS Billing · AWS CloudShell

## Alert Configuration

| Setting | CPU Alert | Cost Alert |
|---|---|---|
| Alarm name | `dev-cpu-high-cpu` | `dev-sandbox-cost` |
| Region | `ap-south-1` | `us-east-1` |
| Metric | `CPUUtilization` | `EstimatedCharges` |
| Statistic / Period | Average / 5 minutes | Maximum / 6 hours |
| Threshold | Greater than 70% | Greater than 1 USD |
| SNS topic | `dev-cpu-alert` | `dev-cost-alerts` |

## Setup Steps

### CPU Alert
1. Launched a `t3.micro` Amazon Linux 2023 instance named `dev-sandbox`.
2. Created the CloudWatch alarm with an SNS email notification.
3. Confirmed the email subscription.

### Cost Alert
1. Enabled CloudWatch billing alerts in Billing preferences.
2. Created the billing alarm in `us-east-1`.
3. Confirmed the SNS email subscription.

## Testing

**CPU load test** (run on the EC2 instance):

```bash
for i in $(seq $(nproc)); do timeout 900 yes > /dev/null & done
```

**Cost notification test** (run in CloudShell, starting from the OK state):

```bash
aws cloudwatch set-alarm-state --region us-east-1 \
  --alarm-name dev-sandbox-cost \
  --state-value ALARM --state-reason "Manual test"
```

## Results

| Test | Result |
|---|---|
| CPU load | Alarm entered **In alarm** and triggered the SNS action |
| CPU email (manual state change) | Email received |
| Cost email (manual state change) | Email received |

> The cost test was simulated. It verifies email delivery, not the actual cost threshold.

## Troubleshooting
**Issue:** No email was received, although the alarm history showed a successful SNS action.  
**Cause:** The email subscription was pending confirmation.  
**Fix:** Confirmed the subscription and triggered the alarm again.

## Screenshots

### CPU Alarm Configuration
![CPU alarm configuration](screenshots/cpu-alarm-config.png)

### CPU Alarm Triggered
![CPU alarm in alarm](screenshots/cpu-alarm-in-alarm.png)

### CPU Alert Email
![CPU alert email](screenshots/cpu-alert-email.png)

### Cost Alarm Configuration
![Cost alarm configuration](screenshots/cost-alarm-config.png)

### Cost Alert Email
![Cost alert email](screenshots/cost-alert-email.png)

