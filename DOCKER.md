# Docker Setup for ExoClassify

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Build and start the application
docker-compose up --build

# Or run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down
```

Access the application at: **http://localhost:5000**

### Using Docker CLI

```bash
# Build the image
docker build -t exoclassify:latest .

# Run the container
docker run -d \
  --name exoclassify \
  -p 5000:5000 \
  -v $(pwd)/visualizations:/app/visualizations \
  exoclassify:latest

# View logs
docker logs -f exoclassify

# Stop and remove
docker stop exoclassify
docker rm exoclassify
```

## Configuration

### Port Mapping
Change the port in `docker-compose.yml`:
```yaml
ports:
  - "8080:5000"  # Access on port 8080
```

### Environment Variables
Add to `docker-compose.yml`:
```yaml
environment:
  - FLASK_ENV=production
  - MODEL_PATH=kepler_rf_planet_classifier.joblib
```

### Volume Mounts
The setup mounts:
- `./visualizations` - Persists generated visualizations
- `./kepler_rf_planet_classifier.joblib` - Pre-trained model (optional)

## Pre-training the Model

To speed up container startup, train the model before building:

```bash
# Install dependencies locally
pip install -r requirements.txt

# Train the model
python app.py

# Now build Docker image (model will be included)
docker-compose up --build
```

## Production Deployment

### Multi-stage Build
For smaller images, use `Dockerfile.prod`:

```bash
docker build -f Dockerfile.prod -t exoclassify:prod .
```

### Health Checks
The container includes health checks. Check status:

```bash
docker inspect --format='{{.State.Health.Status}}' exoclassify
```

### Resource Limits
Add to `docker-compose.yml`:

```yaml
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 2G
    reservations:
      cpus: '1'
      memory: 1G
```

## Troubleshooting

**Container exits immediately:**
```bash
docker logs exoclassify
```

**Port already in use:**
```bash
# Change port in docker-compose.yml
ports:
  - "5001:5000"
```

**Model training takes too long:**
- Pre-train the model locally before building
- Or use the entrypoint script (automatic on first run)

**Permission issues with volumes:**
```bash
# On Linux/Mac, fix permissions
chmod -R 755 visualizations/
```

## Development Mode

For development with hot reload:

```yaml
# docker-compose.dev.yml
services:
  exoclassify:
    build: .
    volumes:
      - .:/app
    environment:
      - FLASK_ENV=development
      - FLASK_DEBUG=1
    command: python flask_app.py
```

Run with:
```bash
docker-compose -f docker-compose.dev.yml up
```

## Cleaning Up

```bash
# Remove containers and images
docker-compose down --rmi all

# Remove volumes
docker-compose down -v

# Clean all Docker resources
docker system prune -a
```
