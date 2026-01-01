# Crop_Recommendation

## How to Run in Terminal

### Quick Start (Recommended)
```powershell
cd "C:\VSCODE\crop prediction\Crop_Recommendation"
.\.venv\Scripts\python.exe app.py```
```
python -m pip install --user flask
python app.py
```

Then open your browser to: **http://127.0.0.1:5000**

### With Virtual Environment Activation
```powershell
cd "C:\VSCODE\crop prediction\Crop_Recommendation"
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python app.py
```

### Install Dependencies (if needed)
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Or install manually:
```powershell
.\.venv\Scripts\python.exe -m pip install flask scikit-learn pandas joblib numpy
```

### Stop the Server
Press **Ctrl+C** in the terminal where the app is running.

### Useful Commands
```powershell
# Check Python version in venv
.\.venv\Scripts\python.exe --version

# Check scikit-learn version
.\.venv\Scripts\python.exe -c "import sklearn; print(sklearn.__version__)"

# Open app in browser
Start-Process "http://127.0.0.1:5000"
```