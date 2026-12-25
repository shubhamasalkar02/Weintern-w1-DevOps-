
# Task 03 – Deploy a Static Website using Amazon S3 and CloudFront

**Internship:** WeIntern – DevOps Engineer Internship  
**Week:** 01  
**Task:** Deploy a Static Site via S3 / GCS  
**Cloud Provider:** Amazon Web Services (AWS)  
**Region:** Asia Pacific (Mumbai) – `ap-south-1`  
**Status:** Successfully Deployed

---

## 1. Project Overview

This project demonstrates the deployment of a static website using Amazon S3 and Amazon CloudFront.

A responsive HTML page was uploaded to an Amazon S3 bucket. Amazon CloudFront was configured as a Content Delivery Network (CDN) to deliver website content over HTTPS.

The S3 bucket was kept private, and CloudFront Origin Access Control (OAC) was configured to securely access the stored website content.

## 2. Live Website

**CloudFront URL:**  
https://d3h1ndyj77c0z5.cloudfront.net

**Distribution Domain:**  
`d3h1ndyj77c0z5.cloudfront.net`

## 3. AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Static website file storage |
| Amazon CloudFront | CDN and HTTPS content delivery |
| Origin Access Control (OAC) | Secure access between CloudFront and S3 |
| S3 Bucket Policy | Access permission management |

## 4. Architecture

```text
             Website Visitor
                    |
                    | HTTPS Request
                    v
             Amazon CloudFront
                  (CDN)
                    |
                    | OAC Signed Request
                    v
              Private S3 Bucket
                    |
                    v
                 index.html
```

### Architecture Explanation

1. A visitor accesses the CloudFront distribution URL.
2. CloudFront receives the HTTPS request.
3. CloudFront uses Origin Access Control (OAC) to request the object from S3.
4. Amazon S3 validates the bucket policy.
5. S3 returns the requested HTML content.
6. CloudFront delivers the website to the visitor.

## 5. Amazon S3 Configuration

- **Bucket Name:** `weintern-task3-static-website-shubham`
- **Region:** `ap-south-1`
- **Object Uploaded:** `index.html`
- **Block Public Access:** Enabled
- **Object Ownership:** ACLs Disabled
- **Default Encryption:** SSE-S3
- **Versioning:** Disabled

The S3 bucket was kept private to prevent direct public access.

## 6. CloudFront Configuration

- **Distribution Name:** `weintern-task3-static-website-cdn`
- **Distribution Domain:** `d3h1ndyj77c0z5.cloudfront.net`
- **Origin Type:** Amazon S3
- **Origin Access:** Origin Access Control (OAC)
- **Private S3 Access:** Enabled
- **Default Root Object:** `index.html`
- **Security Protection:** Enabled
- **Monitor Mode:** No
- **Distribution Status:** Enabled
- **Billing Plan:** Free

## 7. IAM and S3 Bucket Policy Documentation

### Access Control Approach

This project uses Amazon S3 Bucket Policy with CloudFront Origin Access Control (OAC) to securely access objects stored in the private S3 bucket.

No public read access was granted to the S3 bucket.

### Policy Details

| Policy Attribute | Configuration |
|---|---|
| Policy Type | S3 Bucket Policy |
| Principal | cloudfront.amazonaws.com |
| Effect | Allow |
| Action | s3:GetObject |
| Resource | S3 bucket objects |
| Condition | AWS:SourceArn |
| Access Method | CloudFront OAC |

### Policy Purpose

- Allows CloudFront to retrieve objects from the S3 bucket.
- Restricts access to the specified CloudFront distribution.
- Keeps the S3 bucket private.
- Prevents unrestricted public object access.
- Follows the principle of least privilege.

### Bucket Policy JSON

The following policy represents the access-control configuration. Replace the placeholders with the exact values from the AWS console before treating it as the final deployed policy.

```json
{
  "Version": "2008-10-17",
  "Id": "PolicyForCloudFrontPrivateContent",
  "Statement": [
    {
      "Sid": "AllowCloudFrontServicePrincipal",
      "Effect": "Allow",
      "Principal": {
        "Service": "cloudfront.amazonaws.com"
      },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::YOUR-BUCKET-NAME/*",
      "Condition": {
        "ArnLike": {
          "AWS:SourceArn": "YOUR-CLOUDFRONT-DISTRIBUTION-ARN"
        }
      }
    }
  ]
}
```

### Security Outcome

CloudFront can access the S3 objects through OAC, while direct public access to the S3 bucket remains blocked.
## 8. Deployment Steps

1. Created an Amazon S3 bucket in the Mumbai region.
2. Kept Block Public Access enabled.
3. Created a responsive `index.html` file.
4. Uploaded the HTML file to the S3 bucket.
5. Created a CloudFront distribution with Amazon S3 as the origin.
6. Enabled private S3 access using Origin Access Control (OAC).
7. Configured `index.html` as the default root object.
8. Created and enabled the CloudFront distribution.
9. Verified website accessibility through the CloudFront URL.

## 9. Testing and Validation

| Test | Result |
|---|---|
| S3 bucket creation | Successful |
| HTML file upload | Successful |
| CloudFront distribution creation | Successful |
| Distribution deployment | Enabled |
| CloudFront website access | Successful |
| HTTPS access | Successful |
| Private S3 access through OAC | Configured |

## 10. Screenshots

The `Screenshots/` directory contains the implementation evidence:

1. `01-Website-Local-Preview.png`
2. `02-S3-HTML-Uploaded.png`
3. `03-CloudFront-Distribution-Enabled.png`
4. `04-CloudFront-Website-Live-Test.png`
5. `05-S3-Bucket-Policy-OAC.png`

## 11. Security Considerations

- Kept S3 Block Public Access enabled.
- Used Origin Access Control (OAC).
- Restricted S3 object access through the bucket policy.
- Used HTTPS through CloudFront.
- Avoided granting public read permissions to the S3 bucket.

## 12. Cost Considerations

The CloudFront Free flat-rate plan was selected during distribution setup.

Amazon S3 and other AWS services may have separate charges depending on usage. Resources should be monitored and deleted when they are no longer required.

## 13. Key Learnings

Through this task, I gained practical experience in:

- Amazon S3 bucket creation and object management.
- Static HTML website deployment.
- Amazon CloudFront distribution configuration.
- CDN-based content delivery.
- Origin Access Control (OAC).
- S3 bucket policies and access permissions.
- Secure cloud resource configuration.
- Website deployment validation.

## 14. Conclusion

Successfully deployed a static website using Amazon S3 and Amazon CloudFront.

Configured private S3 access through Origin Access Control (OAC), applied a restricted bucket policy, and verified the website using the CloudFront distribution URL.

**Project Status: Successfully Completed.**
