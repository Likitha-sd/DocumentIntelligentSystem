import streamlit as st
import requests
import json
from PIL import Image

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:8000/extract"

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1020, #111b35, #17152e);
    color: #f8fafc;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(120deg, #312e81, #4338ca, #7c3aed);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 25px;
    box-shadow: 0 10px 35px rgba(79,70,229,0.25);
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #ddd6fe;
    font-size: 15px;
    margin-top: 10px;
}

.section-heading {
    color: #c4b5fd;
    font-size: 21px;
    font-weight: 750;
    margin: 22px 0 15px 0;
}

.panel {
    background: #19243c;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 16px;
}

.metric-card {
    background: linear-gradient(145deg, #202e4c, #19243c);
    border: 1px solid #394b70;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.15);
}

.metric-label {
    color: #a5b4fc;
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    color: white;
    font-size: 19px;
    font-weight: 750;
    margin-top: 13px;
    overflow-wrap: anywhere;
}

.small-caption {
    color: #94a3b8;
    font-size: 13px;
}

div[data-testid="stFileUploader"] {
    background: #202e4c;
    border: 1px dashed #818cf8;
    border-radius: 14px;
    padding: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border: 1px solid #a78bfa;
}

div.stDownloadButton > button {
    background: linear-gradient(90deg, #059669, #0d9488);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

div[data-testid="stTabs"] button {
    color: #c4b5fd;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #a5b4fc;
    border-bottom-color: #818cf8;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #6366f1, #a78bfa);
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>✦ DocuMind AI</h1>
    <p>Intelligent document processing · Automated receipt extraction · Smart validation</p>
    <span style="background:#ffffff20; color:white; padding:7px 13px;
    border-radius:20px; font-size:12px;">
    ● OCR ENGINE ACTIVE
    </span>
</div>
""", unsafe_allow_html=True)


# ---------------- UPLOAD SECTION ----------------

st.markdown('<div class="section-heading">01 / Document Upload</div>',
            unsafe_allow_html=True)

upload_col, preview_col = st.columns([1, 1])

with upload_col:

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown("### 📤 Upload your receipt")
    st.caption("Drag and drop an image or browse your device.")

    uploaded_file = st.file_uploader(
        "Choose receipt",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file:

        st.success("Document ready for processing")

        if st.button(
            "✦  Analyze Receipt",
            use_container_width=True
        ):

            with st.spinner("AI document processing in progress..."):

                try:

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    }

                    response = requests.post(
                        API_URL,
                        files=files,
                        timeout=120
                    )

                    response.raise_for_status()

                    st.session_state["result"] = response.json()
                    st.session_state["filename"] = uploaded_file.name
                    st.session_state["receipt_image"] = uploaded_file.getvalue()

                    st.success("Analysis completed successfully!")

                except requests.exceptions.ConnectionError:
                    st.error("Backend unavailable. Start the FastAPI server.")

                except requests.exceptions.RequestException as error:
                    st.error(f"API error: {error}")

                except Exception as error:
                    st.error(f"Processing error: {error}")

    st.markdown('</div>', unsafe_allow_html=True)


with preview_col:

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### 🖼️ Document Preview")

    if uploaded_file:

        st.image(
            Image.open(uploaded_file),
            use_container_width=True
        )

    else:

        st.markdown("""
        <div style="padding:65px 10px; text-align:center;
        color:#94a3b8; background:#111b35; border-radius:12px;">
            <div style="font-size:45px;">📄</div>
            <p>Your document preview will appear here.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- RESULTS ----------------

if "result" in st.session_state:

    result = st.session_state["result"]

    fields = result.get("fields", {})
    validation = result.get("validation", {})
    confidence = result.get("confidence", {})

    st.markdown(
        '<div class="section-heading">02 / Extraction Dashboard</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"File: {st.session_state['filename']}  |  "
        f"Receipt ID: {result.get('receipt_id', 'N/A')}"
    )

    cards = [
        ("🏢", "Company", fields.get("company")),
        ("📅", "Date", fields.get("date")),
        ("📍", "Address", fields.get("address")),
        ("💰", "Total", fields.get("total"))
    ]

    columns = st.columns(4)

    for column, (icon, label, value) in zip(columns, cards):

        with column:

            display_value = value if value else "Not detected"

            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size:25px;">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{display_value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- INTERACTIVE TABS ----------------

    tab1, tab2, tab3 = st.tabs([
        "✓  Validation",
        "◉  Confidence Analysis",
        "{ }  Raw JSON"
    ])

    with tab1:

        st.markdown("### Field Validation")

        valid_count = sum(bool(v) for v in validation.values())
        total_count = len(validation)

        if total_count:
            st.metric(
                "Validated fields",
                f"{valid_count}/{total_count}"
            )

        for field, valid in validation.items():

            col1, col2 = st.columns([3, 1])

            with col1:
                st.write(field.title())

            with col2:
                if valid:
                    st.success("VALID")
                else:
                    st.error("INVALID")

    with tab2:

        st.markdown("### Extraction Confidence")

        st.caption(
            "These scores are heuristic estimates, not calibrated probabilities."
        )

        for field, score in confidence.items():

            percentage = max(0, min(float(score) * 100, 100))

            st.write(
                f"**{field.title()}** — {percentage:.0f}%"
            )

            st.progress(int(percentage))

    with tab3:

        st.markdown("### Extracted JSON")

        st.json(result)

        json_data = json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            "⬇ Download JSON Report",
            data=json_data,
            file_name="receipt_extraction.json",
            mime="application/json",
            use_container_width=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("↻ Process Another Receipt"):
        st.session_state.pop("result", None)
        st.session_state.pop("filename", None)
        st.session_state.pop("receipt_image", None)
        st.rerun()


else:

    st.markdown("""
    <div class="panel" style="text-align:center; padding:30px;">
        <div style="font-size:35px;">✦</div>
        <h3 style="color:#c4b5fd;">Ready for document analysis</h3>
        <p style="color:#94a3b8;">
        Upload a receipt to extract structured information.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown("""
<hr style="border-color:#334155;">
<div style="text-align:center; color:#64748b; font-size:12px;">
    DOCUMIND AI · Document Intelligence System<br>
    Python · Streamlit · FastAPI · Tesseract OCR · SQLite
</div>
""", unsafe_allow_html=True)