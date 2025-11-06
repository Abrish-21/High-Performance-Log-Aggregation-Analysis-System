# 📊 High-Performance Log Aggregation & Analysis System

## Project Status: 🚧 In Development (November 2025 – February 2026)
**Target Role Focus:** Software Engineer, Cloud Infrastructure, Data Engineering

## 💡 Overview & Architectural Philosophy
This project is an end-to-end implementation of a highly scalable, secure, and cost-optimized data ingestion and analytics pipeline on Amazon Web Services (AWS). It demonstrates core competency in cloud architecture by moving beyond basic service usage to apply industry best practices.

The system ingests high-volume, simulated application logs, stores them securely in a persistent data lake, and enables swift, on-demand querying for operational intelligence.

---

## 🎯 Key Architectural Principles (AWS Well-Architected Framework)

The design adheres to the following pillars, which will be the primary focus of development:

| Pillar | Implementation Strategy |
| :--- | :--- |
| **Cost Optimization** | **Serverless-First Design:** Leveraging AWS Kinesis Data Firehose, S3, and Athena to achieve a near-zero operational cost when idle, drastically reducing TCO compared to persistent clusters. |
| **Security** | **Least Privilege Access:** All service-to-service communication is governed by scoped **IAM Roles** and policies. S3 is configured for encryption and public access blocking. |
| **Operational Excellence** | **Monitoring & Alerting:** Comprehensive pipeline health is tracked via **AWS CloudWatch**, with alarms configured for ingestion latency and error rates. |
| **Reliability** | **Managed Services:** Utilizing AWS managed services (Kinesis, S3) that inherently offer high availability and durability across multiple Availability Zones. |

---

## ☁️ AWS Component Deep Dive

| Service | Role in Pipeline | Engineering Rationale |
| :--- | :--- | :--- |
| **Kinesis Data Firehose** | **Ingestion Layer** | Chosen for its high-throughput, seamless batching, and built-in automatic compression and transformation capabilities before delivery to S3. |
| **Amazon S3** | **Data Lake (Persistent Storage)** | Serves as the immutable, highly durable (11 9s) repository for all raw and processed logs. Its object storage model makes it the most cost-effective solution for petabyte-scale retention. |
| **Amazon Athena** | **Serverless Analytics** | Used for running standard SQL queries directly against the compressed log files in S3. This eliminates the need for expensive, dedicated data warehousing infrastructure. |
| **IAM Roles** | **Security & Access** | Defines the explicit, non-transferable permissions for services (e.g., granting Firehose *only* the ability to write to a specific S3 prefix), enforcing the **Principle of Least Privilege.** |
| **CloudWatch** | **Monitoring & Alarms** | Collects metrics and logs from Firehose and S3, providing the dashboard and alerting mechanism necessary for proactive operational management. |

---

## 🛠️ Project Phases and Progress

### Phase 1: Infrastructure Setup (In Progress)
- [x] Initial project scaffolding and Git repository setup.
- [ ] **Define and deploy core resources** via Infrastructure as Code (CloudFormation): S3 Bucket and required IAM Roles.
- [ ] Implement S3 bucket policies for strict access and default encryption.

### Phase 2: Data Ingestion & Transformation
- [ ] Configure the **Kinesis Data Firehose** delivery stream, including a basic Lambda function for data transformation (e.g., parsing JSON logs).
- [ ] Finalize and deploy the Python log `generator.py` to continuously stream simulated log data into the Kinesis endpoint.

### Phase 3: Analytics and Operations
- [ ] Define the **Athena table schema** to efficiently query the S3 log files.
- [ ] Develop analytical SQL queries (`analysis/athena_queries.sql`) to demonstrate data insights (e.g., latency distribution, error rates).
- [ ] Configure advanced **CloudWatch Alarms** based on pipeline metrics (e.g., delivery failure rate).

---

## 🚀 Getting Started

The infrastructure for this project is managed using **AWS CloudFormation**.

1.  **Prerequisites:** AWS CLI configured, Python 3.9+, and Docker installed (for future simulation phases).
2.  **Deployment:** Use the AWS CLI to deploy the stack defined in `infra/main.yaml`.
    ```bash
    aws cloudformation deploy --template-file infra/main.yaml --stack-name log-analysis-pipeline-dev
    ```
    *(Note: Stack deployment is currently blocked until Phase 1 IAM/S3 resources are defined in `main.yaml`)*

