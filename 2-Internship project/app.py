import pandas as pd
import plotly.express as px
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="SkyCity Auckland Restaurant Analytics",
    page_icon="🍽️",
    layout="wide",
)

st.title(
    "🍽️ SkyCity Auckland Restaurants & Bars — Order Channel & Market Share"
    " Analytics"
)
st.markdown(
    "**Internship Project Deliverable:** Interactive Streamlit Web Application"
)


# Load Dataset
@st.cache_data
def load_data():
  df = pd.read_csv("SkyCity Auckland Restaurants & Bars.csv")
  df["Total_Aggregator_Orders"] = df["UberEatsOrders"] + df["DoorDashOrders"]
  df["Aggregator_Dependence"] = (
      df["Total_Aggregator_Orders"] / df["MonthlyOrders"]
  )
  df["Diversification_Score"] = 1 - (
      df["InStoreShare"] ** 2
      + df["UE_share"] ** 2
      + df["DD_share"] ** 2
      + df["SD_share"] ** 2
  )
  return df


df = load_data()

# --- SIDEBAR CONTROLS ---
st.sidebar.header("🔍 Filter Controls")
subregions = ["All"] + sorted(df["Subregion"].dropna().unique().tolist())
sel_subregion = st.sidebar.selectbox("Select Subregion", subregions)

cuisines = ["All"] + sorted(df["CuisineType"].dropna().unique().tolist())
sel_cuisine = st.sidebar.selectbox("Select Cuisine Type", cuisines)

segments = ["All"] + sorted(df["Segment"].dropna().unique().tolist())
sel_segment = st.sidebar.selectbox("Select Business Segment", segments)

# Filter Data
filtered_df = df.copy()
if sel_subregion != "All":
  filtered_df = filtered_df[filtered_df["Subregion"] == sel_subregion]
if sel_cuisine != "All":
  filtered_df = filtered_df[filtered_df["CuisineType"] == sel_cuisine]
if sel_segment != "All":
  filtered_df = filtered_df[filtered_df["Segment"] == sel_segment]

# --- MODULE 1: CHANNEL MIX & VOLUME OVERVIEW ---
st.subheader("📊 Channel Mix Overview & Market Share")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Monthly Orders", f"{filtered_df['MonthlyOrders'].sum():,.0f}")
c2.metric(
    "Avg In-Store Share",
    f"{filtered_df['InStoreShare'].mean()*100:.1f}%",
)
c3.metric(
    "Avg Aggregator Reliance",
    f"{filtered_df['Aggregator_Dependence'].mean()*100:.1f}%",
)
c4.metric(
    "Operational Resilience Score",
    f"{filtered_df['Diversification_Score'].mean():.2f}",
)

st.markdown("---")

# --- MODULE 2: GEOGRAPHIC & CUISINE PATTERNS ---
col_left, col_right = st.columns(2)

with col_left:
  st.subheader("🗺️ Geographic Subregion Channel Preference")
  sub_vol = (
      filtered_df.groupby("Subregion")[
          [
              "InStoreOrders",
              "UberEatsOrders",
              "DoorDashOrders",
              "SelfDeliveryOrders",
          ]
      ]
      .sum()
      .reset_index()
  )
  sub_melt = sub_vol.melt(
      id_vars="Subregion", var_name="Channel", value_name="Orders"
  )
  fig_geo = px.bar(
      sub_melt,
      x="Subregion",
      y="Orders",
      color="Channel",
      barmode="group",
      title="Order Volume by Subregion & Channel",
  )
  st.plotly_chart(fig_geo, use_container_width=True)

with col_right:
  st.subheader("🍕 Cuisine vs. Channel Mix Patterns")
  cui_vol = (
      filtered_df.groupby("CuisineType")[
          [
              "InStoreOrders",
              "UberEatsOrders",
              "DoorDashOrders",
              "SelfDeliveryOrders",
          ]
      ]
      .sum()
      .reset_index()
  )
  cui_melt = cui_vol.melt(
      id_vars="CuisineType", var_name="Channel", value_name="Orders"
  )
  fig_cui = px.bar(
      cui_melt,
      x="CuisineType",
      y="Orders",
      color="Channel",
      barmode="group",
      title="Channel Distribution by Cuisine",
  )
  st.plotly_chart(fig_cui, use_container_width=True)

st.markdown("---")

# --- MODULE 3: CHANNEL DEPENDENCY RISK INDICATOR PANEL ---
st.subheader("⚠️ Channel Dependency Risk Indicator Panel")
risk_df = filtered_df[filtered_df["Aggregator_Dependence"] >= 0.70]

r1, r2 = st.columns([1, 2])
with r1:
  st.error(f"High-Risk Branches (≥70% Aggregator Share): {len(risk_df)}")
  st.success(
      f"Balanced / Resilient Branches: {len(filtered_df) - len(risk_df)}"
  )
  st.info(
      "Note: Restaurants exceeding 70% reliance face severe commission pressure"
      " affecting net profitability."
  )

with r2:
  if not risk_df.empty:
    st.dataframe(
        risk_df[[
            "RestaurantID",
            "RestaurantName",
            "Subregion",
            "CuisineType",
            "Aggregator_Dependence",
            "UberEatsNetProfit",
            "DoorDashNetProfit",
        ]].style.format({
            "Aggregator_Dependence": "{:.1%}",
            "UberEatsNetProfit": "${:,.2f}",
            "DoorDashNetProfit": "${:,.2f}",
        }),
        use_container_width=True,
    )
  else:
    st.success("No high-risk restaurants found in the current filter selection.")