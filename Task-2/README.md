
# Task 02 – AWS Infrastructure Map

**Internship:** WeIntern – DevOps Engineer Internship  
**Week:** 01  
**Task:** Infrastructure Map  
**Cloud Provider:** Amazon Web Services (AWS)  
**AWS Region:** Asia Pacific (Mumbai) – `ap-south-1`  
**Environment:** Development Environment Discovery

---

## 1. Objective

The objective of this task is to explore an existing AWS development environment and document its infrastructure architecture.

The discovery focuses on:

- Virtual Private Cloud (VPC)
- Availability Zones and Subnets
- Route Tables and Internet Gateway
- NAT Gateway configuration
- Security Groups
- Compute, storage, database and container services
- Network architecture and service dependencies

The architecture diagram serves as a reference for understanding the existing cloud environment and supporting future DevOps activities.

## 2. Environment Overview

The infrastructure discovery was performed using the AWS Management Console in the Mumbai region (`ap-south-1`).

The inspected environment contains:

- One Default VPC
- Three Subnets
- Three Availability Zones
- One Route Table (initially observed)
- One Internet Gateway
- Three Security Groups

No active application workloads were identified in the inspected region during this discovery.

## 3. AWS Resource Inventory

| AWS Resource | Discovered Count |
|---|---:|
| VPC | 1 (Default VPC) |
| Subnets | 3 |
| Availability Zones | 3 |
| Route Tables | 1 (initially observed) |
| Internet Gateways | 1 |
| NAT Gateways | 0 |
| Security Groups | 3 |
| EC2 Instances | 0 |
| Load Balancers | 0 |
| RDS Databases | 0 |
| S3 Buckets | 0 |
| Lambda Functions | 0 |
| EKS Clusters | 0 |
| ECS Clusters | 0 |
| CloudWatch Dashboards | 0 |

**Note:** Counts represent resources observed during discovery in the selected AWS region. They do not establish the absence of resources in other regions or accounts.

## 4. Network Architecture

### 4.1 Virtual Private Cloud (VPC)

- One Default VPC was identified.
- The VPC provides the logical network boundary for the AWS environment.
- Exact VPC CIDR information was not recorded during discovery.

### 4.2 Availability Zones and Subnets

Three subnets were identified across the following Availability Zones:

- `ap-south-1a`
- `ap-south-1b`
- `ap-south-1c`

Exact subnet CIDR blocks and subnet-to-route-table associations require further verification.

### 4.3 Route Table

- One Route Table was initially observed.
- Route entries and destination targets require further verification.
- Subnet associations should be confirmed before deploying workloads.

### 4.4 Internet Gateway

- One Internet Gateway was identified.
- An Internet Gateway can provide internet connectivity when the VPC routing and resource configuration allow it.
- Actual internet connectivity was not tested.

### 4.5 NAT Gateway

- No NAT Gateway was identified.
- NAT Gateway-based outbound internet connectivity for private subnets is not configured in the inspected environment.

## 5. Security Assessment

Three Security Groups were identified during discovery.

The inspected security rules included:

| Protocol | Port | Purpose |
|---|---:|---|
| SSH | 22 | Secure Shell access |
| HTTP | 80 | Web traffic |
| HTTPS | 443 | Secure web traffic |

### Security Observation

The SSH inbound rule was confirmed with source `0.0.0.0/0`.

This allows connection attempts from any IPv4 address.

### Recommendations

- Restrict SSH access to trusted IP addresses or approved CIDR ranges.
- Avoid exposing administrative ports publicly.
- Allow only required inbound traffic.
- Follow the principle of least privilege.
- Review Security Group rules before attaching them to workloads.

**Note:** No security configuration changes were made during this discovery task.

## 6. Application and Service Dependencies

No active application workloads were identified in the inspected region.

The following logical relationships describe the infrastructure:

1. The VPC provides the network boundary.
2. Subnets divide the VPC network across Availability Zones.
3. Route Tables determine network traffic paths for associated subnets.
4. The Internet Gateway can enable internet routing when configured appropriately.
5. Security Groups control inbound and outbound traffic for supported AWS resources.
6. Compute, database, storage and container services can be deployed within or connected to this network.

**Current Observation:** No EC2, Load Balancer, RDS, EKS, ECS or Lambda workloads were identified. Therefore, active application-level dependencies could not be verified.

## 7. Architecture Diagram

The infrastructure architecture diagram is included in this repository.

| File | Description |
|---|---|
| `Infrastructure-Map.drawio` | Editable architecture diagram |
| `Infrastructure-Map.pdf` | PDF version for review and presentation |

The diagram represents the resources identified during discovery and highlights the absence of application workloads.

## 8. Key Findings

- A Default VPC exists in the Mumbai region.
- Three subnets span three Availability Zones.
- One Route Table and one Internet Gateway were observed.
- No NAT Gateway was identified.
- Three Security Groups were identified.
- SSH access was observed as publicly open to `0.0.0.0/0`.
- No active compute, database, load-balancing or container workloads were identified.

## 9. Recommendations

1. Verify VPC and subnet CIDR allocations.
2. Confirm Route Table entries and subnet associations.
3. Review Internet Gateway routing configuration.
4. Restrict public SSH access.
5. Follow least-privilege principles for network access.
6. Review the architecture before deploying application workloads.
7. Enable appropriate monitoring and logging when services are deployed.

## 10. Screenshots and Evidence

The following screenshots will document the AWS infrastructure discovery.

| No. | Screenshot |
|---|---|
| 01 | VPC Overview |
| 02 | Subnets Overview |
| 03 | Route Tables |
| 04 | Route Details |
| 05 | Internet Gateway |
| 06 | NAT Gateways |
| 07 | EC2 Instances |
| 08 | Security Groups |

Screenshots will be stored in the `Screenshots/` directory.

## 11. Important Notes and Limitations

- Discovery was performed using a personal AWS account because WeIntern sandbox access was not available during this activity.
- No new AWS infrastructure resources were created for this task.
- No infrastructure configuration was modified.
- Exact CIDR blocks, route destinations and subnet associations were not recorded and require verification.
- Resource counts reflect the inspected Mumbai region only.

## 12. Deliverables

- [x] AWS infrastructure discovery
- [x] Architecture diagram
- [x] Editable Draw.io file
- [x] PDF architecture reference
- [x] Resource inventory documentation
- [ ] AWS console screenshots
- [ ] Final repository review

## 13. Conclusion

This task provided practical exposure to AWS networking fundamentals and infrastructure discovery.

The activity helped identify the VPC structure, subnet distribution, routing components, security boundaries and currently available AWS services.

The documented architecture will serve as a baseline reference for upcoming cloud and DevOps internship tasks.

---

**Technologies:** AWS VPC | Subnets | Availability Zones | Route Tables | Internet Gateway | NAT Gateway | Security Groups | Draw.io

**Internship:** WeIntern – DevOps Engineer Internship  
**Week:** 01  
**Task:** 02 – Infrastructure Map
