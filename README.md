# Docker Assignment

A collection of hands-on exercises exploring Docker and its role in building, running, and managing containerized applications.

## Work & Experiments

**01 — Docker Basics**

Worked with images and containers, explored container lifecycle operations, inspected running containers, and practiced using Docker CLI commands.

**02 — Building Images**

Built a static website served through Nginx and containerized a Python Flask application using custom Dockerfiles. Also explored image layers, build caching, and `.dockerignore`.

**03 — Storage & Persistence**

Experimented with container storage, named volumes, and bind mounts. Tested data persistence across container removal and explored volume backup.

**04 — Networking**

Configured default and custom bridge networks, tested communication between containers, and connected to a MySQL database running in a separate container.

**05 — Multi-container Applications**

Used Docker Compose to build a Flask and Redis application with a visit counter. Configured service communication, environment variables, healthchecks, and persistent storage.

## Tools Used

Docker · Docker Compose · Python · Flask · Redis · MySQL · Nginx · Ubuntu (WSL)

## Project Structure

```text
docker-assignment-aafrin/
│
├── part2/
│   ├── static-site/
│   │   ├── Dockerfile
│   │   └── index.html
│   │
│   └── python-app/
│       ├── Dockerfile
│       ├── app.py
│       ├── requirements.txt
│       └── .dockerignore
│
├── part5/
│   ├── task5-1/
│   │   └── compose.yaml
│   │
│   ├── web/
│   │   ├── Dockerfile
│   │   ├── app.py
│   │   └── requirements.txt
│   │
│   ├── compose.yaml
│   └── .env.example
│
├── .gitignore
└── README.md
```

## Running the Applications

Make sure Docker and Docker Compose are installed.

### 1. Static Website (Part 2)

Navigate to the static website directory:

```bash
cd part2/static-site
```

Build the image and run the container:

```bash
docker build -t aafrinfa/static-site:v1 .
docker run -d --name static-site -p 8081:80 aafrinfa/static-site:v1
```

Access the website at [http://localhost:8081](http://localhost:8081).

### 2. Flask Application (Part 2)

Navigate to the Flask application directory:

```bash
cd part2/python-app
```

Build the image and run the container:

```bash
docker build -t aafrinfa/flask-app:v1 .
docker run -d --name flask-app -p 5000:5000 aafrinfa/flask-app:v1
```

Access the application at [http://localhost:5000](http://localhost:5000).

### 3. Flask and Redis Application (Part 5)

Navigate to the Part 5 directory:

```bash
cd part5
```

Create the environment file:

```bash
cp .env.example .env
```

Build and start the services:

```bash
docker compose up -d --build
```

Access the application at [http://localhost:5000](http://localhost:5000).

The visit counter increments on every refresh, with Redis storing the count.

To stop the application:

```bash
docker compose down
```

To remove the persistent volume data as well:

```bash
docker compose down -v
```

## What I Learned

Working through these exercises helped me understand how Docker images, containers, storage, and networks work together. Building and running applications with Dockerfiles and Compose gave me a clearer picture of how containerized services are developed and managed.

---

Screenshots, observations, and answers to the assignment questions are included in the submission report.
