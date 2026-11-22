
# AI DevOps Agent 🚀

An AI-assisted DevOps monitoring and troubleshooting application built using Python, FastAPI, Docker, Prometheus, Grafana, and GitHub Actions.

The project provides API-based infrastructure troubleshooting responses and demonstrates automated testing, containerization, monitoring, and CI/CD automation.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
GitHub Actions CI/CD
   |
   +----> Install Dependencies
   |
   +----> Run Pytest
   |
   +----> Build Docker Image
   |
   +----> Push Image to Docker Hub
                         |
                         v
                    Docker Hub
                         |
                         v
                    Docker Container
                         |
                         v
                    FastAPI Application
                         |
                         v
                    Prometheus
                         |
                         v
                    Grafana Dashboard
```

## Technologies Used

- Python 3.12
- FastAPI
- Pytest
- Docker
- Docker Compose
- GitHub Actions
- Docker Hub
- Prometheus
- Grafana
- Linux

## Features

- FastAPI REST API
- Application health-check endpoint
- CPU, memory, and disk troubleshooting responses
- Prometheus metrics endpoint
- Automated Python testing with Pytest
- Docker image creation
- Automated Docker Hub publishing
- Prometheus application monitoring
- Grafana dashboards and alerting

## Project Structure

```text
ai-devops-agent/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── Dockerfile
├── compose.yaml
├── prometheus.yml
├── prometheus-compose.yml
├── requirements.txt
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/thanishreddy-g/ai-devops-agent.git
cd ai-devops-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
uvicorn app.main:app --reload
```

Application URL:

http://localhost:8000

API documentation:

http://localhost:8000/docs

Health check:

http://localhost:8000/health

Metrics:

http://localhost:8000/metrics

## Run Tests

```bash
python -m pytest -v
```

## Run Using Docker

### Build the image

```bash
docker build -t ai-devops-agent:latest .
```

### Run the container

```bash
docker run -d \
  --name ai-agent \
  -p 8000:8000 \
  ai-devops-agent:latest
```

## Docker Hub

Published Docker image:

https://hub.docker.com/r/thanishrg/ai-devops-agent

Pull the image:

```bash
docker pull thanishrg/ai-devops-agent:latest
```

Run the published image:

```bash
docker run -d \
  --name ai-agent \
  -p 8000:8000 \
  thanishrg/ai-devops-agent:latest
```

## Monitoring

Prometheus collects application metrics from:

http://localhost:8000/metrics

Prometheus UI:

http://localhost:9090

Grafana dashboard:

http://localhost:3000

The monitoring setup tracks application request metrics and availability.

## CI/CD Pipeline

GitHub Actions automates the following steps whenever code is pushed to the main branch:

1. Checkout source code.
2. Set up Python.
3. Install dependencies.
4. Execute Pytest.
5. Build Docker image.
6. Authenticate with Docker Hub using GitHub Secrets.
7. Push Docker image to Docker Hub.

Required GitHub repository secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Never store passwords or access tokens directly in source code.

## Future Improvements

- Multi-platform Docker images (AMD64 and ARM64).
- AWS EC2 deployment.
- Automated deployment through GitHub Actions.
- AI-powered infrastructure troubleshooting.
- Advanced monitoring and alerting.
- Kubernetes deployment.

## Author

**Thanish Reddy Gummi**

GitHub: https://github.com/thanishreddy-g

