
from databricks import sql
import streamlit as st
import pandas as pd
import pickle
import ast
import requests
import streamlit.components.v1 as components

# -------------------- DATABRICKS CONNECTION --------------------
def get_connection():
    conn = sql.connect(
        server_hostname="dbc-7628a13c-7fa6.cloud.databricks.com",
        http_path="/sql/1.0/warehouses/ad12721acc73f961",
        access_token="Your_Token"
    )
    return conn


# -------------------- LOAD CHURN DATA --------------------
@st.cache_data(ttl=300)
def load_data():
    conn = get_connection()
    query = """
    SELECT * FROM read_files(
        '/Volumes/workspace/default/ecom_data/exports/churn_output.csv',
        format => 'csv',
        header => true,
        inferSchema => true
    )
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

data = load_data()


# -------------------- LOAD MBA DATA --------------------
@st.cache_data(ttl=300)
def load_mba_data():
    conn = get_connection()
    query = """
    SELECT * 
    FROM delta.`/Volumes/workspace/default/ecom_data/exports/recommendations`
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df


# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI-Driven E-Commerce Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

# -------------------- LOAD MODEL --------------------
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    model_loaded = True
except:
    model_loaded = False

# -------------------- PREMIUM SaaS CSS --------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.main {
    background-color: #F5F7FB !important;
}
.block-container {
    padding: 1.5rem 2rem !important;
    max-width: 100% !important;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
    border-right: 1px solid #E8ECF0 !important;
    padding: 0 !important;
}
[data-testid="stSidebar"] > div:first-child {
    padding: 1.5rem 1.2rem !important;
}

.sidebar-logo {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 28px;
    padding-bottom: 20px;
    border-bottom: 1px solid #F0F2F5;
}
.sidebar-logo-text {
    font-size: 17px;
    font-weight: 700;
    color: #1A1D23;
}
.pro-badge {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    font-size: 10px;
    font-weight: 600;
    padding: 2px 7px;
    border-radius: 20px;
    letter-spacing: 0.5px;
}
.sidebar-section-label {
    font-size: 10px;
    font-weight: 600;
    color: #9CA3AF;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 8px;
    margin-top: 4px;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
[data-testid="stSidebarNav"] {display: none;}

[data-testid="stSidebar"] .stRadio > div {
    gap: 2px !important;
}
[data-testid="stSidebar"] .stRadio label {
    background: transparent !important;
    border-radius: 10px !important;
    padding: 9px 14px !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    color: #6B7280 !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    border: none !important;
    width: 100% !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: #F5F7FB !important;
    color: #374151 !important;
}
[data-testid="stSidebar"] .stRadio label[data-checked="true"] {
    background: #EEF2FF !important;
    color: #4F46E5 !important;
    font-weight: 600 !important;
}
[data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] p {
    font-size: 14px !important;
}

[data-testid="stSidebar"] .stRadio [data-testid="stWidgetLabel"] {display: none;}
[data-testid="stSidebar"] .stRadio input[type="radio"] {display: none !important;}

[data-testid="stSidebar"] .stTextInput input {
    border-radius: 10px !important;
    border: 1px solid #E8ECF0 !important;
    background: #F9FAFB !important;
    font-size: 13px !important;
    padding: 8px 12px !important;
    color: #374151 !important;
}
[data-testid="stSidebar"] .stTextInput input:focus {
    border-color: #4F46E5 !important;
    box-shadow: 0 0 0 3px rgba(79,70,229,0.1) !important;
}

.profile-section {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 14px;
    background: #F9FAFB;
    border-radius: 12px;
    margin-top: 16px;
    border: 1px solid #F0F2F5;
}
.avatar-circle {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #667eea, #764ba2);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 13px;
    font-weight: 700;
    flex-shrink: 0;
}
.profile-name {
    font-size: 13px;
    font-weight: 600;
    color: #1A1D23;
    line-height: 1.2;
}
.profile-role {
    font-size: 11px;
    color: #9CA3AF;
}

.kpi-card {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 20px 22px;
    border: 1px solid #F0F2F5;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.03);
    transition: box-shadow 0.2s ease;
    height: 100%;
}
.kpi-card:hover {
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
}
.kpi-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    margin-bottom: 14px;
}
.kpi-label {
    font-size: 12px;
    font-weight: 500;
    color: #9CA3AF;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 4px;
}
.kpi-value {
    font-size: 26px;
    font-weight: 700;
    color: #1A1D23;
    line-height: 1.2;
    margin-bottom: 6px;
}
.kpi-growth {
    font-size: 12px;
    font-weight: 500;
    color: #10B981;
}

