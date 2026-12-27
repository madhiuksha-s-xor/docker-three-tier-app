# Three-Tier Web Application Deployment Using Docker and Docker Compose

## 1. Project Overview

This project demonstrates the containerization and deployment of a three-tier Task Management web application using Docker and Docker Compose.

The application consists of three independent services:

- **Frontend:** React.js served using Nginx
- **Backend:** Python Flask REST API
- **Database:** PostgreSQL

Each service runs in a separate Docker container and communicates through a custom Docker bridge network.

The project demonstrates multi-stage Docker builds, persistent storage, container networking, service health checks, restart policies, image versioning, Docker Hub integration, monitoring, and application lifecycle management.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite, Nginx |
| Backend | Python, Flask, Gunicorn |
| Database | PostgreSQL 16 |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Image Registry | Docker Hub |
| Version Control | Git and GitHub |
| Operating System | Ubuntu Linux |
| Virtualization | Oracle VirtualBox |

## 3. Application Architecture

The application follows a three-tier architecture:

**Client Browser → Nginx/React Frontend → Flask Backend → PostgreSQL Database**

### Frontend Tier

- Serves the React application using Nginx.
- Exposes port 80 inside the container.
- Maps container port 80 to host port 8080.
- Forwards API requests to the backend.
- Uses a multi-stage Dockerfile.

### Backend Tier

- Provides REST API endpoints using Flask.
- Runs using Gunicorn.
- Communicates with PostgreSQL.
- Uses a multi-stage Dockerfile.
- Is accessible only through the internal Docker network.

### Database Tier

- Uses PostgreSQL 16.
- Stores application tasks.
- Uses a Docker named volume for persistent storage.
- Is not directly accessible from outside the Docker network.

## 4. Project Directory Structure

The repository is organized as follows:

