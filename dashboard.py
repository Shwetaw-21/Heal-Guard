
from streamlit_autorefresh import st_autorefresh
import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="HealGuard | Smart Wound Monitoring",
    page_icon="🩹",
    layout="wide",
    initial_sidebar_state="expanded"
)
st_autorefresh(interval=60000, key="healguard_refresh")
# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(120deg, #102a43, #176b72);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 24px;
}

.hero h1 {
    font-size: 36px;
    margin: 0;
    color: white;
}

.hero p {
    font-size: 15px;
    color: #d9eeee;
    margin-bottom: 0;
}

.section-title {
    color: #173b50;
    font-size: 22px;
    font-weight: 700;
    margin-top: 12px;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e4ebf1;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0 2px 8px rgba(20,50,70,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #607587;
}

div[data-testid="stMetricValue"] {
    color: #163b50;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. DATABASE HELPER
# =====================================================

def fetch_data(query, params=None):

    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(query, params or ())

        rows = cursor.fetchall()

        return pd.DataFrame(rows)

    finally:
        connection.close()


# =====================================================
# 4. HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>🩹 HEALGUARD</h1>
    <p>
        Smart Wound Monitoring System |
        Sensor Intelligence & AI-Based Anomaly Detection
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 5. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("## 🩹 HealGuard")

    st.caption("Patient Monitoring Platform")

    st.divider()

    auto_refresh = st.checkbox(
        "Enable automatic refresh",
        value=False
    )

    refresh_seconds = st.selectbox(
        "Refresh interval",
        [15, 30, 60],
        index=1
    )

    if st.button(
        "🔄 Refresh Dashboard",
        use_container_width=True
    ):
        st.rerun()

    st.divider()

    st.markdown("### System Information")

    st.write("**ML Model:** Isolation Forest")
    st.write("**Database:** MySQL")
    st.write("**Hardware:** ESP32")
    st.write("**Sensors:** Temperature & Moisture")

    st.divider()

    st.caption("HealGuard Project | 2026")


# =====================================================
# 6. PATIENT OVERVIEW
# =====================================================

st.markdown(
    '<div class="section-title">👤 Patient Overview</div>',
    unsafe_allow_html=True
)

patient_query = """
SELECT
    patient_id,
    patient_name,
    age,
    wound_type
FROM patients
ORDER BY patient_id DESC
LIMIT 1
"""

patient_data = fetch_data(patient_query)

if not patient_data.empty:

    patient = patient_data.iloc[0]

    patient_id = int(patient["patient_id"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Patient Name",
        str(patient["patient_name"])
    )

    col2.metric(
        "Patient ID",
        patient_id
    )

    col3.metric(
        "Age",
        patient["age"]
    )

    col4.metric(
        "Wound Type",
        str(patient["wound_type"])
    )

else:

    patient_id = None

    st.warning(
        "No patient information found in the database."
    )


st.divider()


# =====================================================
# 7. LIVE SENSOR MONITORING
# =====================================================

st.markdown(
    '<div class="section-title">📡 Live Sensor Monitoring</div>',
    unsafe_allow_html=True
)

latest_query = """
SELECT
    reading_id,
    patient_id,
    temperature,
    moisture,
    recorded_at
FROM sensor_readings
ORDER BY reading_id DESC
LIMIT 1
"""

latest_data = fetch_data(latest_query)

reading_id = None

if not latest_data.empty:

    latest = latest_data.iloc[0]

    reading_id = int(latest["reading_id"])

    temperature = float(latest["temperature"])

    moisture = float(latest["moisture"])

    recorded_at = latest["recorded_at"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🌡 Temperature",
        f"{temperature:.2f} °C"
    )

    col2.metric(
        "💧 Moisture Index",
        f"{moisture:.2f}%"
    )

    col3.metric(
        "🕒 Latest Reading",
        str(recorded_at)
    )

    st.caption(
        f"Sensor Reading ID: {reading_id}"
    )

    st.info(
        "Sensor calibration is pending. "
        "Displayed values are experimental and are not clinical measurements."
    )

else:

    st.warning(
        "Waiting for sensor readings..."
    )


st.divider()


# =====================================================
# 8. AI ANOMALY ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">🤖 AI Anomaly Analysis</div>',
    unsafe_allow_html=True
)

if patient_id is not None:

    ml_query = """
    SELECT
        ml.result_id,
        ml.reading_id,
        ml.anomaly_score,
        ml.anomaly_status,
        ml.analyzed_at,
        sr.temperature,
        sr.moisture,
        sr.recorded_at
    FROM ml_results ml
    INNER JOIN sensor_readings sr
        ON ml.reading_id = sr.reading_id
    WHERE sr.patient_id = %s
    ORDER BY ml.result_id DESC
    LIMIT 10
    """

    ml_data = fetch_data(
        ml_query,
        (patient_id,)
    )

    if not ml_data.empty:

        ml = ml_data.iloc[0]

        ml_reading_id = int(ml["reading_id"])

        result_id = int(ml["result_id"])

        status = str(ml["anomaly_status"])

        score = float(ml["anomaly_score"])

        analyzed_at = ml["analyzed_at"]

        analyzed_temperature = float(ml["temperature"])

        analyzed_moisture = float(ml["moisture"])

        st.markdown(
            "#### Latest Available AI Prediction"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "AI Classification",
            status
        )

        col2.metric(
            "Anomaly Score",
            f"{score:.4f}"
        )

        col3.metric(
            "Analysed Reading ID",
            ml_reading_id
        )

        st.markdown(
            "##### Sensor Values Used by AI"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Temperature",
            f"{analyzed_temperature:.2f} °C"
        )

        col2.metric(
            "Moisture Index",
            f"{analyzed_moisture:.2f}%"
        )

        st.caption(
            f"Result ID: {result_id} | "
            f"Analysis Time: {analyzed_at}"
        )

        if status.strip().lower() == "anomaly":

            st.warning(
                "⚠️ Unusual sensor pattern detected by the "
                "Isolation Forest model. This is an experimental "
                "anomaly alert, not a medical diagnosis."
            )

        elif status.strip().lower() == "normal":

            st.success(
                "The model classified this sensor pattern as "
                "normal. This does not guarantee wound health."
            )

        else:

            st.info(
                f"AI returned an unrecognised status: {status}"
            )

        if reading_id is not None:

            if ml_reading_id == reading_id:

                st.success(
                    "AI prediction is available for the latest "
                    "sensor reading."
                )

            else:

                st.info(
                    f"Latest sensor reading ID: {reading_id}. "
                    f"Latest analysed reading ID: {ml_reading_id}. "
                    "A prediction for the newest reading is still pending."
                )

    else:

        st.info(
            "No AI prediction records found for this patient. "
            "Run the ML analysis to generate a prediction."
        )

else:

    st.info(
        "Patient information is required for AI analysis."
    )


st.divider()


# =====================================================
# 9. SENSOR ANALYTICS
# =====================================================

st.markdown(
    '<div class="section-title">📊 Sensor Analytics</div>',
    unsafe_allow_html=True
)

if patient_id is not None:

    history_query = """
    SELECT
        reading_id,
        recorded_at,
        temperature,
        moisture
    FROM sensor_readings
    WHERE patient_id = %s
    ORDER BY recorded_at ASC
    """

    history = fetch_data(
        history_query,
        (patient_id,)
    )

else:

    history = pd.DataFrame()


if not history.empty:

    history["recorded_at"] = pd.to_datetime(
        history["recorded_at"]
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            "#### 🌡 Temperature Trend"
        )

        fig_temp = px.line(
            history,
            x="recorded_at",
            y="temperature",
            markers=True,
            title="Temperature History"
        )

        fig_temp.update_layout(
            xaxis_title="Recorded Time",
            yaxis_title="Temperature (°C)",
            template="plotly_white"
        )

        st.plotly_chart(
            fig_temp,
            use_container_width=True
        )

    with col2:

        st.markdown(
            "#### 💧 Moisture Trend"
        )

        fig_moisture = px.line(
            history,
            x="recorded_at",
            y="moisture",
            markers=True,
            title="Moisture History"
        )

        fig_moisture.update_layout(
            xaxis_title="Recorded Time",
            yaxis_title="Moisture Index (%)",
            template="plotly_white"
        )

        st.plotly_chart(
            fig_moisture,
            use_container_width=True
        )

else:

    st.info(
        "Sensor history will appear here when readings are available."
    )


st.divider()


# =====================================================
# 10. AI PREDICTION HISTORY
# =====================================================

st.markdown(
    '<div class="section-title">🧠 AI Prediction History</div>',
    unsafe_allow_html=True
)

if patient_id is not None:

    prediction_query = """
    SELECT
        sr.reading_id,
        sr.temperature,
        sr.moisture,
        ml.anomaly_status,
        ml.anomaly_score,
        ml.analyzed_at
    FROM sensor_readings sr
    INNER JOIN ml_results ml
        ON sr.reading_id = ml.reading_id
    WHERE sr.patient_id = %s
    ORDER BY ml.result_id DESC
    LIMIT 20
    """

    predictions = fetch_data(
        prediction_query,
        (patient_id,)
    )

    if not predictions.empty:

        st.dataframe(
            predictions,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No AI prediction history available."
        )

else:

    st.info(
        "Patient information is required to show prediction history."
    )


st.divider()


# =====================================================
# 11. RECENT SENSOR RECORDS
# =====================================================

st.markdown(
    '<div class="section-title">📋 Recent Sensor Records</div>',
    unsafe_allow_html=True
)

if patient_id is not None:

    recent_query = """
    SELECT
        reading_id,
        temperature,
        moisture,
        recorded_at
    FROM sensor_readings
    WHERE patient_id = %s
    ORDER BY reading_id DESC
    LIMIT 10
    """

    recent = fetch_data(
        recent_query,
        (patient_id,)
    )

    if not recent.empty:

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No recent sensor records."
        )

else:

    st.info(
        "No patient records available."
    )


# =====================================================
# 12. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718096; padding:10px;">
        <b>HEALGUARD</b><br>
        Smart Wound Monitoring & AI-Based Anomaly Detection<br>
        <small>
            Experimental prototype |
            Not intended for clinical diagnosis
        </small>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# 13. AUTOMATIC DASHBOARD REFRESH
# =====================================================

if auto_refresh:

    from streamlit_autorefresh import st_autorefresh

    st_autorefresh(
        interval=refresh_seconds * 1000,
        key="healguard_refresh"
    )
