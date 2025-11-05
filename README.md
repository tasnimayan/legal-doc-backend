## Setup Guide

### Prerequisite:

**Python installed v3.7+**

Follow these steps to set up and run the FastAPI project.

---

# Run With Docker

You need to have docker installed in your local machine. Otherwise follow other Step running the app.

**Make sure you docker is running.**

### 1. Build the image

docker build -t legal-doc .

### 2. Run the container

docker run -p 8000:8000 legal-doc

# Run Without Docker

### 1. Create and Activate a Virtual Environment

**Create a virtual environment:**

```bash
python -m venv .venv
```

**Activate the virtual environment:**

- **Windows PowerShell:**
  ```bash
  .venv\Scripts\Activate.ps1
  ```
- **Windows Git Bash:**
  ```bash
  source .venv/Scripts/activate
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

---

### 2. Upgrade PIP (Recomended by fastAPI documentation)

```bash
python -m pip install --upgrade pip
```

---

### 3. Check Python Path (Optional)

To verify if Python is running from virtual environment.

- **Windows:**
  ```bash
  Get-Command python
  ```
- **macOS / Linux:**
  ```bash
  which python
  ```

---

### 4. Install Project Dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Run the Project

Start the project in any way:

- **Option 1: Run directly with Python**

  ```bash
  python main.py
  ```

- **Option 2: Run using FastAPIs development server**
  ```bash
  fastapi dev main.py --host localhost
  ```

---

### 6. Deactivate the Virtual Environment

Deactivate the virtual environment when shut down:

```bash
deactivate
```

---

## API Routes
