# DevOps CI/CD Pipeline Project

A portfolio project demonstrating an automated CI/CD workflow for a containerized Python API. The repository includes automated tests, Docker image building, vulnerability scanning, publishing to GitHub Container Registry (GHCR), and Kubernetes deployment manifests.

> **Project status:** Source code and configuration prepared as a portfolio artifact. The pipeline, container image, and Kubernetes manifests have not yet been executed or validated in a live environment. Do not describe this as a successful production deployment.

## Architecture

```mermaid
flowchart TD
    A[Developer pushes code] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Install dependencies]
    D --> E[Run pytest]
    E --> F[Build Docker image]
    F --> G[Trivy vulnerability scan]
    G --> H{Push to main and checks pass?}
    H -- Yes --> I[Publish image to GHCR]
    H -- No --> J[Stop pipeline]
    I --> K[Kubernetes manifests reference image]
```

## Technology stack

- **Python / FastAPI:** Demo REST API.
- **Pytest:** Automated unit tests.
- **Docker:** Container image packaging.
- **Docker Compose:** Local container configuration.
- **GitHub Actions:** CI/CD automation.
- **Trivy:** Container vulnerability scanning.
- **GitHub Container Registry:** Container image registry.
- **Kubernetes:** Deployment, Service, probes and resource limits.

## Repository structure

```text
.
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── k8s/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   └── service.yaml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
├── .dockerignore
└── README.md
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/calculate/add` | Adds two numbers |

Interactive API documentation is available at `/docs` when the application is running.

## CI/CD workflow

The GitHub Actions workflow is defined in `.github/workflows/ci-cd.yml`.

1. **Test:** Installs Python dependencies and runs pytest.
2. **Build:** Builds the Docker image after tests pass.
3. **Security scan:** Runs Trivy and fails the job for unfixed CRITICAL or HIGH vulnerabilities.
4. **Publish:** On a push to `main`, publishes the image to GHCR if the preceding jobs pass.

The publish job uses the repository's `GITHUB_TOKEN`; ensure the repository Actions setting permits read and write access to packages. The workflow does not deploy to a Kubernetes cluster.

## Container configuration

The Dockerfile uses a non-root application user and includes a container health check. Docker Compose defines a single API service.

## Kubernetes configuration

The `k8s/` directory contains:
- Namespace
- Two-replica Deployment
- Readiness and liveness probes
- CPU and memory requests/limits
- Restricted container security context
- Internal ClusterIP Service

Before deploying, replace `OWNER` in `k8s/deployment.yaml` with the lowercase GitHub username that owns the published image. The Kubernetes manifests are examples and have not been applied to a cluster.

## Run locally (optional)

These instructions are included for future validation; running them is not required to review or upload the repository.

```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements-dev.txt
pytest -v
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs`.

Build and run with Docker:

```bash
docker compose up --build
```

## Security notes

- No credentials or API keys are required by this demo.
- Do not commit `.env` files, tokens, cloud credentials, or private data.
- Review automated dependency and container scan results before using an image.
- Pin third-party GitHub Actions to full commit SHAs before adopting this workflow in a security-sensitive production environment.

## Limitations and next steps

- No cloud infrastructure is provisioned.
- No live Kubernetes deployment is configured.
- The workflow builds and scans the image on pull requests; it publishes to GHCR only after a successful push to `main`.
- The sample API is intentionally small; it exists to demonstrate the delivery pipeline rather than business functionality.

## Disclaimer

This is an educational portfolio project. It is not a production-ready deployment platform.
