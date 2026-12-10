# MedCare Healthcare Services

## 1. Project Overview

MedCare is a cloud-based healthcare management prototype deployed on Amazon Web Services (AWS).

It integrates patient records, doctor schedules and IoT health readings into a centralized healthcare platform.

The application supports teleconsultation appointment scheduling, patient-inflow analytics and infrastructure monitoring.

All datasets are synthetic and intended for educational demonstration.

## 2. Project Objectives

- Integrate multiple healthcare data sources.
- Store healthcare records securely in AWS.
- Provide centralized patient and doctor information.
- Enable teleconsultation appointment booking.
- Prevent duplicate doctor appointment slots.
- Display patient-inflow analytics.
- Monitor cloud infrastructure and application logs.
- Demonstrate cloud security, scalability and resilience.

## 3. AWS Services

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Flask application |
| Amazon RDS MySQL | Stores healthcare records |
| Amazon S3 | Stores source datasets |
| AWS IAM | Manages application permissions |
| Amazon CloudWatch | Monitors metrics and application logs |
| Security Groups | Controls network access |

## 4. Data Sources

The project integrates three synthetic data sources:

- `patients.csv` – Patient records.
- `doctor_schedule.json` – Doctor schedules and availability.
- `iot_vitals.json` – IoT health readings.

Source datasets are stored in Amazon S3 and integrated into the MySQL database for application access.

## 5. Database Architecture

**Database:** `medcare_db`

Database tables:

- `patients` – Patient demographic and diagnosis information.
- `doctors` – Doctor details and available consultation slots.
- `iot_vitals` – Patient health readings collected from IoT devices.
- `appointments` – Teleconsultation booking records.

The appointments table stores patient ID, doctor ID, consultation date, consultation time, consultation type and booking status.

## 6. Application Technology

- Python
- Flask
- Pandas
- PyMySQL
- Boto3
- Gunicorn
- Nginx
- HTML, CSS and JavaScript

## 7. Application Features

### Patient Management
- View patient records.
- Display patient information.
- Access centralized healthcare data.

### Doctor Management
- View doctor information.
- Display doctor specialization.
- Check doctor availability and consultation slots.

### Teleconsultation Scheduling
- Select patients and doctors.
- Choose consultation dates and available times.
- Save appointments in Amazon RDS.
- Display scheduled appointments.
- Prevent duplicate bookings for the same doctor, date and time.

### IoT Health Monitoring
- Display IoT vital readings.
- Monitor heart rate, blood pressure and oxygen levels.

### Patient-Inflow Analytics
- Calculate patient counts grouped by appointment date.
- Display patient-inflow information using a visual bar chart.
- Support healthcare activity analysis through the dashboard.

## 8. REST API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Healthcare dashboard |
| `/login` | Application authentication |
| `/logout` | Application logout |
| `/appointments` | Teleconsultation booking and listing |
| `/api/patients` | Patient records |
| `/api/doctors` | Doctor records |
| `/api/vitals` | IoT health readings |
| `/health` | Application health check |

Protected application routes require authentication. The health endpoint is publicly accessible for service checks.

## 9. Data Integration and ETL Workflow

The prototype follows a multi-source data integration workflow:

1. Generate synthetic patient, doctor and IoT datasets.
2. Store source datasets in Amazon S3.
3. Integrate the source data into Amazon RDS MySQL.
4. Organize information into relational database tables.
5. Retrieve database records through the Flask application.
6. Process patient information using Pandas.
7. Present healthcare information and analytics through the dashboard.

## 10. Security Implementation

- IAM role-based access for the EC2 application.
- Restricted S3 permissions.
- Private Amazon RDS connectivity.
- Database security group restricted to the application security group.
- S3 public access blocked.
- Encryption at rest for S3 and RDS.
- Environment variables used for application configuration.
- Password hashing and login authentication.
- HTTPS configured through Nginx using a self-signed certificate.

**Note:** The HTTPS certificate is self-signed and is not publicly trusted by browsers.

## 11. Deployment Architecture

The application is deployed on an Ubuntu EC2 instance.

- Gunicorn manages the Flask application.
- Nginx operates as a reverse proxy.
- Amazon RDS provides managed MySQL database services.
- Amazon S3 stores source datasets.
- IAM roles provide AWS service permissions.
- CloudWatch monitors infrastructure and logs.

## 12. CloudWatch Monitoring

CloudWatch Agent collects infrastructure metrics.

**Metrics monitored:**
- CPU utilization.
- Memory utilization.
- Disk utilization.

**Log groups:**
- `/medcare/ec2/nginx/access`
- `/medcare/ec2/nginx/error`

## 13. Scalability and Resilience Strategy

The current prototype uses an EC2 application instance and a managed Amazon RDS database.

Potential improvements for production scalability include:

- Deploying multiple EC2 application instances.
- Using an Elastic Load Balancer to distribute traffic.
- Configuring EC2 Auto Scaling based on demand.
- Enabling appropriate RDS backup and recovery policies.
- Monitoring resource utilization through CloudWatch.
- Implementing automated data integration workflows.

These are proposed improvements; an Auto Scaling group and load balancer are not currently deployed in this prototype.

## 14. Project Structure

```text
MedCareHealthcare/
├── app/
│   ├── app.py
│   └── templates/
│       ├── dashboard.html
│       ├── login.html
│       └── appointments.html
├── datasets/
├── etl/
├── logs/
├── scripts/
├── requirements.txt
├── ARCHITECTURE.md
└── README.md
```

## 15. Conclusion

MedCare demonstrates a cloud-based healthcare management prototype using AWS services.

It integrates multiple data sources, provides centralized healthcare information, supports teleconsultation appointment scheduling, displays patient-inflow analytics and monitors cloud infrastructure.

The project demonstrates practical implementation of cloud computing, database integration, application deployment, security and monitoring.

All patient information used in this project is synthetic and intended only for educational demonstration purposes.
