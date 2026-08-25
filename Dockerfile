# Use a lightweight Python 3.11 image as the base
FROM python:3.11-slim

# Set the working directory inside the container to /app
WORKDIR /app

# Install system dependencies required to build psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc && rm -rf /var/lib/apt/lists/*

# Copy the dependency list into the container
COPY requirements.txt .

# Install the Python dependencies specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .

# Expose port 5000 so the Flask app can accept incoming traffic
EXPOSE 5000

# Run the Flask application bound to all network interfaces
CMD ["python", "app.py"]