- **frontend/**
  - Dockerfile
  - .dockerignore
  - nginx.conf
  - package.json
  - index.html
  - src/App.jsx
  - src/main.jsx
- **backend/**
  - Dockerfile
  - .dockerignore
  - app.py
  - requirements.txt
- **database/**
  - init.sql
- **compose.yaml**
- **compose.registry.yaml**
- **.env.example**
- **.gitignore**
- **README.md**

## 5. Docker Image Optimization

Multi-stage Dockerfiles are used for the frontend and backend.

### Frontend Dockerfile

The frontend uses two stages:

1. **Build stage:** Uses Node.js to install dependencies and generate production React assets.
2. **Runtime stage:** Uses Nginx Alpine to serve the generated static files.

This separates development dependencies from the runtime image.

### Backend Dockerfile

The backend also uses two stages:

1. **Builder stage:** Installs Python dependencies.
2. **Runtime stage:** Copies the installed dependencies and application code into a Python runtime image.

The backend application runs as a non-root user.

### Optimization Techniques

- Multi-stage builds
- Alpine-based frontend runtime
- Python slim base image
- Docker layer caching
- `.dockerignore` files
- Separate dependency installation layers

## 6. Docker Networking

A custom bridge network named `app-network` is configured in Docker Compose.

All three containers communicate through this network using service names.

| Service | Internal Port | Host Port |
|---|---|---|
| Frontend | 80 | 8080 |
| Backend | 5000 | Not published |
| Database | 5432 | Not published |

Only the frontend is exposed externally.

The backend communicates with the database using the hostname `database`.

Nginx forwards API requests to `backend:5000`.

## 7. Persistent Storage

PostgreSQL uses a named Docker volume called `postgres-data`.

This ensures that application data survives container stopping, restarting, and recreation.

The database initialization script creates the `tasks` table during first-time database initialization.

**Note:** Running `docker compose down -v` removes the named database volume and can permanently delete the stored application data.

## 8. Environment Configuration

Application settings are configured using environment variables.

The `.env.example` file documents the required configuration:

- `DOCKERHUB_USERNAME`
- `APP_VERSION`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

Create a local `.env` file from `.env.example` and replace the example values.

The `.env` file is excluded from Git to prevent accidental exposure of database credentials.

The frontend Nginx configuration is injected through a read-only bind mount, allowing configuration changes without rebuilding the image.

## 9. Deployment Instructions

### Prerequisites

Install:

- Docker Engine
- Docker Compose plugin
- Git

Verify installation using:

- `docker --version`
- `docker compose version`

### Clone the Repository

Clone this GitHub repository and enter the project directory.

### Configure Environment Variables

Copy `.env.example` to `.env`.

Set the correct Docker Hub username, application version, and database credentials.

### Build Docker Images

Run `docker compose build`.

This builds the frontend and backend application images using their Dockerfiles.

### Start the Application

Run `docker compose up -d`.

Docker Compose starts the database, backend, and frontend services.

### Verify Container Status

Run `docker compose ps`.

The expected result is three running containers with healthy status.

### Access the Application

Open:

**http://localhost:8080**

The Task Manager application should be displayed.

## 10. Application Features

The Task Management application supports:

1. Adding new tasks
2. Viewing existing tasks
3. Marking tasks as completed
4. Deleting tasks
5. Storing tasks in PostgreSQL

All operations are performed through the React frontend and Flask REST API.

## 11. Docker Hub Image Registry

Application images are versioned and prepared for publication to Docker Hub.

### Image Names

- `madhiuksha/task-frontend:1.0.0`
- `madhiuksha/task-backend:1.0.0`

### Push Images

Authenticate using `docker login`.

Push images using:

- `docker compose push backend`
- `docker compose push frontend`

### Registry-Based Deployment

The `compose.registry.yaml` override disables local image builds.

Pull the application images using:

`docker compose -f compose.yaml -f compose.registry.yaml pull`

Start the application using:

`docker compose -f compose.yaml -f compose.registry.yaml up -d --no-build`

This enables deployment using previously published images.

## 12. Container Health Checks

Health checks are configured for all three services.

### Database

Uses `pg_isready` to verify PostgreSQL availability.

### Backend

Calls the Flask `/health` endpoint to verify database connectivity.

### Frontend

Uses an HTTP request to the Nginx `/health` endpoint.

Docker Compose uses health-based dependencies to coordinate service startup.

## 13. Restart Policies and Failure Recovery

All three services use the restart policy:

`restart: unless-stopped`

This allows Docker to automatically restart containers after unexpected failures.

### Failure Recovery Test

1. Check container status using `docker compose ps`.
2. Identify the backend container.
3. Simulate an unexpected failure using `docker kill`.
4. Wait for Docker to restart the container.
5. Verify its status using `docker compose ps`.
6. Inspect its restart count using `docker inspect`.

This demonstrates automatic container recovery.

## 14. Container Monitoring

Docker provides built-in commands for basic monitoring.

| Command | Purpose |
|---|---|
| `docker ps` | List running containers |
| `docker compose ps` | View application services |
| `docker compose logs backend` | View backend logs |
| `docker compose logs frontend` | View frontend logs |
| `docker inspect` | Inspect container configuration and state |
| `docker stats` | Monitor CPU, memory, and network usage |
| `docker network ls` | List Docker networks |
| `docker volume ls` | List Docker volumes |

These commands help identify container failures, application errors, resource consumption, and configuration issues.

## 15. Container Lifecycle Management

The following operations are supported:

| Operation | Command |
|---|---|
| Start services | `docker compose up -d` |
| Stop services | `docker compose stop` |
| Restart services | `docker compose restart` |
| View status | `docker compose ps` |
| View logs | `docker compose logs` |
| Rebuild images | `docker compose build` |
| Remove containers | `docker compose down` |
| Pull images | `docker compose pull` |

## 16. Application Updates

Application images use version tags.

For example:

- Version 1.0.0: Initial Task Manager application
- Version 1.1.0: Updated frontend application title

### Update Procedure

1. Modify application source code.
2. Update `APP_VERSION` in `.env`.
3. Rebuild the application images.
4. Push the new version to Docker Hub.
5. Pull the updated images.
6. Recreate the application containers.
7. Verify application functionality.
8. Confirm database data remains available.

This demonstrates application updates using Docker Compose.

## 17. Troubleshooting

### Frontend Container Unhealthy

**Issue:** The frontend health check failed because Nginx was not accepting connections.

**Cause:** The bind-mounted `nginx.conf` was empty.

**Resolution:**

- Added the required Nginx server configuration.
- Validated the configuration using `nginx -t`.
- Restarted the frontend container.

### Frontend Docker Build Not Completing

**Issue:** The frontend build remained active instead of completing.

**Cause:** The Vite build script started the development server.

**Resolution:**

Changed the build script to use `vite build`.

### Docker Hub Push Access Denied

**Issue:** Docker Hub initially rejected image uploads.

**Resolution:**

Checked repository ownership, Docker Hub authentication, and image naming.

### Docker Hub Connection Reset

**Issue:** The registry connection was interrupted during image upload.

**Resolution:**

Investigated connectivity and attempted individual image uploads to reduce simultaneous network traffic.

### GitHub Push Permission Denied

**Issue:** GitHub returned HTTP 403 while pushing the repository.

**Resolution:**

Configured GitHub authentication and successfully pushed the project.

## 18. Assignment Requirements

| Requirement | Implementation |
|---|---|
| Separate frontend, backend, and database containers | Docker Compose services |
| Custom Dockerfiles | Frontend and backend Dockerfiles |
| Multi-stage builds | Node.js/Nginx and Python build stages |
| Custom Docker network | `app-network` |
| Only frontend externally accessible | Host port 8080 |
| Persistent database storage | PostgreSQL named volume |
| Runtime configuration | Environment variables and bind mounts |
| Service dependencies | Health-based `depends_on` |
| Health checks | Frontend, backend, and database |
| Restart policies | `unless-stopped` |
| Image versioning | Versioned Docker image tags |
| Image registry | Docker Hub |
| Monitoring | Logs, inspect, and stats |
| Failure recovery | Container restart demonstration |
| Application updates | Versioned rebuild and redeployment |
| Source control | GitHub repository |

## 19. Conclusion

This project demonstrates the deployment and management of a containerized three-tier web application using Docker and Docker Compose.

The implementation covers container isolation, networking, image optimization, persistent storage, runtime configuration, health monitoring, failure recovery, registry-based deployment, and application lifecycle operations.

The project provides practical experience with Docker-based application deployment and DevOps workflows.

---

**Project Author:** Madhiuksha S

**Repository:** docker-three-tier-app
