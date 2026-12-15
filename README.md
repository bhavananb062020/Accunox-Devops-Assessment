# Wisecow – Kubernetes Deployment with CI/CD and TLS

## Project Overview

This project demonstrates the containerization and deployment of the **Wisecow application** using Docker and Kubernetes.

The application serves random humorous quotes using the `fortune` and `cowsay` utilities. It is deployed on a local Kubernetes cluster using Minikube and exposed through a Kubernetes Service and NGINX Ingress.

A GitHub Actions CI/CD pipeline automates Docker image building, pushing the image to Docker Hub, and deploying the updated application to Minikube.

HTTPS communication is enabled using a Kubernetes TLS Secret and NGINX Ingress.

## Problem Statement

Deploy the Wisecow application as a Kubernetes application with the following requirements:

1. Create a Dockerfile and Kubernetes manifests to deploy the application.
2. Expose the application using a Kubernetes Service.
3. Configure GitHub Actions to build and publish a new Docker image when changes are pushed to the repository.
4. Enable secure TLS communication for the application.

## Technologies Used

- **Application:** Bash Shell Script
- **Containerization:** Docker
- **Container Registry:** Docker Hub
- **Orchestration:** Kubernetes
- **Local Kubernetes Environment:** Minikube
- **CI/CD:** GitHub Actions
- **Deployment Automation:** Self-hosted GitHub Actions Runner
- **Ingress Controller:** NGINX Ingress Controller
- **Security:** TLS / Kubernetes Secrets
- **Operating System:** Windows 11

## Project Architecture

The project follows this workflow:

1. Developer pushes code changes to the GitHub repository.
2. GitHub Actions triggers the CI pipeline.
3. Docker builds the application image.
4. The image is pushed to Docker Hub.
5. A self-hosted GitHub Actions runner executes the deployment job.
6. The updated image is deployed to the Minikube Kubernetes cluster.
7. Kubernetes manages two application replicas.
8. NGINX Ingress routes external traffic to the application.
9. TLS enables HTTPS communication.

## Repository Structure

```text
Wisecow---Assignment/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── .dockerignore
├── .gitignore
├── .gitattributes
├── Dockerfile
├── wisecow.sh
└── README.md
```

## Docker Containerization

The application is packaged using Docker.

The Dockerfile uses `debian:bookworm-slim` as its base image and installs the required dependencies:

- Bash
- fortune-mod
- fortunes-min
- cowsay
- netcat-openbsd
- ca-certificates

The application listens on port `4499`.

### Build Docker Image

```bash
docker build -t wisecow:1.0 .
```

### Run Docker Container

```bash
docker run -d -p 4499:4499 --name wisecow-app wisecow:1.0
```

Access the application:

```text
http://localhost:4499
```

## Docker Hub

The Docker image is published to Docker Hub:

**Image:** `bhavananb062020/wisecow:latest`

Docker Hub Repository:

https://hub.docker.com/repository/docker/bhavananb062020/wisecow

## Kubernetes Deployment

The application is deployed on a local Minikube Kubernetes cluster.

The Kubernetes deployment uses two replicas to maintain application availability.

### Start Minikube

```bash
minikube start --driver=docker
```

### Verify Cluster

```bash
kubectl get nodes
```

### Deploy Application

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Verify Deployment

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

### Kubernetes Service

The application is exposed using a NodePort Service.

- Service Name: `wisecow-service`
- Service Port: `80`
- Target Port: `4499`
- NodePort: `30080`

The Service forwards incoming traffic to the application pods.

## CI/CD Pipeline Using GitHub Actions

GitHub Actions is used to automate the Docker image build and deployment process.

Workflow file:

```text
.github/workflows/docker-build.yml
```

### Continuous Integration (CI)

Whenever code is pushed to the `main` branch:

1. GitHub Actions checks out the source code.
2. Docker Buildx is configured.
3. GitHub Actions authenticates with Docker Hub using repository secrets.
4. The Docker image is built.
5. The image is pushed to Docker Hub.

The workflow also builds the image for pull requests targeting `main`, without pushing it to Docker Hub.

### Continuous Deployment (CD)

A self-hosted GitHub Actions runner is configured on the local Windows machine.

After the CI job succeeds:

1. The deployment job runs on the self-hosted runner.
2. The Kubernetes deployment image is updated.
3. Kubernetes performs the rollout.
4. The rollout status is checked to verify successful deployment.

### GitHub Repository Secrets

The following repository secrets are configured:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

Sensitive credentials are stored in GitHub Actions Secrets and are not hardcoded in the workflow.

## TLS Configuration and Secure Communication

TLS is configured using a self-signed certificate and a Kubernetes TLS Secret.

### Step 1: Create TLS Certificate

A self-signed certificate is generated for the local hostname `localhost`.

The certificate and private key are used to configure HTTPS communication.

### Step 2: Create Kubernetes TLS Secret

```bash
kubectl create secret tls wisecow-tls \
  --cert=wisecow.pem \
  --key=wisecow.key
```

Verify the Secret:

```bash
kubectl get secret wisecow-tls
```

### Step 3: Configure NGINX Ingress

The NGINX Ingress Controller is enabled in Minikube:

```bash
minikube addons enable ingress
```

The Ingress resource routes requests for `localhost` to the `wisecow-service` and uses the `wisecow-tls` Secret to terminate TLS.

Apply the Ingress configuration:

```bash
kubectl apply -f k8s/ingress.yaml
```

Verify:

```bash
kubectl get ingress
kubectl describe ingress wisecow-ingress
```

### Application HTTPS URL

```text
https://localhost
```

**Note:** The project uses a self-signed certificate for local testing. Browsers may display a security warning because the certificate is not issued by a publicly trusted Certificate Authority.

## Verification

The following commands can be used to verify the deployment:

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get ingress
kubectl get secrets
kubectl rollout status deployment/wisecow-deployment
```

Expected deployment status:

- Kubernetes Deployment: `2/2` Ready
- Application Pods: `2` Running
- Kubernetes Service: Available
- NGINX Ingress Controller: Running
- TLS Secret: Created
- HTTPS endpoint: Accessible at `https://localhost`

## Screenshots

Add screenshots of the following to document your implementation:

1. Docker image successfully built.
2. Application running in the browser.
3. Kubernetes pods and deployment showing `2/2` Ready.
4. GitHub Actions CI workflow successfully completed.
5. GitHub Actions CD deployment successfully completed.
6. Docker Hub repository containing the published image.
7. NGINX Ingress configuration and HTTPS application access.

## Security Considerations

- Docker Hub credentials are stored using GitHub repository secrets.
- TLS private keys and PFX files are excluded from Git version control.
- Kubernetes TLS credentials are stored in a Kubernetes Secret.
- The local self-signed certificate is intended for assessment and development use, not production.

## Assessment Deliverables

This repository contains:

- Application source code.
- Dockerfile for containerization.
- Kubernetes Deployment and Service manifests.
- Kubernetes Ingress manifest with TLS configuration.
- GitHub Actions CI/CD workflow.
- Documentation and deployment instructions.

**Repository Access:** The assessment repository should be kept private, with access granted to the GitHub evaluator account `nyrahul`.

---

## Author

**Bhavana N B**

DevOps | AWS Cloud | Kubernetes | Docker | CI/CD

GitHub: https://github.com/bhavananb062020