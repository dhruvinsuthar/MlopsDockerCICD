#Base image with Python
FROM python:3.9

# Set working directory inside container
WORKDIR /app

# Copy files
COPY serve.py /app
COPY requirements.txt /app

# Install dependencies
RUN pip install-no-cache-dir -r requirements.txt

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI app
CMD ['uvicorn','server:app','--host','0.0.0.0','--port','8000']
