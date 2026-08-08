# Application Security Project
# Secure Cloud Application

A Dockerized Flask application built as a practical cloud-security learning project.

## Current Features

* Flask web application
* Docker containerization
* Docker image built with BuildKit/buildx
* Health-check endpoint
* Input validation
* Git/GitHub version control

## Project Structure

```text
secure-cloud-application/
├── app/
│   └── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Requirements

* Python 3
* Docker
* Git

## Run with Docker

Build the image:

```bash
docker buildx build --tag secure-cloud-application --load .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name secure-cloud-app secure-cloud-application
```

Check the running container:

```bash
docker ps
```

## Test the Application

Health check:

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{"status":"healthy"}
```

Test the greeting endpoint:

```bash
curl "http://localhost:5000/greet?name=Ahmad"
```

Expected response:

```json
{"message":"Hello, Ahmad!"}
```

## Input Validation

The `/greet` endpoint validates user input.

It rejects requests when:

* The `name` parameter is missing.
* The `name` parameter exceeds 50 characters.

Example:

```bash
curl http://localhost:5000/greet
```

Expected response:

```json
{"error":"Name is required"}
```

## Development Workflow

The application is developed in Python using Flask and packaged with Docker.

```text
Python
   ↓
Flask
   ↓
Docker Image
   ↓
Docker Container
   ↓
Application
```

Changes are tracked with Git and pushed to GitHub.

## Security Focus

This project is being developed incrementally with a focus on cloud and application security.

Current security practice:

* Basic input validation

Future security work will be added as the application develops.

## Status

**Current status:** Flask application containerized and running with basic input validation.

This project is intended as a practical learning project for application security, Docker, cloud security, and DevSecOps concepts.

