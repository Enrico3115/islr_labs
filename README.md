# ISLR Labs in Python

A study repository dedicated to solving the labs and applied exercises from ***An Introduction to Statistical Learning*** (**ISLR** — Gareth James, Daniela Witten, Trevor Hastie, and Robert Tibshirani), implemented in **Python**.

## Goal

Practice and reinforce the fundamentals of statistical learning and machine learning by working through the hands-on labs and applied exercises throughout the book using the Python data science ecosystem.

## Project Structure

```text
islr_labs/
├── data/               # Datasets used in the exercises (ignored by Git)
├── models/             # Trained models and saved artifacts (.joblib)
├── notebooks/          # Jupyter notebooks with lab and exercise solutions
│   └── lab01.ipynb
├── src/                # Reusable Python helper library
│   ├── __init__.py
│   └── download_data.py
├── .gitignore          # Files and directories excluded from version control
├── README.md           # Project documentation
└── requirements.txt    # Python environment dependencies
```

> **Note:** As configured in `.gitignore`, local datasets (`data/`, `*.csv`, `*.zip`), virtual environments (`venv/`), and serialized model artifacts (`models/*.joblib`) are kept out of version control.

## Tech Stack

- **Python 3** (environment configured with Python 3.14)
- **Data manipulation & numerical computing:** `numpy`, `pandas`, `scipy`
- **Machine learning:** `scikit-learn`, `joblib`
- **Data visualization:** `matplotlib`
- **Interactive notebooks:** `jupyterlab`, `notebook`, `ipykernel`

> As you progress through the chapters, optional libraries such as `statsmodels` (statistical inference and regression summaries), `seaborn` (statistical plotting), and `ISLP` (official datasets and utilities for the Python edition) can be uncommented in `requirements.txt`.

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd islr_labs
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the datasets

You can automatically fetch the official ZIP archive from [statlearning.com/resources-python](https://www.statlearning.com/resources-python) and extract all `.csv` files directly into the `data/` directory using the helper function in `src`:

**From Python (script or notebook):**
```python
from src import download_islr_datasets

download_islr_datasets()
```

**From the terminal:**
```bash
python -c "from src import download_islr_datasets; download_islr_datasets()"
```

Or run the module directly:
```bash
python -m src.download_data
```

> By default, `download_islr_datasets()` extracts all `.csv` files into `data/` (ignoring macOS metadata files and nested archive folders). Pass `csv_only=False` (or `--include-non-csv` on the CLI) if you also want non-CSV files included in the archive (such as `Auto.data`).

### 5. Launch Jupyter

Start Jupyter Lab (or Jupyter Notebook) from the project root:

```bash
jupyter lab
```

Then open the notebooks inside the `notebooks/` folder.

## Study Progress (ISLR Chapters)

Checklist of chapters with labs and applied exercises:

- [ ] **Ch. 02** — Statistical Learning
- [ ] **Ch. 03** — Linear Regression
- [ ] **Ch. 04** — Classification
- [ ] **Ch. 05** — Resampling Methods
- [ ] **Ch. 06** — Linear Model Selection and Regularization
- [ ] **Ch. 07** — Moving Beyond Linearity
- [ ] **Ch. 08** — Tree-Based Methods
- [ ] **Ch. 09** — Support Vector Machines
- [ ] **Ch. 10** — Deep Learning
- [ ] **Ch. 11** — Survival Analysis and Censored Data
- [ ] **Ch. 12** — Unsupervised Learning
- [ ] **Ch. 13** — Multiple Testing

## References

- James, G., Witten, D., Hastie, T., & Tibshirani, R. — [*An Introduction to Statistical Learning*](https://www.statlearning.com/)
- James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. — *An Introduction to Statistical Learning with Applications in Python (ISLP)*
