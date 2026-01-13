# ============================================================================
# FILE: Dockerfile
# ============================================================================

DOCKERFILE =
FROM python:3.14-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    postgresql-client \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create non-root user
RUN useradd -m -u 1000 cricprox && chown -R cricprox:cricprox /app
USER cricprox

# Expose port
EXPOSE 5000

# Run with gunicorn
CMD ["gunicorn", "-k", "gevent", "-w", "4", "--worker-connections", "1000", \\
     "--bind", "0.0.0.0:5000", "--access-logfile", "-", "run:app"]