.content-card {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 22px 24px;
    border: 1px solid #F0F2F5;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.03);
    margin-bottom: 20px;
}
.card-title {
    font-size: 15px;
    font-weight: 600;
    color: #1A1D23;
    margin-bottom: 4px;
}
.card-subtitle {
    font-size: 12px;
    color: #9CA3AF;
    margin-bottom: 16px;
}

.page-header {
    background: linear-gradient(135deg, #EEF2FF 0%, #F5F3FF 100%);
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 24px;
    border: 1px solid #E0E7FF;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.page-title {
    font-size: 28px;
    font-weight: 700;
    color: #1A1D23;
    margin-bottom: 6px;
}
.page-subtitle {
    font-size: 14px;
    color: #6B7280;
}

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border-radius: 16px !important;
    padding: 20px !important;
    border: 1px solid #F0F2F5 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04) !important;
}
[data-testid="stMetricLabel"] {
    font-size: 12px !important;
    font-weight: 500 !important;
    color: #9CA3AF !important;
    text-transform: uppercase !important;
    letter-spacing: 0.5px !important;
}
[data-testid="stMetricValue"] {
    font-size: 26px !important;
    font-weight: 700 !important;
    color: #1A1D23 !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: #F5F7FB !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
    border: none !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px !important;
    padding: 8px 20px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #6B7280 !important;
    background: transparent !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #4F46E5 !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08) !important;
}

