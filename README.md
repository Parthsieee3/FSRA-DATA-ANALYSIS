📊 FSRA Financial Data Analytics Dashboard

📌 Project Overview

This project is an interactive Financial Data Analytics Dashboard built using Python and Streamlit to analyze financial transactions and regulatory-focused datasets.
The dashboard enables users to explore transaction trends, payment delays, risk indicators, and financial performance metrics through interactive visualizations.

The system is designed to support data-driven decision-making and demonstrates strong practices in data engineering, analytics, Agile development, and version control.

🎯 Project Objectives

Analyze financial transaction patterns and trends

Identify payment delays and potential risk signals

Visualize financial KPIs interactively

Apply Agile Scrum principles using Taiga

Demonstrate clean GitHub collaboration and workflow discipline

🧱 Project Structure
FSRA_Project_Enhanced_Bundle/
│
├── dashboard/
│   ├── streamlit_app.py
│   └── pages/
│       ├── 1_Overview.py
│       ├── 2_Transaction_Analysis.py
│       ├── 3_Payment_Trends.py
│       └── 4_Payment_Delays.py
│
├── src/
│   ├── cleaning.py
│   ├── analysis.py
│   └── visualization.py
│
├── data/
│   └── financial_transactions.csv
│
├── requirements.txt
├── README.md
└── .gitignore

📊 Dashboard Features
🔹 Financial Overview

Total transactions and amounts

Average transaction values

High-level financial KPIs

🔹 Transaction Analysis

Distribution of transaction amounts

Category-wise and time-based analysis

Trend identification

🔹 Payment Trends

Daily and monthly payment behavior

Trend lines for inflows and outflows

Comparative analysis

🔹 Payment Delays & Risk Indicators

Delayed vs on-time payments

Risk signals and anomalies

Summary insights for compliance review

🔹 Interactive Visualizations

Dynamic Plotly charts

User-controlled filters

Drill-down analysis

⚙️ Technologies Used

Python 3.10+

Streamlit – Interactive dashboard

Pandas & NumPy – Data manipulation

Matplotlib & Seaborn – Statistical visualization

Plotly – Interactive charts

Scikit-learn – Predictive analytics (optional extension)

🚀 How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/Parthsieee3/FSRA-DATA-ANALYSIS.git
cd FSRA-DATA-ANALYSIS

2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Streamlit App
streamlit run dashboard/streamlit_app.py


👉 If Streamlit is not recognized:

python -m streamlit run dashboard/streamlit_app.py

🧪 Testing & Code Quality

Modular functions for data loading, cleaning, and analysis

Clear separation of concerns

Reusable and readable code

Error handling for missing or inconsistent data

🧠 Agile Project Management

Product backlog and sprints managed using Taiga

Well-defined user stories with acceptance criteria

Two sprint cycles executed

Continuous integration via GitHub

Feature branches and Pull Requests used
