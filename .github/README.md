# AccuKnox – DevOps Practical Assessment

This repository brings together two hands-on DevOps tasks focused on application deployment, automation, and infrastructure monitoring.

Rather than just documenting the concepts, I implemented and tested both solutions locally, with an emphasis on practical execution and clear workflows.

## Projects

### 01. Wisecow – Containerization & Deployment

Containerized the Wisecow application using Docker and deployed it on a local Kubernetes cluster using Minikube.

**What I implemented:**
- Created a Dockerfile to package the application.
- Deployed the application using Kubernetes Deployments and Services.
- Configured Ingress with TLS for secure access.
- Automated Docker image building and publishing using GitHub Actions.
- Integrated deployment updates with the existing Minikube environment.

**Technologies:** Docker, Kubernetes, Minikube, GitHub Actions, Docker Hub, TLS.

[Explore Problem 1](./Problem-1-Wisecow/)

### 02. Python-Based DevOps Automation

Developed two lightweight Python scripts to simplify routine infrastructure and application checks.

**What I implemented:**
- System Health Monitor – tracks CPU, memory, disk utilization, and running processes, with threshold-based warnings.
- Application Health Checker – verifies application availability through HTTP requests and handles connection failures and timeouts.

**Technologies:** Python, psutil, HTTP, urllib.

[Explore Problem 2](./Problem-2-Devops-script/)

## Repository Structure

```text
.
├── .github/
│   └── workflows/
├── Problem-1-Wisecow/
│   ├── Dockerfile
│   ├── wisecow.sh
│   ├── k8s/
│   └── README.md
├── Problem-2-Devops-script/
│   ├── system_monitor.py
│   ├── app_health_checker.py
│   └── README.md
└── README.md
```

## Objective

The goal of this assessment was to apply DevOps fundamentals through working implementations: packaging and deploying an application, automating delivery, and building simple tools for operational visibility.

**Built as part of the AccuKnox DevOps Trainee Practical Assessment.**