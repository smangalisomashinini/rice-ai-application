# Use a slim Python image to keep the container size small
FROM python:3.11-slim

# Install system dependencies for OpenCV (required for image processing)
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Copy dependency file and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Ensure the startup script is executable
RUN chmod +x startup.sh

# Expose the port your Flask app uses
EXPOSE 50000

# Set the entrypoint
CMD ["./startup.sh"]