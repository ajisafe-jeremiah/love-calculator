
# Love Calculator - Docker Assignment

## Application Description

Love Calculator is a simple Flask web application that
calculates love compatibility between two names.

Users can enter two names, receive a compatibility
percentage and view recent calculation history.

The application uses SQLite to store calculation
records persistently.

## Technologies Used

- Python 3.12
- Flask
- SQLite
- Docker
- Docker Compose

## Project Structure

love-calculator/
- app.py
- requirements.txt
- Dockerfile
- compose.yaml
- README.md
- screenshots/

## How to Build and Run

Build and start the application:

```bash
docker compose up --build -d
```

Access the application:

http://localhost:5000

Check running containers:

```bash
docker compose ps
```

Stop the application:

```bash
docker compose down
```

## Docker Volume

The application uses a named Docker volume called
love-data.

The volume is mounted at /data inside the container.

SQLite stores calculation records in this directory.
This ensures that application data survives container
restarts and recreation.

## Docker Networking

Docker Compose creates a bridge network called
love-network.

The application container is connected to this
network, allowing communication with other services
added to the same network.

## Docker Compose Services

The project defines one service:

- love-calculator: Runs the Flask application.

It also defines:
- love-data: Persistent storage volume.
- love-network: Application network.

## Docker Hub Repository

[Docker Hub Repository](https://hub.docker.com/r/jbl24/love-calculator-love-calculator)

## GitHub Repository

[Github Repository](https://github.com/ajisafe-jeremiah/love-calculator.git)

## Screenshots

See the screenshots folder for evidence of:

- Application build
- Docker images
- Docker Hub repository
- Docker volumes
- Docker network
- Docker Compose containers running

## Assignment Questions

### 1. How did you use Docker volumes?

I created a named Docker volume called love-data
and mounted it to /data inside the application
container. SQLite stores calculation records there,
ensuring data persistence even when containers
are restarted or recreated.

### 2. How did you configure Docker networking?

I configured a custom bridge network called
love-network in Docker Compose and connected
the application container to it.

### 3. What services did you define in Docker Compose?

I defined one service called love-calculator,
which builds and runs the Flask application.
I also configured a persistent volume and
a custom bridge network.

### 4. What did you learn from this assignment?

I learned how to containerise a Python application,
build Docker images, configure persistent storage,
manage container networking, use Docker Compose
and publish Docker images to Docker Hub.
