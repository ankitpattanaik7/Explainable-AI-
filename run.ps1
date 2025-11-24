# run.ps1 — helper to start the Flask backend and Streamlit UI on Windows
# Usage: Open PowerShell in project root and run: .\run.ps1

# Activate venv if present
if (Test-Path .\.venv\Scripts\Activate.ps1) {
    Write-Host "Activating virtual environment..."
    & ".\.venv\Scripts\Activate.ps1"
} else {
    Write-Host "Warning: virtual environment not found at .\.venv. Make sure to create/activate one if needed."
}

# Start Flask backend in a new window
Write-Host "Starting Flask backend (app.py) in a new window..."
Start-Process -FilePath (Resolve-Path ".\.venv\Scripts\python.exe").Path -ArgumentList "app.py" -WindowStyle Normal

# Start Streamlit in a new window
Write-Host "Starting Streamlit UI in a new window..."
Start-Process -FilePath (Resolve-Path ".\.venv\Scripts\python.exe").Path -ArgumentList "-m streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501" -WindowStyle Normal

Write-Host "Launched backend and Streamlit. Backend: http://localhost:5000  Streamlit: http://localhost:8501"