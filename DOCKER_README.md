# Docker Setup for Personal Website

This guide explains how to run your personal Flask website using Docker containers.

## Prerequisites

- Docker installed on your system
- Docker Compose (usually comes with Docker Desktop)

## Quick Start

### Option 1: Using Docker Compose (Recommended)

1. **Build and run the application:**
   ```bash
   docker-compose up --build
   ```

2. **Access your website:**
   - Open your browser and go to `http://localhost:5000`
   - Your website will be running in a Docker container

3. **Stop the application:**
   ```bash
   docker-compose down
   ```

### Option 2: Using Docker directly

1. **Build the Docker image:**
   ```bash
   docker build -t personal-website .
   ```

2. **Run the container:**
   ```bash
   docker run -p 5000:5000 -v $(pwd)/projects.db:/app/projects.db personal-website
   ```

3. **Access your website:**
   - Open your browser and go to `http://localhost:5000`

## Production Setup (with Nginx)

To run with Nginx reverse proxy for production:

```bash
docker-compose --profile production up --build
```

This will start:
- Your Flask application on port 5000 (internal)
- Nginx reverse proxy on port 80 (external)
- Access your website at `http://localhost`

## Database Persistence

The SQLite database (`projects.db`) is mounted as a volume to persist data between container restarts. The database file will be created in your project directory.

## Development

For development with live reload:

```bash
# Run in development mode
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up
```

## Container Management

### View running containers:
```bash
docker-compose ps
```

### View logs:
```bash
docker-compose logs -f web
```

### Stop all services:
```bash
docker-compose down
```

### Remove everything (including volumes):
```bash
docker-compose down -v --rmi all
```

## Troubleshooting

### Port already in use
If port 5000 is already in use, modify the port mapping in `docker-compose.yml`:
```yaml
ports:
  - "5001:5000"  # Use port 5001 instead
```

### Database issues
If you encounter database issues, you can reset the database:
```bash
rm projects.db
docker-compose up --build
```

### Container won't start
Check the logs for errors:
```bash
docker-compose logs web
```

## File Structure

```
.
├── app.py                 # Main Flask application
├── DAL.py                 # Database access layer
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker image configuration
├── docker-compose.yml    # Docker Compose configuration
├── nginx.conf           # Nginx configuration (production)
├── .dockerignore        # Files to ignore in Docker build
└── static/              # Static files (CSS, images)
```

## Security Notes

- The container runs as a non-root user for security
- Database file is mounted as a volume for persistence
- Nginx configuration includes security headers
- Health checks are configured for container monitoring

## Performance

- Uses Gunicorn WSGI server for production
- Nginx provides static file serving and compression
- Configured for 2 worker processes (adjust based on your needs)
