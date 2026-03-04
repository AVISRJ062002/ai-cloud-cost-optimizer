# 🚀 Autonomous FinOps AI Cloud Optimization System

An intelligent **serverless cloud governance and cost optimization platform** built on AWS that automatically detects inefficient resources, generates insights, and enables secure human-approved lifecycle automation.

Developed by **Sarthak Jadhav**

---

# 📌 Project Overview

Cloud infrastructure waste is a common challenge in modern organizations. Idle resources such as unused EC2 instances, unattached EBS volumes, and orphan Elastic IPs silently increase operational costs.

This project introduces an **AI-assisted cloud optimization system** that continuously monitors infrastructure usage, identifies inefficiencies, and suggests lifecycle actions such as **Start, Stop, or Terminate** with secure human approval.

The system combines **automation, monitoring, governance, and cost optimization** into a single intelligent workflow.

---

# 🧠 Key Features

### 🔍 Intelligent Resource Detection

* Detects idle EC2 instances using **CloudWatch CPU metrics**
* Identifies **unattached EBS volumes**
* Detects **unused Elastic IPs**

### ⚙️ Smart Lifecycle Automation

* Running & idle instances → Suggest **Stop**
* Stopped instances → Suggest **Start or Terminate**
* Enables safe infrastructure lifecycle management

### 🔐 Secure Approval System

* Human approval required before any destructive action
* Password-protected approval interface
* Prevents accidental automation failures

### 📧 Automated Notifications

* Sends optimization alerts using **Amazon SNS**
* Includes secure approval links for lifecycle actions

### 📊 Weekly AI Insights

* Stores historical optimization data in **DynamoDB**
* Compares weekly infrastructure efficiency
* Generates trend insights

### 📁 Cloud Reporting

* Optimization reports stored in **Amazon S3**
* Enables historical tracking and auditing

---

# 🏗 Architecture Overview

The system follows a **serverless event-driven architecture** built entirely on AWS services.

```
CloudWatch Metrics
        │
        ▼
   AWS Lambda
 (AI Analysis Engine)
        │
        ├──────────► DynamoDB
        │            (Historical Data)
        │
        ├──────────► S3
        │            (Weekly Reports)
        │
        ▼
    Amazon SNS
 (Email Notification)
        │
        ▼
   API Gateway
 (Secure Approval)
        │
        ▼
  Resource Lifecycle
 Start / Stop / Delete
```

---

# 🛠 AWS Services Used

| Service                | Purpose                                              |
| ---------------------- | ---------------------------------------------------- |
| **AWS Lambda**         | Core automation engine executing AI logic            |
| **Amazon EC2**         | Compute resources monitored and optimized            |
| **Amazon CloudWatch**  | Provides CPU metrics for idle detection              |
| **Amazon API Gateway** | Secure approval endpoint for lifecycle actions       |
| **Amazon SNS**         | Sends automated email alerts                         |
| **Amazon S3**          | Stores optimization reports                          |
| **Amazon DynamoDB**    | Stores weekly infrastructure history                 |
| **AWS IAM**            | Controls permissions and secure service interactions |

---

# ⚙️ System Workflow

1️⃣ CloudWatch collects EC2 usage metrics
2️⃣ AWS Lambda analyzes CPU utilization patterns
3️⃣ Idle or inefficient resources are detected
4️⃣ System generates recommendations
5️⃣ Email notification sent via SNS
6️⃣ User approves action through secure API Gateway page
7️⃣ Lambda executes lifecycle action
8️⃣ Weekly data stored in DynamoDB
9️⃣ Reports archived in S3

## Interactive Architecture Demo

View the animated workflow here:  https://avisrj062002.github.io/ai-cloud-cost-optimizer/architecture_animated.html

---

# 📊 Example Optimization Logic

| Resource State    | Action             |
| ----------------- | ------------------ |
| Running + Idle    | Stop Instance      |
| Stopped           | Start or Terminate |
| Unattached EBS    | Suggest Delete     |
| Unused Elastic IP | Suggest Release    |

---

# 🎯 Project Goals

* Reduce cloud infrastructure waste
* Automate infrastructure governance
* Implement secure approval-based automation
* Simulate real-world **FinOps cloud optimization systems**

---

# 💡 Real-World Applications

This type of system can be used by:

* **Cloud Engineering Teams**
* **DevOps Platforms**
* **FinOps Cost Optimization Teams**
* **Enterprise Infrastructure Governance Systems**

It resembles internal tools used by companies to monitor and optimize cloud infrastructure usage.

---

# 📈 Future Improvements

* AI-based anomaly detection
* Visual dashboards for optimization insights
* Multi-account AWS monitoring
* Role-based access control
* Automated cost forecasting

---

# 👨‍💻 Author

**Sarthak Jadhav**

AWS | DevOps | Cloud Automation | AI-Driven Infrastructure Optimization

---

# ⭐ If you found this project interesting

Feel free to ⭐ the repository and share feedback!