.stButton > button {
    background: linear-gradient(135deg, #4F46E5, #7C3AED) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 24px !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 8px rgba(79,70,229,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(79,70,229,0.4) !important;
}

[data-testid="stSelectbox"] > div > div {
    border-radius: 10px !important;
    border: 1px solid #E8ECF0 !important;
    background: #FFFFFF !important;
    font-size: 14px !important;
}

[data-testid="stDataFrame"] {
    border-radius: 12px !important;
    overflow: hidden !important;
    border: 1px solid #F0F2F5 !important;
}

[data-testid="stArrowVegaLiteChart"],
[data-testid="stPlotlyChart"] {
    background: #FFFFFF !important;
    border-radius: 16px !important;
    padding: 16px !important;
    border: 1px solid #F0F2F5 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04) !important;
}

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border-radius: 16px !important;
    padding: 12px 16px !important;
    border: 1px solid #F0F2F5 !important;
    margin-bottom: 8px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04) !important;
}
[data-testid="stChatInput"] {
    border-radius: 14px !important;
    border: 1.5px solid #E8ECF0 !important;
    background: #FFFFFF !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
[data-testid="chatAvatarIcon-user"] {
    background: linear-gradient(135deg, #4F46E5, #7C3AED) !important;
}
[data-testid="chatAvatarIcon-assistant"] {
    background: linear-gradient(135deg, #10B981, #059669) !important;
}

[data-testid="stSlider"] > div > div > div {
    background: #4F46E5 !important;
}

[data-testid="stDownloadButton"] > button {
    background: #FFFFFF !important;
    color: #4F46E5 !important;
    border: 1.5px solid #4F46E5 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    box-shadow: none !important;
}
[data-testid="stDownloadButton"] > button:hover {
    background: #EEF2FF !important;
}

hr {
    border: none !important;
    border-top: 1px solid #F0F2F5 !important;
    margin: 20px 0 !important;
}

[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    font-size: 14px !important;
}

[data-testid="stNumberInput"] input {
    border-radius: 10px !important;
    border: 1px solid #E8ECF0 !important;
    font-size: 14px !important;
}

h2, h3 {
    color: #1A1D23 !important;
    font-weight: 600 !important;
}
h1 {
    color: #1A1D23 !important;
    font-weight: 700 !important;
}

/* ---- POWER BI OPEN BUTTON ---- */
.powerbi-btn {
    display: inline-block;
    background: linear-gradient(135deg, #4F46E5, #7C3AED);
    color: white !important;
    text-decoration: none !important;
    padding: 13px 32px;
    border-radius: 12px;
    font-size: 15px;
    font-weight: 600;
    box-shadow: 0 4px 14px rgba(79,70,229,0.35);
    transition: all 0.2s ease;
    margin-top: 8px;
}
.powerbi-btn:hover {
    box-shadow: 0 6px 20px rgba(79,70,229,0.5);
    transform: translateY(-1px);
}

</style>
""", unsafe_allow_html=True)

# -------------------- N8N WEBHOOK --------------------
N8N_WEBHOOK_URL = "https://mahadevpalavv.app.n8n.cloud/webhook-test/streamlit-app"

# -------------------- CHATBOT HELPER FUNCTION --------------------
def format_response(item):
    try:
        revenue_raw = item.get("revenue", 0)
        revenue = float(revenue_raw)
        value = f"₹{revenue:,.0f}"
        if len(item) == 1:
            return f"""💰 **Total Revenue**\n\n**{value}**"""
        key = [k for k in item.keys() if k != "revenue"][0]
        return f"""🏆 **Highest Revenue {key.replace('_', ' ').title()}**\n\n**{item[key]}** generated **{value}**"""
    except:
        return "\n".join([
            f"**{k.replace('_',' ').title()}**: {v}"
            for k, v in item.items()
        ])

# -------------------- SIDEBAR --------------------
st.sidebar.markdown("""
<div class="sidebar-logo">
    <span style="font-size:22px;">📊</span>
    <span class="sidebar-logo-text">AI-Driven E-Commerce Intelligence Platform</span>
    <span class="pro-badge">Pro</span>
</div>
<div class="sidebar-section-label">Main Menu</div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "",
    ["👥  Customer Risk Analytics", "🛒  Market Basket", "📊  Power BI Dashboard", "💬  Talk to Data Bot"],
    label_visibility="collapsed"
)

st.sidebar.markdown("""
<div class="sidebar-section-label" style="margin-top:20px;">Quick Access</div>
""", unsafe_allow_html=True)

cust_id = st.sidebar.text_input("", placeholder="🔍  Search Customer ID")

# st.sidebar.markdown("""
# <div class="profile-section">
#     <div class="avatar-circle">MP</div>
#     <div>
#         <div class="profile-name">Mahadev Palav</div>
#         <div class="profile-role">Admin</div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# -------------------- SEARCH LOGIC --------------------
if cust_id:
    result = data[data['customer_id'].astype(str) == cust_id]
    if not result.empty:
        st.sidebar.success("✅ Customer Found")
        st.dataframe(result)
    else:
        st.sidebar.error("❌ Customer Not Found")



# -------------------- CUSTOMER RISK ANALYTICS --------------------
elif "Customer Risk Analytics" in menu:
    st.markdown("""
    <div class="page-header">
        <div>
            <div class="page-title">👥 Customer Risk Analytics</div>
            <div class="page-subtitle">Analyze customer risk levels and predict churn using Random Forest</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📊  Customer Insights", "🤖  Prediction"])

    with tab1:
        risk = st.selectbox("Filter by Risk Level", data['risk_level'].unique())
        filtered = data[data['risk_level'] == risk]
        st.dataframe(filtered, use_container_width=True)

        st.subheader("💰 Spending Trend")
        st.line_chart(filtered['total_spent'])

        st.subheader("📊 Top 10 High Probability Customers")
        top10 = data.sort_values(by="churn_probability", ascending=False).head(10)
        st.dataframe(top10, use_container_width=True)

        st.markdown("---")
        st.subheader("🎚️ Browse Customers by Risk Level")

        selected_risk = st.selectbox(
            "Select Risk Level to Explore",
            ["High Risk", "Medium Risk", "Low Risk"],
            key="risk_filter"
        )

        if selected_risk == "High Risk":
            st.markdown("### 🔴 High Risk Customers")
            risk_df = data[data['risk_level'] == 'High Risk'].sort_values(by="churn_probability", ascending=False)
            max_n = min(500, len(risk_df))
        elif selected_risk == "Medium Risk":
            st.markdown("### 🟡 Medium Risk Customers")
            risk_df = data[data['risk_level'] == 'Medium Risk'].sort_values(by="churn_probability", ascending=False)
            max_n = min(500, len(risk_df))
        elif selected_risk == "Low Risk":
            st.markdown("### 🟢 Low Risk Customers")
            risk_df = data[data['risk_level'] == 'Low Risk'].sort_values(by="churn_probability", ascending=False)
            max_n = min(500, len(risk_df))

        if max_n > 0:
            n = st.slider(
                f"Select number of {selected_risk} customers to display",
                min_value=1, max_value=max_n, value=min(10, max_n), step=1,
                key="slider_dynamic"
            )
            display_df = risk_df.head(n)
            st.dataframe(display_df, use_container_width=True)
            st.download_button(
                label=f"⬇️ Download Top {n} {selected_risk} Customers",
                data=display_df.to_csv(index=False),
                file_name=f"{selected_risk.lower().replace(' ', '_')}_top_{n}.csv",
                mime="text/csv",
                key="download_dynamic"
            )
        else:
            st.info(f"No {selected_risk} customers found in data.")

    with tab2:
        st.subheader("🤖 Predict Customer Churn")
        st.markdown("<div style='margin-bottom:12px; font-size:13px; color:#6B7280;'>Enter customer details below to predict churn probability using Random Forest model</div>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        total_orders = col1.number_input("Total Orders", min_value=0)
        total_spent = col1.number_input("Total Spent", min_value=0.0)
        avg_order_value = col2.number_input("Avg Order Value", min_value=0.0)

        if st.button("🔍 Predict Churn"):
            if model_loaded:
                input_data = [[total_spent, total_orders, avg_order_value]]
                prediction = model.predict(input_data)[0]
                prob = model.predict_proba(input_data)[0][1]
                st.subheader(f"📊 Churn Probability: {prob:.2f}")
                if prediction == 1:
                    st.error("⚠️ High Risk Customer")
                else:
                    st.success("✅ Low Risk Customer")
            else:
                prob = (total_spent / 10000)
                st.subheader(f"📊 Estimated Probability: {prob:.2f}")

# -------------------- MARKET BASKET ENGINE --------------------
elif "Market Basket" in menu:
    st.markdown("""
    <div class="page-header">
        <div>
            <div class="page-title">🛒 Market Basket Engine</div>
            <div class="page-subtitle">Discover product associations and generate smart recommendations</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    mba_data = load_mba_data()
    mba_data["antecedent"] = mba_data["antecedent"].apply(lambda x: ast.literal_eval(str(x)))
    mba_data["consequent"] = mba_data["consequent"].apply(lambda x: ast.literal_eval(str(x)))
    products = sorted(set([i for sub in mba_data["antecedent"] for i in sub]))
    selected_product = st.selectbox("Select Product", products)

    def get_recommendations(product):
        filtered = mba_data[mba_data["antecedent"].apply(lambda x: product in x)]
        if filtered.empty:
            return None
        return filtered.sort_values(by="confidence", ascending=False)

    if st.button("🔍 Get Recommendations"):
        recs = get_recommendations(selected_product)
        if recs is not None and not recs.empty:
            st.success(f"✅ Top Recommendations for **{selected_product}**")
            st.dataframe(recs[["antecedent", "consequent", "confidence", "lift"]].head(10), use_container_width=True)
            st.subheader("🔥 Top Suggestions")
            for _, row in recs.head(5).iterrows():
                st.write(f"👉 {row['consequent']} | Confidence: {row['confidence']:.2f} | Lift: {row['lift']:.2f}")
        else:
            st.warning("No recommendations found")

# -------------------- POWER BI DASHBOARD --------------------
elif "Power BI Dashboard" in menu:
    st.markdown("""
    <div class="page-header">
        <div>
            <div class="page-title">📊 Power BI Dashboard</div>
            <div class="page-subtitle">Access your Microsoft Fabric Power BI report</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    powerbi_url = "https://app.powerbi.com/links/-u6NzkWKD3?ctid=a64aeab6-f01b-462b-aa9c-44546386ff31&pbi_source=linkShare"

    # ---- ALERT BOX ----
    st.markdown("""
    <div style="
        background-color:#0F2A44;
        padding:16px 20px;
        border-radius:12px;
        color:#93C5FD;
        font-size:14px;
        margin-bottom:12px;
        border:1px solid #1E3A5F;">
        ⚠️ This Power BI report is accessible only to authorized college users. Others may see a login screen.
    </div>
    """, unsafe_allow_html=True)

    # ---- SUCCESS BOX ----
    st.markdown("""
    <div style="
        background-color:#14532D;
        padding:16px 20px;
        border-radius:12px;
        color:#86EFAC;
        font-size:14px;
        margin-bottom:20px;
        border:1px solid #166534;">
        ✅ Click below to open the Power BI dashboard in a new tab
    </div>
    """, unsafe_allow_html=True)

    # ---- BUTTON ----
    st.markdown(f"""
    <a href="{powerbi_url}" target="_blank" class="powerbi-btn">
    🔗 Open Power BI Dashboard
    </a>
    """, unsafe_allow_html=True)

# -------------------- TALK TO DATA BOT --------------------
elif "Talk to Data Bot" in menu:
    st.markdown("""
    <div class="page-header">
        <div>
            <div class="page-title">💬 Talk to Data Bot</div>
            <div class="page-subtitle">Ask anything about your e-commerce data in plain English</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            if msg.get("type") == "table":
                st.dataframe(msg["content"], use_container_width=True)
            else:
                st.markdown(msg["content"])

    if len(st.session_state.messages) == 0:
        st.markdown("""
        <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:16px;">
            <div style="background:#EEF2FF; color:#4F46E5; padding:8px 16px; border-radius:20px; font-size:13px; font-weight:500; border:1px solid #C7D2FE;">💡 What are top 5 products by revenue?</div>
            <div style="background:#EEF2FF; color:#4F46E5; padding:8px 16px; border-radius:20px; font-size:13px; font-weight:500; border:1px solid #C7D2FE;">📈 Show me monthly sales trend</div>
            <div style="background:#EEF2FF; color:#4F46E5; padding:8px 16px; border-radius:20px; font-size:13px; font-weight:500; border:1px solid #C7D2FE;">🏆 Which category has highest growth?</div>
        </div>
        """, unsafe_allow_html=True)

    if prompt := st.chat_input("Ask something about your data…"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing data..."):
                try:
                    response = requests.post(
                        N8N_WEBHOOK_URL,
                        json={"message": prompt},
                        timeout=60
                    )
                    if response.status_code != 200:
                        st.error("Server error")
                    elif response.text.strip() == "":
                        st.error("No response from server")
                    else:
                        data_response = response.json()
                        if isinstance(data_response, list) and len(data_response) > 1:
                            df = pd.DataFrame(data_response)
                            st.dataframe(df, use_container_width=True)
                            st.session_state.messages.append({"role": "assistant", "content": df, "type": "table"})
                        elif isinstance(data_response, list) and len(data_response) == 1:
                            text = format_response(data_response[0])
                            st.markdown(text)
                            st.session_state.messages.append({"role": "assistant", "content": text})
                        elif isinstance(data_response, dict):
                            text = format_response(data_response)
                            st.markdown(text)
                            st.session_state.messages.append({"role": "assistant", "content": text})
                        else:
                            st.markdown("No answer found")
                            st.session_state.messages.append({"role": "assistant", "content": "No answer found"})
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

