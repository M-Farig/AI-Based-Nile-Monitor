
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Nile Monitor",
    page_icon="💧",
    layout="wide"
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("💧 Nile Monitor")
st.sidebar.success("System Online")

page = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "Irrigation Management",
        "Water Productivity",
        "Satellite Monitoring",
        "AI Forecasting"
    ]
)

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.title("💧 Nile Monitor")

    st.subheader(
        "AI-Based Water Management and Decision Support System for Egypt"
    )

    # ------------------------------
    # SYSTEM STATUS
    # ------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Governorates", "27")

    with col2:
        st.metric("Monitoring Status", "Active")

    with col3:
        st.metric("Data Source", "Satellite")

    st.markdown("---")

    st.success(
        "System Ready | Remote Sensing • Artificial Intelligence • Water Management"
    )

    # ------------------------------
    # PROJECT INFORMATION
    # ------------------------------

    st.header("Project Information")

    st.write("**Project:** Nile Monitor")
    st.write("**Version:** 1.0 Research Prototype")
    st.write("**Country Focus:** Egypt")
    st.write("**Technology:** Artificial Intelligence, Remote Sensing, Earth Observation, and Decision Support Systems")

    st.write(
        "**Purpose:** Monitoring irrigation performance, estimating crop water requirements, "
        "assessing water productivity, detecting irrigation anomalies, and supporting "
        "evidence-based water management decisions."
    )

    # ------------------------------
    # INSTITUTIONAL COLLABORATION
    # ------------------------------

    st.markdown("---")

    st.header("Institutional Collaboration")

    col1, col2 = st.columns(2)

    with col1:
        st.info("""
🏛️ **Tottori University**

**Lab of Water Use and Management**

Tottori, Japan
""")

    with col2:
        st.info("""
🏛️ **National Water Research Center**

**Water Management Research Institute**

Egypt
""")

    # ------------------------------
    # RESEARCH TEAM
    # ------------------------------

    st.markdown("---")

    st.header("Research Team")

    st.success("""
### Prof. Katsuyuki Shimizu
**Principal Investigator**

Lab of Water Use and Management  
Tottori University, Japan

---

### Dr. Mohamed Farig
**JSPS Fellow Researcher**

Japan Society for the Promotion of Science (JSPS)

Lab of Water Use and Management  
Tottori University, Japan

Water Management Research Institute  
National Water Research Center, Egypt
""")

    # ------------------------------
    # FUNDING
    # ------------------------------

    st.markdown("---")

    st.header("Funding")

    st.info("""
🇯🇵 **Japan Society for the Promotion of Science (JSPS)**

This research and system development are supported by the
Japan Society for the Promotion of Science (JSPS).
""")

    # ------------------------------
    # SYSTEM OVERVIEW
    # ------------------------------

    st.markdown("---")

    st.header("System Overview")

    st.write("""
Nile Monitor integrates advanced geospatial technologies and artificial intelligence
to support sustainable water resources management and agricultural decision making.

### Core Components

- Satellite-Based Irrigation Monitoring
- Surface Water and Canal Detection
- Crop Water Requirement Estimation
- Water Productivity Assessment
- AI-Based Forecasting and Analytics
- Hidden Irrigation Detection
- Decision Support Dashboard
- Near Real-Time Monitoring

### Data Sources

- Sentinel-2 Imagery
- Landsat-9 Thermal Data
- Climate Data
- Field Observations
- Irrigation Infrastructure Data
""")

    # ------------------------------
    # FOOTER
    # ------------------------------

    st.markdown("---")

    st.caption(
        "Nile Monitor © 2026 | Developed through a collaborative research initiative "
        "between the Lab of Water Use and Management, Tottori University (Japan), "
        "and the Water Management Research Institute, National Water Research Center (Egypt). "
        "Research conducted by Prof. Katsuyuki Shimizu and Dr. Mohamed Farig. "
        "Supported by the Japan Society for the Promotion of Science (JSPS)."
    )

# --------------------------------------------------
# OTHER MODULES
# --------------------------------------------------

elif page == "Irrigation Management":
    st.header("Irrigation Management Module")
    st.info("Module under development")

elif page == "Water Productivity":
    st.header("Water Productivity Module")
    st.info("Module under development")

elif page == "Satellite Monitoring":
    st.header("Satellite Monitoring Module")
    st.info("Module under development")

elif page == "AI Forecasting":
    st.header("AI Forecasting Module")
    st.info("Module under development")