
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="INSIGHT EDGE",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #07121f 0%, #0b1f33 100%);
        color: #eaf4ff;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #081726 0%, #0f2740 100%);
        border-right: 1px solid rgba(130, 190, 255, 0.15);
    }
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 1.2rem;
    }
    .hero-card {
        background: linear-gradient(135deg, rgba(18, 74, 130, 0.88), rgba(9, 148, 193, 0.62));
        border: 1px solid rgba(150, 210, 255, 0.16);
        border-radius: 22px;
        padding: 1.3rem 1.4rem;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.25);
        margin-bottom: 1rem;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.2rem;
    }
    .hero-sub {
        font-size: 1rem;
        color: #d5ebff;
    }
    .section-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #dff1ff;
        margin: 0.2rem 0 0.8rem 0;
    }
    .mini-card {
        background: linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0.03));
        border: 1px solid rgba(145, 205, 255, 0.12);
        border-radius: 18px;
        padding: 0.9rem 1rem;
        margin-bottom: 0.5rem;
    }
    .small-label {
        color: #a8c9e8;
        font-size: 0.86rem;
        margin-bottom: 0.25rem;
    }
    .big-number {
        color: #ffffff;
        font-size: 1.8rem;
        font-weight: 800;
        line-height: 1.1;
    }
    .insight-box {
        background: rgba(61, 168, 255, 0.08);
        border-left: 4px solid #3da8ff;
        padding: 0.95rem 1rem;
        border-radius: 10px;
        color: #e9f6ff;
        margin-top: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def chart_layout(fig, title=None):
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font=dict(color="#eaf4ff"),
        margin=dict(l=20, r=20, t=50, b=20),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(showgrid=False, color="#dcecff")
    fig.update_yaxes(gridcolor="rgba(220,236,255,0.12)", color="#dcecff")
    return fig

def score_badge(score):
    if score >= 80:
        return "Low Risk"
    if score >= 60:
        return "Moderate Risk"
    return "High Risk"

def calculate_project_metrics(budget, timeline, demand_growth, inflation, contractor_count, safety_index, sustainability_push):
    cost_overrun = min(95, max(5, 18 + (timeline * 0.55) + (inflation * 1.25) - (contractor_count * 1.8)))
    success_score = max(35, min(98, 82 + (demand_growth * 0.35) - (inflation * 0.9) - (timeline * 0.3) + (safety_index * 0.12)))
    stability_score = max(30, min(96, 88 - (inflation * 0.8) - (timeline * 0.22) + (contractor_count * 1.7)))
    sustainability_score = max(25, min(99, 54 + (sustainability_push * 0.55) + (safety_index * 0.18)))
    roi_score = max(20, min(95, 58 + (demand_growth * 0.75) - (budget * 0.08) - (inflation * 0.55) + (sustainability_push * 0.18)))
    waste_risk = max(5, min(90, 42 + (timeline * 0.42) - (safety_index * 0.15)))
    return {
        "cost_overrun": round(cost_overrun, 1),
        "success_score": round(success_score, 1),
        "stability_score": round(stability_score, 1),
        "sustainability_score": round(sustainability_score, 1),
        "roi_score": round(roi_score, 1),
        "waste_risk": round(waste_risk, 1),
    }

def make_forecast_data(base_demand):
    years = list(range(2025, 2031))
    growth_curve = [0.0, 0.07, 0.13, 0.19, 0.26, 0.34]
    values = [round(base_demand * (1 + g), 1) for g in growth_curve]
    return pd.DataFrame({"Year": years, "Housing Demand Index": values})

def make_site_data(demand_growth, inflation):
    base = pd.DataFrame(
        {
            "City": ["Lagos", "Abuja", "Port Harcourt", "Ibadan", "Kano"],
            "Latitude": [6.5244, 9.0765, 4.8156, 7.3775, 12.0022],
            "Longitude": [3.3792, 7.3986, 7.0498, 3.9470, 8.5919],
            "Base Score": [86, 82, 76, 72, 68],
            "Base ROI": [23, 21, 18, 17, 15],
        }
    )
    base["Site Score"] = (base["Base Score"] + demand_growth * 0.3 - inflation * 0.15).round(1)
    base["Investment ROI %"] = (base["Base ROI"] + demand_growth * 0.12 - inflation * 0.08).round(1)
    return base[["City", "Latitude", "Longitude", "Site Score", "Investment ROI %"]].sort_values("Site Score", ascending=False)

def make_risk_data(inflation):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
    steel = [100 + inflation * 0.9, 104 + inflation, 106 + inflation * 1.05, 109 + inflation * 1.12, 113 + inflation * 1.2, 117 + inflation * 1.28, 121 + inflation * 1.35, 126 + inflation * 1.42]
    cement = [95 + inflation * 0.75, 97 + inflation * 0.82, 99 + inflation * 0.88, 101 + inflation * 0.95, 103 + inflation * 1.02, 106 + inflation * 1.08, 109 + inflation * 1.14, 112 + inflation * 1.2]
    return pd.DataFrame({"Month": months, "Steel": steel, "Cement": cement})

def make_inventory_data(project_scale):
    return pd.DataFrame(
        {
            "Material": ["Cement", "Steel", "Sand", "Blocks", "Paint"],
            "Stock Level": [420, 310, 520, 260, 140],
            "Reorder Level": [200, 180, 220, 150, 80],
            "Predicted Usage": [round(v * (0.55 + project_scale / 200), 1) for v in [420, 310, 520, 260, 140]],
        }
    )

def make_waste_data(timeline):
    weeks = [f"Week {i}" for i in range(1, 9)]
    baseline = np.array([12, 14, 11, 16, 15, 13, 10, 9], dtype=float)
    adjusted = baseline + (timeline - 18) * 0.18
    return pd.DataFrame({"Week": weeks, "Waste Tons": np.round(adjusted, 1)})

def make_safety_data(safety_index):
    incident_factor = max(0.5, (100 - safety_index) / 55)
    base = np.array([18, 10, 8, 6, 4], dtype=float) * incident_factor
    return pd.DataFrame(
        {
            "Category": ["PPE Violation", "Fall Risk", "Equipment Issue", "Electrical", "Fire Risk"],
            "Incidents": np.round(base, 1),
        }
    )

def make_carbon_data(sustainability_push):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    reduction = sustainability_push * 0.7
    carbon = [420 - reduction * 0.4, 405 - reduction * 0.6, 390 - reduction * 0.8, 378 - reduction, 360 - reduction * 1.15, 345 - reduction * 1.28]
    water = [210 - reduction * 0.25, 208 - reduction * 0.3, 199 - reduction * 0.35, 190 - reduction * 0.42, 180 - reduction * 0.48, 172 - reduction * 0.54]
    return pd.DataFrame({"Month": months, "Carbon tCO2e": np.round(carbon, 1), "Water Waste KL": np.round(water, 1)})

def make_technology_data():
    return pd.DataFrame(
        {
            "Technology": ["Modular Build", "Green Concrete", "IoT Sensors", "Digital Twin", "Smart Parking"],
            "Adoption Score": [82, 74, 79, 69, 65],
        }
    )

def top_recommendation(site_df):
    row = site_df.sort_values("Site Score", ascending=False).iloc[0]
    return row["City"], row["Site Score"], row["Investment ROI %"]

st.sidebar.title("🏗️ INSIGHT EDGE")
st.sidebar.caption("AI-Based Predictive Construction & Development System")

page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard Overview",
        "Market & Opportunity Intelligence",
        "Project Planning & Risk Engine",
        "Construction Operations System",
        "Sustainability Intelligence",
        "Smart Building Optimisation",
        "Future Technology Advisor",
    ],
)

