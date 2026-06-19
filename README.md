# AI HTML Translation Platform

Production-grade AI-powered HTML Translation Platform.

## Documentation
- [Specification](./spec.md)

## Usage Instructions

### 1. Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

### 2. Starting the Platform
Start all services (API, Worker, Streamlit, Database, Redis, Qdrant, MinIO) in the background:

```bash
docker compose -f docker/docker-compose.yml up -d
```

### 3. API Usage
- **Base URL:** `http://localhost:8000/api/v1`
- **Interactive Documentation:** `http://localhost:8000/docs`

#### Authentication
1. Go to `http://localhost:8000/docs`.
2. Click **Authorize** and enter:
    - **Username:** `user`
    - **Password:** `password`
3. Click **Authorize** to generate a JWT token.

#### Uploading Documents
Use the `POST /documents/upload` endpoint in Swagger UI to upload HTML files for translation.

### 4. Running Tests
To run the automated test suite (requires Python virtual environment):

```bash
# Setup
source venv/bin/activate
pip install -r requirements.txt

# Run all tests
pytest tests/
```

### 5. Automated Translation Workflow
You can test the end-to-end translation and caching logic using the provided scripts:

```bash
# Generate translated output
python3 scripts/run_translation_test.py

# Compare output with expected result
python3 scripts/compare_outputs.py
```
