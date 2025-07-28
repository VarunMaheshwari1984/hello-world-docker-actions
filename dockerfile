# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV APP_VERSION=1.0.0

# Create non-root user for security
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Copy the Python application
COPY app.py .

# Change ownership of the app directory
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Command to run the application
CMD ["python", "app.py"]

# Add labels for better maintainability
LABEL maintainer="your-email@example.com"
LABEL version="1.0.0"
LABEL description="Simple Hello World Python application"