st.sidebar.markdown("---")
st.sidebar.subheader("Scenario Controls")
project_name = st.sidebar.text_input("Project Name", "Emerald Heights Estate")
city = st.sidebar.selectbox("Target City", ["Lagos", "Abuja", "Port Harcourt", "Ibadan", "Kano"])
budget = st.sidebar.slider("Project Budget ($M)", 5, 250, 40)
timeline = st.sidebar.slider("Timeline (Months)", 6, 60, 20)
demand_growth = st.sidebar.slider("Demand Growth (%)", 0, 40, 18)
inflation = st.sidebar.slider("Material Inflation (%)", 0, 30, 11)
contractor_count = st.sidebar.slider("Qualified Contractors", 1, 12, 5)
safety_index = st.sidebar.slider("Safety Preparedness Score", 40, 100, 74)
sustainability_push = st.sidebar.slider("Sustainability Investment", 0, 100, 62)
project_scale = st.sidebar.slider("Project Scale Index", 20, 100, 60)

metrics = calculate_project_metrics(
    budget=budget,
    timeline=timeline,
    demand_growth=demand_growth,
    inflation=inflation,
    contractor_count=contractor_count,
    safety_index=safety_index,
    sustainability_push=sustainability_push,
)

forecast_df = make_forecast_data(140 + demand_growth)
site_df = make_site_data(demand_growth, inflation)
risk_df = make_risk_data(inflation)
inventory_df = make_inventory_data(project_scale)
waste_df = make_waste_data(timeline)
safety_df = make_safety_data(safety_index)
carbon_df = make_carbon_data(sustainability_push)
tech_df = make_technology_data()

