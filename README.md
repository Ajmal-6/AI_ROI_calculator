 AI ROI Calculator

A lightweight toolbox that quantifies the business impact of introducing an AI solution in a mid‑sized organization.  
The project ships three artefacts that together fulfill the **AI ROI Calculator** assignment:


### Key calculations

- **Monthly manual cost** = employees × hours × hourly‑rate  
- **Annual manual cost** = monthly × 12  
- **AI cost** = one‑time implementation + 12 × (monthly cloud + API + maintenance)  
- **ROI %** = ((Annual Manual − Annual AI) / Annual AI) × 100  
- **Pay‑back (months)** = Implementation / (Annual Savings / 12)

Three scenarios (Best, Expected, Worst) are simulated by applying multipliers to the base assumptions.

### Quick start (Python)


git clone https://github.com/<your‑username>/ai_roi_calculator.git
cd ai_roi_calculator

# 2️⃣ Create a virtual environment
python -m venv .venv
.\.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux

# 3️⃣ Install dependencies
pip install pandas   # (jinja2 optional for styled tables)

# 4️⃣ Run the script
python ai_roi_calculator.py