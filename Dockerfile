FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/

# Health check
# Simple check that Python is working - in production, this could call a health endpoint
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import sys; sys.exit(0)"

# Run application
# Note: We're inside /app, and src/ is copied to /app/src/
# So we run the app.py file directly
CMD ["python", "src/submagic_composio/app.py"]

