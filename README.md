# skycity-auckland-restaurant-analytics
An end-to-end data analytics project and interactive Streamlit web application evaluating order channel performance, aggregator reliance, and market share for SkyCity Auckland Restaurants &amp; Bars.

# 🍽️ SkyCity Auckland Restaurants & Bars — Order Channel & Market Share Analytics

An executive-level data analytics project and interactive web application evaluating order channel performance, aggregator reliance risks, and geographic market share across Auckland.

---

## 🚀 Project Overview
This project investigates order dynamics for restaurants and bars across Auckland, analyzing the shift between traditional in-store ordering and digital delivery aggregators (Uber Eats, DoorDash, and Self-Delivery). Using a comprehensive dataset of 1,696 records, the analysis identifies high-risk aggregator dependence and evaluates operational resilience.

## 🛠️ Tech Stack
* **Language & Analysis:** Python (Pandas, NumPy, Matplotlib, Seaborn)
* **Interactive Dashboard:** Streamlit, Plotly
* **Database & Querying:** MySQL Workbench (Relational modeling, CTEs, window functions)
* **Environment:** Jupyter Notebook, Visual Studio Code, Git & GitHub

---

## 📊 Key Analytical Modules
1. **Data Validation & Consistency Checks:** Verified volume integrity, channel percentages, and identified outliers.
2. **Channel Volume & Market Share:** Aggregated orders by channel, subregion, cuisine, and business segment to determine overall market dominance.
3. **Geographic Channel Preferences:** Compared urban (Central Auckland) vs. suburban (North Shore, West Auckland) ordering behaviors.
4. **Cuisine & Segment Patterns:** Analyzed channel mix across various food categories (e.g., Burgers, Pizza) and business segments (Cafes, QSRs).
5. **Dependency Risk Identification:** Flagged high-risk restaurant branches exceeding the **70% single-aggregator reliance threshold** and assessed their net profitability impact.

---

## 🖥️ Interactive Streamlit Dashboard
The repository includes a fully interactive web application (`app.py`) featuring:
* Real-time sidebar filters for Subregions, Cuisine Types, and Business Segments.
* Dynamic KPIs tracking Total Monthly Orders, In-Store Share, Aggregator Reliance, and Resilience Scores.
* Automated Risk Indicator panels highlighting vulnerable locations.

### How to Run Locally:
1. Clone the repository:
   ```bash
   git clone [https://github.com/Neeraj-vaidya-03/skycity-auckland-restaurant-analytics.git](https://github.com/Neeraj-vaidya-03/skycity-auckland-restaurant-analytics.git)
