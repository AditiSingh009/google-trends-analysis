# 📊 Google Trends Analysis – Tech Companies (Google, Amazon, Microsoft)

This project analyzes **Google Trends data** for the top three tech giants – **Google, Amazon, and Microsoft** – and provides an **interactive Streamlit dashboard** to explore the insights.

---

# 📊 Google Trends Analysis – Tech Companies (Google, Amazon, Microsoft)

Analyze Google search trends using **PyTrends** and explore results in an interactive **Streamlit** dashboard.

---

## 🚀 Features
- Pulls Google Trends data via **PyTrends**
- Saves tidy CSVs:
  - `interest_over_time.csv`
  - `interest_by_region.csv`
  - `related_queries.csv`
  - `quick_stats.csv`
  - `interest_over_time_monthly.csv` ✅ (monthly resampled averages)
- Generates related query plots (PNG) per company
- Streamlit dashboard with:
  - Search interest over time
  - Interest by region (Top 10)
  - Related queries (Top 10)
  - Quick statistics summary
  - Monthly average trends

---

## 📂 Project Structure
google-trends-analysis/
├── outputs/
│   ├── interest_over_time.csv
│   ├── interest_by_region.csv
│   ├── related_queries.csv
│   ├── quick_stats.csv
│   ├── interest_over_time_monthly.csv
│   └── related_queries_plots/
│       ├── Google_related_queries.png
│       ├── Amazon_related_queries.png
│       └── Microsoft_related_queries.png
├── dashboard.py             # Streamlit dashboard
├── data_collection.ipynb    # Jupyter notebook for data collection
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation


## ⚙️ Installation & Usage

1. Open this project in your local machine.
2. Install dependencies:
   pip install -r requirements.txt
3. Run the data collection script to generate/update CSVs:
   # Notebook
     jupyter notebook data_collection.ipynb
   # OR Script (if converted)
     python data_collection.py
4. Start the dashboard:
   streamlit run dashboard.py


🔧 Notes

-Monthly averages can be precomputed in interest_over_time_monthly.csv or calculated on the fly.

-Internet connection required when collecting data (PyTrends fetches Google Trends data).

-All visualizations use Matplotlib, Seaborn, and Streamlit.

🛠️ Tech Stack

-Python 3.11

-Pandas, NumPy

-Matplotlib, Seaborn

-Streamlit

-PyTrends

👩‍💻 Author

Aditi Ajaykumar Singh