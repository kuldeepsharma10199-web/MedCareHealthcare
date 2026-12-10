# MedCare AWS Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A[Healthcare Data Sources]
    A1[Patient Records - CSV]
    A2[Doctor Schedules - JSON]
    A3[IoT Health Readings - JSON]

    A --> A1
    A --> A2
    A --> A3

    A1 --> B[Amazon S3]
    A2 --> B
    A3 --> B

    B --> C[Amazon EC2 - Ubuntu]
    C --> D[Python Flask Application]
    D --> E[Amazon RDS - MySQL]
    E --> F[MedCare Database]

    G[Users / Web Browser] --> H[Nginx Web Server]
    H --> D

    C --> I[Amazon CloudWatch]
    I --> J[EC2 Metrics]
    I --> K[Nginx Access and Error Logs]
