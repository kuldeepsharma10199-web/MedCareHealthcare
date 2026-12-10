# MedCare Healthcare Services

## 1. Project Overview
MedCare is a cloud-based healthcare management prototype deployed on AWS.

It integrates patient records, doctor schedules and IoT health readings into a centralized platform.

All datasets are synthetic and intended for demonstration.

## 2. Project Objectives
- Integrate multiple healthcare data sources.
- Store data securely in AWS.
- Provide centralized healthcare information.
- Deploy a web-based dashboard.
- Monitor infrastructure and application logs.
- Demonstrate cloud security and scalability.

## 3. AWS Services

| Service | Purpose |
|---|---|
| Amazon EC2 | Hosts Flask application |
| Amazon RDS MySQL | Stores healthcare records |
| Amazon S3 | Stores source datasets |
| AWS IAM | Manages permissions |
| Amazon CloudWatch | Monitors metrics and logs |
| Security Groups | Controls network access |

## 4. Data Sources
- patients.csv
- doctor_schedule.json
- iot_vitals.json

## 5. Database
Database: medcare_db

Tables:
- patients
- doctors
- iot_vitals

## 6. Application Technology
- Python
- Flask
- Pandas
- PyMySQL
- Boto3
- Gunicorn
- Nginx
- HTML

## 7. Application Features
- Patient records dashboard
- Doctor availability
- IoT vital readings
- Healthcare summary statistics

## 8. REST API Endpoints

| Endpoint | Purpose |
|---|---|
| / | Healthcare dashboard |
| /api/patients | Patient records |
| /api/doctors | Doctor records |
| /api/vitals | IoT readings |
| /health | Application health |

## 9. Security
- EC2 IAM role
- Restricted S3 permissions
- Private RDS connectivity
- Restricted database security group
- S3 public access blocked
- S3 and RDS encryption
- Protected environment variables

## 10. Deployment
The application runs on Ubuntu EC2.
Gunicorn manages the Flask application.
Nginx acts as a reverse proxy.
Amazon RDS provides database services.

## 11. CloudWatch Monitoring
Metrics:
- CPU utilization
- Memory utilization
- Disk utilization

Log groups:
- /medcare/ec2/nginx/access
- /medcare/ec2/nginx/error

## 12. Project Structure

```text
MedCareHealthcare/
├── app/
├── datasets/
├── etl/
├── logs/
├── scripts/
├── requirements.txt
└── README.md
