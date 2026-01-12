
# AWS Serverless Retail Analytics Pipeline  
### Real-Time CSV Processing using AWS

## Project Overview
This project demonstrates a **serverless, event-driven data pipeline** on AWS that processes retail sales data in real time. When a CSV file is uploaded to Amazon S3, an AWS Lambda function is automatically triggered to process the data, store raw transactions, and maintain aggregated product demand. The processed data can be queried using Amazon Athena for analytics.

This project closely simulates a **real-world retail analytics system** built using cloud-native AWS services.


## Architecture

**Amazon S3 → AWS Lambda → Amazon DynamoDB → Amazon Athena**

### Flow:
1. CSV file uploaded to **Amazon S3**
2. **S3 event trigger** invokes AWS Lambda
3. Lambda parses CSV and processes records
4. Raw data stored in DynamoDB
5. Aggregated daily product demand stored in DynamoDB
6. DynamoDB data exported to S3
7. **Amazon Athena** used for SQL-based analytics


## AWS Services Used

- **Amazon S3** – Storage for raw CSV files
- **AWS Lambda (Python)** – Serverless data processing
- **Amazon DynamoDB** – NoSQL database for transactions & aggregations
- **Amazon Athena** – Serverless SQL analytics
- **AWS IAM** – Access and security management


## DynamoDB Tables

### 1.Raw Transactions Table
**Table Name:** `s3m_grocery_sales`

| Attribute                            | Type |

| customer_id (Partition Key)          | Number |
| product_id                           | String |
| sale_date                            | String |
| quantity                             | Number |
| total_sales                          | Number |


### 2.Aggregated Daily Demand Table
**Table Name:** `s3m_daily_product_demand`

| Attribute                   | Type |

| product_id (Partition Key)  | String |
| date (Sort Key)             | String |
| total_quantity              | Number |
| total_sales                 | Number |


## Features

- Real-time CSV processing
- Fully serverless architecture
- Event-driven design using S3 triggers
- DynamoDB-based aggregation logic
- SQL analytics using Athena
- Scalable and cost-efficient solution


## Sample Athena Queries

### Total Sales per Product
```sql
SELECT product_id, SUM(total_sales) AS revenue
FROM s3m_daily_product_demand
GROUP BY product_id
ORDER BY revenue DESC;
````

### Daily Product Demand

```sql
SELECT date, SUM(total_quantity) AS total_units
FROM s3m_daily_product_demand
GROUP BY date
ORDER BY date;
```

---

## 📁 Project Structure

```
├── lambda_function.py
├── sample-data/
│   └── grocery_chain_data.csv
├── athena/
│   └── create_table.sql
├── architecture/
│   └── architecture-diagram.png
├── README.md
```

---

## 🚀 How to Run This Project

1. Create an S3 bucket and upload the CSV file
2. Create DynamoDB tables as defined above
3. Deploy the Lambda function with required IAM permissions
4. Configure S3 trigger for Lambda
5. Export DynamoDB data to S3
6. Create Athena external tables
7. Run analytics queries in Athena

---

## 🔐 IAM Permissions Required

* `s3:GetObject`
* `s3:PutObject`
* `dynamodb:PutItem`
* `dynamodb:UpdateItem`
* `dynamodb:DescribeTable`
* `athena:*` (for querying)

---

## 🎯 Key Learnings

* Event-driven serverless architectures
* Real-time data ingestion using AWS
* DynamoDB schema design for analytics
* Athena query troubleshooting
* IAM permission debugging

---

Demo Video : https://drive.google.com/file/d/1rustCJ7lz0zd5PV1dwYpH0zIKYJcrzgc/view?usp=sharing


---

## 👤 Author

**Madhu Gundarapu**
Cloud & AWS Enthusiast
LinkedIn: https://www.linkedin.com/in/madhugdevops/