best_city, best_site_score, best_roi = top_recommendation(site_df)

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-title">INSIGHT EDGE</div>
        <div class="hero-sub">AI-driven construction, development, and sustainability intelligence for <b>{project_name}</b> in <b>{city}</b>.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if page == "Dashboard Overview":
    k1, k2, k3, k4, k5, k6 = st.columns(6)
    k1.metric("Demand Index", f"{forecast_df['Housing Demand Index'].iloc[-1]:.0f}", f"+{demand_growth}%")
    k2.metric("Best Site Score", f"{best_site_score:.0f}/100", best_city)
    k3.metric("ROI Score", f"{metrics['roi_score']:.0f}/100", f"{best_roi:.1f}%")
    k4.metric("Cost Overrun", f"{metrics['cost_overrun']:.0f}%", "Predicted")
    k5.metric("Project Stability", f"{metrics['stability_score']:.0f}/100", score_badge(metrics['stability_score']))
    k6.metric("Sustainability", f"{metrics['sustainability_score']:.0f}/100", "+Impact")

    left, right = st.columns([1.35, 1])
    with left:
        st.markdown('<div class="section-title">Future Housing Demand Forecast</div>', unsafe_allow_html=True)
        fig = px.line(forecast_df, x="Year", y="Housing Demand Index", markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with right:
        st.markdown('<div class="section-title">Project Success Probability</div>', unsafe_allow_html=True)
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=metrics["success_score"],
                title={"text": "Success Score"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#4db6ff"},
                    "bgcolor": "rgba(255,255,255,0.08)",
                },
            )
        )
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#eaf4ff"), margin=dict(l=20, r=20, t=60, b=20))
        st.plotly_chart(fig, use_container_width=True)

    row2a, row2b = st.columns([1, 1])
    with row2a:
        st.markdown('<div class="section-title">Recommended Building Sites</div>', unsafe_allow_html=True)
        st.dataframe(site_df, use_container_width=True)

    with row2b:
        st.markdown('<div class="section-title">Material Price Forecast</div>', unsafe_allow_html=True)
        fig = px.line(risk_df, x="Month", y=["Steel", "Cement"], markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.markdown(
        f"""
        <div class="insight-box">
        <b>AI Insight:</b> {project_name} shows a <b>{metrics['success_score']:.0f}/100</b> success outlook. The best expansion opportunity is <b>{best_city}</b> with a site score of <b>{best_site_score:.0f}</b> and expected ROI near <b>{best_roi:.1f}%</b>. Current inflation pressure suggests careful procurement planning to limit a projected <b>{metrics['cost_overrun']:.0f}%</b> cost overrun risk.
        </div>
        """,
        unsafe_allow_html=True,
    )

elif page == "Market & Opportunity Intelligence":
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section-title">Future Housing Demand Forecasting</div>', unsafe_allow_html=True)
        fig = px.area(forecast_df, x="Year", y="Housing Demand Index")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with c2:
        st.markdown('<div class="section-title">Building Site Recommendation</div>', unsafe_allow_html=True)
        fig = px.scatter_map(
            site_df,
            lat="Latitude",
            lon="Longitude",
            size="Site Score",
            color="Investment ROI %",
            hover_name="City",
            zoom=4,
        )
        fig.update_layout(mapbox_style="open-street-map", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section-title">Infrastructure Development Analysis</div>', unsafe_allow_html=True)
        infra = pd.DataFrame({"Area Type": ["Urban", "Suburban", "Rural"], "Infrastructure Score": [88, 73, 59]})
        fig = px.bar(infra, x="Area Type", y="Infrastructure Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with c4:
        st.markdown('<div class="section-title">Property Investment Analysis</div>', unsafe_allow_html=True)
        fig = px.scatter(site_df, x="Site Score", y="Investment ROI %", text="City", size="Site Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.success(f"Top recommendation: {best_city} is the strongest candidate for development based on site quality, demand uplift, and forecast ROI.")

elif page == "Project Planning & Risk Engine":
    a, b, c, d = st.columns(4)
    a.metric("Estimated Budget", f"${budget}M")
    b.metric("Timeline", f"{timeline} months")
    c.metric("Overrun Risk", f"{metrics['cost_overrun']:.0f}%")
    d.metric("Stability Score", f"{metrics['stability_score']:.0f}/100")

    r1, r2 = st.columns(2)
    with r1:
        st.markdown('<div class="section-title">Contractor Pricing Intelligence</div>', unsafe_allow_html=True)
        contractor_df = pd.DataFrame(
            {"Contractor": ["BuildMax", "UrbanCore", "Skyline", "PrimeStruct", "NovaBuild"],
             "Bid Price ($M)": [budget * 0.94, budget * 1.08, budget * 1.01, budget * 1.12, budget * 0.98]}
        )
        fig = px.bar(contractor_df, x="Contractor", y="Bid Price ($M)")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with r2:
        st.markdown('<div class="section-title">Cost Overrun Predictor</div>', unsafe_allow_html=True)
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=metrics["cost_overrun"],
                title={"text": "Overrun Risk %"},
                gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#4db6ff"}, "bgcolor": "rgba(255,255,255,0.08)"},
            )
        )
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#eaf4ff"), margin=dict(l=20, r=20, t=60, b=20))
        st.plotly_chart(fig, use_container_width=True)

    r3, r4 = st.columns(2)
    with r3:
        st.markdown('<div class="section-title">Project Success / Failure Prediction</div>', unsafe_allow_html=True)
        pred = pd.DataFrame({"Outcome": ["Success", "Failure"], "Value": [metrics["success_score"], 100 - metrics["success_score"]]})
        fig = px.pie(pred, names="Outcome", values="Value", hole=0.55)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with r4:
        st.markdown('<div class="section-title">Economic Risk & Material Price Forecasting</div>', unsafe_allow_html=True)
        fig = px.line(risk_df, x="Month", y=["Steel", "Cement"], markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.markdown(
        f"""
        <div class="insight-box">
        <b>Risk Summary:</b> Based on the current timeline, inflation, and contractor depth, the project has a projected overrun risk of <b>{metrics['cost_overrun']:.0f}%</b>. Increasing contractor competition or shortening delivery time would improve the current stability score of <b>{metrics['stability_score']:.0f}/100</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

elif page == "Construction Operations System":
    o1, o2 = st.columns(2)
    with o1:
        st.markdown('<div class="section-title">Smart Inventory Management</div>', unsafe_allow_html=True)
        fig = px.bar(inventory_df, x="Material", y=["Stock Level", "Reorder Level", "Predicted Usage"], barmode="group")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with o2:
        st.markdown('<div class="section-title">Material Waste Prediction</div>', unsafe_allow_html=True)
        fig = px.area(waste_df, x="Week", y="Waste Tons")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    o3, o4 = st.columns(2)
    with o3:
        st.markdown('<div class="section-title">Construction Safety Intelligence</div>', unsafe_allow_html=True)
        fig = px.bar(safety_df, x="Category", y="Incidents")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with o4:
        st.markdown('<div class="section-title">Workforce Skills & Apprenticeship Forecast</div>', unsafe_allow_html=True)
        skill_df = pd.DataFrame({"Skill": ["Masonry", "Welding", "Electrical", "Plumbing", "BIM"], "Demand Score": [72, 68, 80, 64, 85]})
        fig = px.bar(skill_df, x="Skill", y="Demand Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.info(f"Predicted waste risk is {metrics['waste_risk']:.0f}%. Improving training discipline and reducing timeline pressure can help lower material losses.")

elif page == "Sustainability Intelligence":
    s1, s2 = st.columns(2)
    with s1:
        st.markdown('<div class="section-title">Carbon Footprint Tracking</div>', unsafe_allow_html=True)
        fig = px.line(carbon_df, x="Month", y="Carbon tCO2e", markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with s2:
        st.markdown('<div class="section-title">Water Waste Detection</div>', unsafe_allow_html=True)
        fig = px.line(carbon_df, x="Month", y="Water Waste KL", markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    s3, s4 = st.columns(2)
    with s3:
        st.markdown('<div class="section-title">Construction Waste Analytics</div>', unsafe_allow_html=True)
        waste_type = pd.DataFrame({"Waste Type": ["Concrete", "Metal", "Wood", "Plastic", "Glass"], "Tons": [16, 8, 7, 4, 3]})
        fig = px.bar(waste_type, x="Waste Type", y="Tons")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with s4:
        st.markdown('<div class="section-title">Tree Planting / Carbon Offset Projection</div>', unsafe_allow_html=True)
        offset = pd.DataFrame({"Year": [2025, 2026, 2027, 2028, 2029], "Projected Offset": [80, 130, 190, 250, 320]})
        fig = px.line(offset, x="Year", y="Projected Offset", markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.success(f"Your sustainability strategy is generating a score of {metrics['sustainability_score']:.0f}/100, with visible reductions in carbon and water waste trends.")

elif page == "Smart Building Optimisation":
    b1, b2 = st.columns(2)
    with b1:
        st.markdown('<div class="section-title">AI Energy Scanning</div>', unsafe_allow_html=True)
        energy_df = pd.DataFrame({"Zone": ["Block A", "Block B", "Block C", "Parking", "HVAC Room"], "Energy Score": [78, 70, 82, 66, 61]})
        fig = px.bar(energy_df, x="Zone", y="Energy Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with b2:
        st.markdown('<div class="section-title">Building Efficiency Recommendations</div>', unsafe_allow_html=True)
        recs = pd.DataFrame({"Recommendation": ["LED Retrofit", "Solar Integration", "Smart HVAC Controls", "Water Recycling"], "Impact Score": [72, 84, 79, 68]})
        fig = px.bar(recs, x="Recommendation", y="Impact Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    b3, b4 = st.columns(2)
    with b3:
        st.markdown('<div class="section-title">Modern Infrastructure Planning</div>', unsafe_allow_html=True)
        infra = pd.DataFrame({"Plan": ["Road Access", "Drainage", "Street Lighting", "Fiber Connectivity"], "Priority": [91, 85, 76, 82]})
        fig = px.bar(infra, x="Plan", y="Priority")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with b4:
        st.markdown('<div class="section-title">Smart Parking & Mobility Planning</div>', unsafe_allow_html=True)
        mobility = pd.DataFrame({"Category": ["Parking Demand", "EV Slots", "Bike Bays", "Shuttle Stops"], "Planning Score": [88, 73, 61, 67]})
        fig = px.bar(mobility, x="Category", y="Planning Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

elif page == "Future Technology Advisor":
    f1, f2 = st.columns(2)
    with f1:
        st.markdown('<div class="section-title">Modern Construction Methods</div>', unsafe_allow_html=True)
        fig = px.bar(tech_df, x="Technology", y="Adoption Score")
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with f2:
        st.markdown('<div class="section-title">Future Urban Development Trends</div>', unsafe_allow_html=True)
        trend_df = pd.DataFrame({"Year": [2025, 2026, 2027, 2028, 2029, 2030], "Trend Index": [64, 70, 73, 77, 83, 89]})
        fig = px.line(trend_df, x="Year", y="Trend Index", markers=True)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.markdown('<div class="section-title">AI Recommendations</div>', unsafe_allow_html=True)
    rec1, rec2, rec3 = st.columns(3)
    rec1.markdown("<div class='mini-card'><div class='small-label'>Construction Method</div><div class='big-number'>Modular Build</div></div>", unsafe_allow_html=True)
    rec2.markdown("<div class='mini-card'><div class='small-label'>Material Strategy</div><div class='big-number'>Green Concrete</div></div>", unsafe_allow_html=True)
    rec3.markdown("<div class='mini-card'><div class='small-label'>Smart System</div><div class='big-number'>IoT + HVAC AI</div></div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="insight-box">
        <b>Advisor Output:</b> For <b>{project_name}</b>, the strongest next-step technology stack is modular construction for speed, green concrete for lower emissions, and IoT sensor monitoring for smarter building operations. This aligns with the current demand outlook, cost conditions, and sustainability target.
        </div>
        """,
        unsafe_allow_html=True,
    )

st.sidebar.markdown("---")
st.sidebar.success("Advanced prototype ready")
st.sidebar.caption("Replace synthetic data with CSV files or ML model predictions when available.")
