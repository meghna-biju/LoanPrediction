# 🏦 Loan Default Prediction

Predicts whether a loan applicant will repay or default using a pre-trained **LightGBM** model, served via a **Flask** REST API with a **Vue 3** frontend.

---

## 📁 Project Structure

```
loan_prediction/
├── back_end/
│   ├── main.py            # Flask API server
│   ├── model.txt          # Pre-trained LightGBM model
│   └── requirements.txt   # Python dependencies
└── front_end/
    └── index.html         # Vue 3 single-file UI (no build step needed)
```

---

## 🚀 How to Run

### Step 1 – Prerequisites

Make sure you have **Python 3.8+** installed.

```bash
python --version
```

---

### Step 2 – Set Up a Virtual Environment (recommended)

```bash
cd back_end
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

---

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4 – Start the Flask Backend

```bash
python main.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

Leave this terminal running.

---

### Step 5 – Open the Frontend

Open a **new terminal** (keep Flask running) and open the HTML file directly in your browser:

**Windows:**
```bash
start front_end/index.html
```

**macOS:**
```bash
open front_end/index.html
```

**Linux:**
```bash
xdg-open front_end/index.html
```

Or simply drag `front_end/index.html` into your browser.

> The frontend loads Vue 3 from CDN — **no npm/build step needed**.

---

## 🧪 Testing the API Directly

You can test the backend without the UI using `curl`:

```bash
curl -X POST http://127.0.0.1:5000 \
  -H "Content-Type: application/json" \
  -d '{
    "Gender": "Male",
    "Married": "Yes",
    "Dependents": "0",
    "Education": "Graduate",
    "Self_employed": "No",
    "ApplicantIncome": 5000,
    "CoapplicantIncome": 1500,
    "LoanAmount": 150,
    "Loan_Amount_Term": 360,
    "Credit_History": 1,
    "Property_Area": "Urban"
  }'
```

Expected response:
```json
{"result": 0.87}
```

A `result` ≥ 0.5 → **Accepted**, < 0.5 → **Refused**.

---

## 🔧 Bugs Fixed from Original

| File | Issue | Fix |
|------|-------|-----|
| `back_end/main.py` | `LoanAmount` was never used — `Loan_Amount_Term` was passed twice | Corrected feature vector |
| `back_end/requirements.txt` | Old pinned versions (Flask 1.1.2, lightgbm 3.3.3) incompatible with Python 3.10+ | Updated to Flask 3.0.3, lightgbm 4.3.0 |
| `front_end/index.html` | Loaded `./vue.js` locally (file missing) | Switched to Vue 3 CDN |
| `front_end/index.html` | API URL was `http://127.0.1:5000` (typo — missing octet) | Fixed to `http://127.0.0.1:5000` |
| `front_end/index.html` | Vue 2 syntax; no loading/error states | Upgraded to Vue 3 `createApp`, added loading + error handling |
