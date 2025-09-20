# Dockerfile for Vulnerable Demo Server
# This creates a containerized server that's intentionally vulnerable to DDoS attacks

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (if any needed)
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy the vulnerable server script
COPY vulnerable_server.py .

# Create a non-root user for better security practices
# (even though this server is intentionally vulnerable)
RUN useradd --create-home --shell /bin/bash appuser && \
    chown -R appuser:appuser /app
USER appuser

# Expose the default port
EXPOSE 8080

# Health check to ensure the server is running
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/stats')" || exit 1

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Default command to run the vulnerable server
CMD ["python", "vulnerable_server.py", "--host", "0.0.0.0", "--port", "8080"]
