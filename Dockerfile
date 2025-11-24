# Simple Dockerfile to run both Flask backend and Streamlit UI in one container (for quick testing)
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 5000 8501

# Use a small shell command to start both processes. For production prefer separate containers (see docker-compose.yml)
CMD ["/bin/sh", "-c", "python app.py & streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501"]
