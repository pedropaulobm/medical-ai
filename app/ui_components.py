"""
UI Components for the Medical AI Assistant Streamlit application.
"""
import streamlit as st
from typing import Tuple, Optional, Any
import json

from app.models import MedicalNote
from app.config import AppConfig


def apply_custom_css():
    """Apply custom CSS styling to the Streamlit app."""
    st.markdown("""
        <style>
        /* Professional color palette */
        :root {
            --primary-color: #1976D2;
            --primary-dark: #0D47A1;
            --primary-light: #BBDEFB;
            --secondary-color: #00897B;
            --secondary-dark: #00695C;
            --accent-color: #FF6F00;
            --success-color: #2E7D32;
            --warning-color: #F57C00;
            --error-color: #C62828;
            --background-color: #F5F7FA;
            --surface-color: #FFFFFF;
            --border-color: #E0E0E0;
            --text-primary: #212121;
            --text-secondary: #616161;
            --text-disabled: #9E9E9E;
            --shadow-sm: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.06);
            --shadow-md: 0 4px 6px rgba(0,0,0,0.1), 0 2px 4px rgba(0,0,0,0.06);
            --shadow-lg: 0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05);
        }

        /* Main container styling */
        .main {
            background-color: var(--background-color);
            padding: 2rem 1rem;
        }

        /* Professional card styling */
        .custom-card {
            background-color: var(--surface-color);
            padding: 1.75rem;
            border-radius: 12px;
            box-shadow: var(--shadow-sm);
            margin-bottom: 1.5rem;
            border: 1px solid var(--border-color);
            transition: box-shadow 0.3s ease, transform 0.2s ease;
        }

        .custom-card:hover {
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }

        /* Vitals card with professional gradient */
        .vitals-card {
            background: linear-gradient(135deg, #1976D2 0%, #00897B 100%);
            color: white;
            padding: 2rem;
            border-radius: 12px;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-md);
        }

        /* Section headers with material design */
        .section-header {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            color: var(--text-primary);
            font-size: 1.125rem;
            font-weight: 600;
            margin-bottom: 1rem;
            padding-bottom: 0.75rem;
            border-bottom: 2px solid var(--primary-light);
        }

        .section-header .material-icon {
            color: var(--primary-color);
            font-size: 1.5rem;
        }

        /* Info labels and values */
        .info-label {
            color: var(--text-secondary);
            font-size: 0.875rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.5rem;
        }

        .info-value {
            color: var(--text-primary);
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 1.25rem;
        }

        /* Professional list styling */
        .medical-list {
            background-color: #FAFAFA;
            padding: 1.25rem;
            border-radius: 8px;
            border-left: 3px solid var(--primary-color);
        }

        .medical-list ul {
            margin: 0;
            padding-left: 1.5rem;
            list-style: none;
        }

        .medical-list li {
            margin-bottom: 0.75rem;
            color: var(--text-primary);
            position: relative;
            padding-left: 0.5rem;
        }

        .medical-list li:before {
            content: "•";
            color: var(--primary-color);
            font-weight: bold;
            position: absolute;
            left: -1rem;
        }

        /* Professional header with subtle gradient */
        .app-header {
            background: linear-gradient(135deg, #1976D2 0%, #0D47A1 100%);
            padding: 3rem 2rem;
            border-radius: 16px;
            color: white;
            margin-bottom: 2.5rem;
            text-align: center;
            box-shadow: var(--shadow-lg);
            position: relative;
            overflow: hidden;
        }

        .app-header::before {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120"><path d="M0,0 C300,100 600,20 1200,60 L1200,0 Z" fill="rgba(255,255,255,0.05)"/></svg>');
            background-size: cover;
        }

        .app-header h1 {
            margin: 0;
            font-size: 2.5rem;
            font-weight: 700;
            position: relative;
            z-index: 1;
        }

        .app-header p {
            margin: 0.75rem 0 0 0;
            font-size: 1.125rem;
            opacity: 0.95;
            position: relative;
            z-index: 1;
            font-weight: 400;
        }

        /* Professional button styling */
        .stButton > button {
            width: 100%;
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%);
            color: white;
            font-weight: 600;
            padding: 0.875rem 2rem;
            border-radius: 8px;
            border: none;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-size: 0.875rem;
            box-shadow: var(--shadow-sm);
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: var(--shadow-md);
        }

        /* Enhanced tab styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            border-bottom: 2px solid var(--border-color);
        }

        .stTabs [data-baseweb="tab"] {
            height: 3.5rem;
            padding: 0 2rem;
            font-weight: 600;
            border-radius: 8px 8px 0 0;
            background-color: transparent;
            color: var(--text-secondary);
        }

        .stTabs [data-baseweb="tab"]:hover {
            background-color: var(--primary-light);
            color: var(--primary-dark);
        }

        .stTabs [aria-selected="true"] {
            background-color: var(--surface-color);
            color: var(--primary-color);
            border-bottom: 3px solid var(--primary-color);
        }

        /* Transcription box with professional styling */
        .transcription-box {
            background-color: #FFF8E1;
            border-left: 4px solid var(--warning-color);
            padding: 1.25rem;
            border-radius: 8px;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-sm);
        }

        /* Alert and info boxes */
        .alert-info {
            background-color: #E3F2FD;
            border-left: 4px solid var(--primary-color);
            padding: 1.25rem;
            border-radius: 8px;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-sm);
        }

        /* Sidebar styling */
        .css-1d391kg {
            background-color: var(--surface-color);
        }

        /* Download button container */
        .download-section {
            background-color: var(--surface-color);
            padding: 1.5rem;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow-sm);
        }

        /* File uploader styling */
        .stFileUploader {
            border: 2px dashed var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            background-color: var(--surface-color);
        }

        /* Text area styling */
        .stTextArea textarea {
            border: 2px solid var(--border-color);
            border-radius: 8px;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }

        .stTextArea textarea:focus {
            border-color: var(--primary-color);
            box-shadow: 0 0 0 2px var(--primary-light);
        }

        /* Vital signs grid */
        .vital-item {
            background-color: rgba(255, 255, 255, 0.15);
            padding: 1rem;
            border-radius: 8px;
            backdrop-filter: blur(10px);
        }

        /* Section divider */
        hr {
            border: none;
            height: 2px;
            background: linear-gradient(to right, transparent, var(--primary-light), transparent);
            margin: 1.5rem 0;
        }

        /* Improved headings */
        h4 {
            color: var(--primary-color);
            font-weight: 600;
            margin-top: 1.5rem;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid var(--primary-light);
        }

        /* Metric cards */
        [data-testid="stMetric"] {
            background-color: var(--surface-color);
            padding: 1rem;
            border-radius: 8px;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow-sm);
        }

        [data-testid="stMetric"] > div {
            color: var(--text-primary);
        }

        [data-testid="stMetricLabel"] {
            color: var(--text-secondary);
            font-weight: 600;
            font-size: 0.875rem;
        }

        [data-testid="stMetricValue"] {
            color: var(--primary-color);
            font-size: 1.25rem;
            font-weight: 700;
        }

        /* Improve column spacing */
        [data-testid="column"] {
            padding: 0.5rem;
        }

        /* Info messages styling */
        .stAlert {
            border-radius: 8px;
            border: 1px solid var(--border-color);
        }

        /* Expander styling */
        [data-testid="stExpander"] {
            border: 1px solid var(--border-color);
            border-radius: 8px;
            background-color: var(--surface-color);
            box-shadow: var(--shadow-sm);
        }

        /* Better list styling */
        ul {
            padding-left: 1.5rem;
        }

        li {
            margin-bottom: 0.5rem;
            line-height: 1.6;
        }

        /* Download button section */
        .stDownloadButton > button {
            width: 100%;
            background: linear-gradient(135deg, var(--secondary-color) 0%, var(--secondary-dark) 100%);
            color: white;
            font-weight: 600;
            padding: 0.875rem 2rem;
            border-radius: 8px;
            border: none;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-size: 0.875rem;
            box-shadow: var(--shadow-sm);
        }

        .stDownloadButton > button:hover {
            transform: translateY(-2px);
            box-shadow: var(--shadow-md);
        }

        /* Strong text styling */
        strong {
            color: var(--text-primary);
            font-weight: 600;
        }

        /* Paragraph spacing */
        p {
            margin-bottom: 1rem;
            line-height: 1.7;
            color: var(--text-primary);
        }
        </style>
    """, unsafe_allow_html=True)


def render_header():
    """Render the application header."""
    st.markdown("""
        <div class="app-header">
            <h1>Medical AI Assistant</h1>
            <p>Transform audio recordings and text into structured clinical notes with AI-powered precision</p>
        </div>
    """, unsafe_allow_html=True)


def render_sidebar(app_config: AppConfig):
    """
    Render the sidebar with application information and settings.

    Args:
        app_config: Application configuration
    """
    with st.sidebar:
        st.markdown("## :material/info: About")
        st.markdown("""
        This application helps healthcare professionals convert medical
        consultations (audio or text) into structured clinical notes using AI.
        """)

        st.markdown("---")

        st.markdown("## :material/stars: Features")
        st.markdown("""
        - :material/mic: **Audio Transcription**: Upload audio recordings
        - :material/edit_note: **Text Processing**: Paste medical notes directly
        - :material/smart_toy: **Smart Structuring**: AI-powered note organization
        - :material/download: **Export Options**: Download as JSON or formatted text
        """)

        st.markdown("---")

        st.markdown("## :material/settings: Settings")
        st.markdown(f"""
        - **Max Audio Size**: {app_config.max_audio_file_size_mb} MB
        - **Supported Formats**: {', '.join(app_config.supported_audio_formats)}
        - **Max Text Length**: {app_config.max_text_length:,} characters
        """)

        st.markdown("---")

        st.markdown("## :material/lock: Privacy & Security")
        st.info("All data is processed securely through Azure OpenAI. No data is stored permanently.")

        st.markdown("---")

        st.markdown("## :material/support_agent: Support")
        st.markdown("For assistance, contact your IT administrator.")


def render_input_section(app_config: AppConfig) -> Tuple[str, Optional[str], Any, bool]:
    """
    Render the input section with tabs for text and audio input.

    Args:
        app_config: Application configuration

    Returns:
        Tuple containing (input_type, text_input, audio_file, submit_button)
    """
    tab1, tab2 = st.tabs([":material/edit_note: Text Input", ":material/mic: Audio Input"])

    text_input = None
    audio_file = None
    submit_button = False
    input_type = "text"

    with tab1:
        st.markdown("##### Enter or paste medical consultation text")
        text_input = st.text_area(
            label="Medical Text",
            placeholder="Example: Patient presents with chief complaint of persistent headache for 3 days...",
            height=300,
            max_chars=app_config.max_text_length,
            label_visibility="collapsed"
        )

        char_count = len(text_input) if text_input else 0
        st.caption(f"Characters: {char_count:,} / {app_config.max_text_length:,}")

        if st.button(":material/autorenew: Process Text", key="process_text", type="primary"):
            input_type = "text"
            submit_button = True

    with tab2:
        st.markdown("##### Upload audio recording of medical consultation")
        audio_file = st.file_uploader(
            label="Audio File",
            type=list(app_config.supported_audio_formats),
            help=f"Maximum file size: {app_config.max_audio_file_size_mb} MB",
            label_visibility="collapsed"
        )

        if audio_file:
            st.audio(audio_file, format=f'audio/{audio_file.type.split("/")[-1]}')
            file_size_mb = len(audio_file.getvalue()) / (1024 * 1024)
            st.caption(f"File size: {file_size_mb:.2f} MB")

            if file_size_mb > app_config.max_audio_file_size_mb:
                st.error(f":material/warning: File size exceeds maximum allowed size of {app_config.max_audio_file_size_mb} MB")
            elif st.button(":material/transcribe: Transcribe & Process", key="process_audio", type="primary"):
                input_type = "audio"
                submit_button = True

    return input_type, text_input, audio_file, submit_button


def render_medical_note(medical_note: MedicalNote, transcribed_text: Optional[str] = None):
    """
    Render the structured medical note.

    Args:
        medical_note: MedicalNote object to render
        transcribed_text: Optional transcribed text to display
    """
    # Show transcription if available
    if transcribed_text:
        with st.expander(":material/article: View Transcription", expanded=False):
            st.markdown(f"""
                <div class="transcription-box">
                    <strong>Transcribed Text:</strong><br>
                    {transcribed_text}
                </div>
            """, unsafe_allow_html=True)

    # Patient Information
    if medical_note.patient_name or medical_note.patient_id or medical_note.date_of_visit:
        st.markdown("#### :material/person: Patient Information")

        col1, col2, col3 = st.columns(3)
        with col1:
            if medical_note.patient_name:
                st.markdown(f"**Name**")
                st.markdown(f"{medical_note.patient_name}")
        with col2:
            if medical_note.patient_id:
                st.markdown(f"**Patient ID**")
                st.markdown(f"{medical_note.patient_id}")
        with col3:
            if medical_note.date_of_visit:
                st.markdown(f"**Date of Visit**")
                st.markdown(f"{medical_note.date_of_visit}")

        st.markdown("---")

    # Chief Complaint
    if medical_note.chief_complaint:
        st.markdown("#### :material/crisis_alert: Chief Complaint")
        st.markdown(f"{medical_note.chief_complaint}")
        st.markdown("---")

    # Vitals
    if any([
        medical_note.vitals.blood_pressure,
        medical_note.vitals.heart_rate,
        medical_note.vitals.temperature,
        medical_note.vitals.respiratory_rate,
        medical_note.vitals.oxygen_saturation,
        medical_note.vitals.weight,
        medical_note.vitals.height,
    ]):
        st.markdown("#### :material/vital_signs: Vital Signs")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            if medical_note.vitals.blood_pressure:
                st.metric("Blood Pressure", medical_note.vitals.blood_pressure)
            if medical_note.vitals.temperature:
                st.metric("Temperature", medical_note.vitals.temperature)

        with col2:
            if medical_note.vitals.heart_rate:
                st.metric("Heart Rate", medical_note.vitals.heart_rate)
            if medical_note.vitals.respiratory_rate:
                st.metric("Respiratory Rate", medical_note.vitals.respiratory_rate)

        with col3:
            if medical_note.vitals.oxygen_saturation:
                st.metric("SpO2", medical_note.vitals.oxygen_saturation)
            if medical_note.vitals.weight:
                st.metric("Weight", medical_note.vitals.weight)

        with col4:
            if medical_note.vitals.height:
                st.metric("Height", medical_note.vitals.height)

        st.markdown("---")

    # History of Present Illness
    if medical_note.history_of_present_illness:
        st.markdown("#### :material/description: History of Present Illness")
        st.markdown(f"{medical_note.history_of_present_illness}")
        st.markdown("---")

    # Past Medical History, Medications, Allergies
    col1, col2, col3 = st.columns(3)

    with col1:
        if medical_note.past_medical_history:
            st.markdown("**:material/medical_information: Past Medical History**")
            for item in medical_note.past_medical_history:
                st.markdown(f"• {item}")

    with col2:
        if medical_note.medications:
            st.markdown("**:material/medication: Medications**")
            for item in medical_note.medications:
                st.markdown(f"• {item}")

    with col3:
        if medical_note.allergies:
            st.markdown("**:material/warning: Allergies**")
            for item in medical_note.allergies:
                st.markdown(f"• {item}")

    if medical_note.past_medical_history or medical_note.medications or medical_note.allergies:
        st.markdown("---")

    # Physical Examination
    if medical_note.physical_examination:
        st.markdown("#### :material/health_and_safety: Physical Examination")
        st.markdown(f"{medical_note.physical_examination}")
        st.markdown("---")

    # Assessment
    if medical_note.assessment:
        st.markdown("#### :material/monitoring: Assessment")
        st.markdown(f"{medical_note.assessment}")
        st.markdown("---")

    # Plan
    if medical_note.plan:
        st.markdown("#### :material/assignment: Treatment Plan")
        st.markdown(f"{medical_note.plan}")
        st.markdown("---")

    # Follow-up
    if medical_note.follow_up:
        st.markdown("#### :material/event: Follow-up")
        st.markdown(f"{medical_note.follow_up}")
        st.markdown("---")

    # Additional Notes
    if medical_note.additional_notes:
        st.markdown("#### :material/note_add: Additional Notes")
        st.markdown(f"{medical_note.additional_notes}")
        st.markdown("---")

    # Export options
    st.markdown("---")
    st.markdown("### :material/cloud_download: Export Options")

    col1, col2 = st.columns(2)

    with col1:
        # JSON export
        json_data = json.dumps(
            {
                "patient_name": medical_note.patient_name,
                "patient_id": medical_note.patient_id,
                "date_of_visit": medical_note.date_of_visit,
                "chief_complaint": medical_note.chief_complaint,
                "history_of_present_illness": medical_note.history_of_present_illness,
                "past_medical_history": medical_note.past_medical_history,
                "medications": medical_note.medications,
                "allergies": medical_note.allergies,
                "vitals": {
                    "blood_pressure": medical_note.vitals.blood_pressure,
                    "heart_rate": medical_note.vitals.heart_rate,
                    "temperature": medical_note.vitals.temperature,
                    "respiratory_rate": medical_note.vitals.respiratory_rate,
                    "oxygen_saturation": medical_note.vitals.oxygen_saturation,
                    "weight": medical_note.vitals.weight,
                    "height": medical_note.vitals.height,
                },
                "physical_examination": medical_note.physical_examination,
                "assessment": medical_note.assessment,
                "plan": medical_note.plan,
                "follow_up": medical_note.follow_up,
                "additional_notes": medical_note.additional_notes,
            },
            indent=2
        )

        st.download_button(
            label=":material/download: Download JSON",
            data=json_data,
            file_name="medical_note.json",
            mime="application/json",
            use_container_width=True
        )

    with col2:
        # Text export
        text_data = generate_text_export(medical_note)
        st.download_button(
            label=":material/download: Download Text",
            data=text_data,
            file_name="medical_note.txt",
            mime="text/plain",
            use_container_width=True
        )


def generate_text_export(medical_note: MedicalNote) -> str:
    """
    Generate a formatted text export of the medical note.

    Args:
        medical_note: MedicalNote object

    Returns:
        Formatted text string
    """
    lines = []
    lines.append("=" * 80)
    lines.append("MEDICAL NOTE")
    lines.append("=" * 80)
    lines.append("")

    if medical_note.patient_name or medical_note.patient_id or medical_note.date_of_visit:
        lines.append("PATIENT INFORMATION")
        lines.append("-" * 80)
        if medical_note.patient_name:
            lines.append(f"Name: {medical_note.patient_name}")
        if medical_note.patient_id:
            lines.append(f"Patient ID: {medical_note.patient_id}")
        if medical_note.date_of_visit:
            lines.append(f"Date of Visit: {medical_note.date_of_visit}")
        lines.append("")

    if medical_note.chief_complaint:
        lines.append("CHIEF COMPLAINT")
        lines.append("-" * 80)
        lines.append(medical_note.chief_complaint)
        lines.append("")

    if any([medical_note.vitals.blood_pressure, medical_note.vitals.heart_rate,
            medical_note.vitals.temperature, medical_note.vitals.respiratory_rate,
            medical_note.vitals.oxygen_saturation, medical_note.vitals.weight,
            medical_note.vitals.height]):
        lines.append("VITAL SIGNS")
        lines.append("-" * 80)
        if medical_note.vitals.blood_pressure:
            lines.append(f"Blood Pressure: {medical_note.vitals.blood_pressure}")
        if medical_note.vitals.heart_rate:
            lines.append(f"Heart Rate: {medical_note.vitals.heart_rate}")
        if medical_note.vitals.temperature:
            lines.append(f"Temperature: {medical_note.vitals.temperature}")
        if medical_note.vitals.respiratory_rate:
            lines.append(f"Respiratory Rate: {medical_note.vitals.respiratory_rate}")
        if medical_note.vitals.oxygen_saturation:
            lines.append(f"Oxygen Saturation: {medical_note.vitals.oxygen_saturation}")
        if medical_note.vitals.weight:
            lines.append(f"Weight: {medical_note.vitals.weight}")
        if medical_note.vitals.height:
            lines.append(f"Height: {medical_note.vitals.height}")
        lines.append("")

    if medical_note.history_of_present_illness:
        lines.append("HISTORY OF PRESENT ILLNESS")
        lines.append("-" * 80)
        lines.append(medical_note.history_of_present_illness)
        lines.append("")

    if medical_note.past_medical_history:
        lines.append("PAST MEDICAL HISTORY")
        lines.append("-" * 80)
        for item in medical_note.past_medical_history:
            lines.append(f"• {item}")
        lines.append("")

    if medical_note.medications:
        lines.append("MEDICATIONS")
        lines.append("-" * 80)
        for item in medical_note.medications:
            lines.append(f"• {item}")
        lines.append("")

    if medical_note.allergies:
        lines.append("ALLERGIES")
        lines.append("-" * 80)
        for item in medical_note.allergies:
            lines.append(f"• {item}")
        lines.append("")

    if medical_note.physical_examination:
        lines.append("PHYSICAL EXAMINATION")
        lines.append("-" * 80)
        lines.append(medical_note.physical_examination)
        lines.append("")

    if medical_note.assessment:
        lines.append("ASSESSMENT")
        lines.append("-" * 80)
        lines.append(medical_note.assessment)
        lines.append("")

    if medical_note.plan:
        lines.append("TREATMENT PLAN")
        lines.append("-" * 80)
        lines.append(medical_note.plan)
        lines.append("")

    if medical_note.follow_up:
        lines.append("FOLLOW-UP")
        lines.append("-" * 80)
        lines.append(medical_note.follow_up)
        lines.append("")

    if medical_note.additional_notes:
        lines.append("ADDITIONAL NOTES")
        lines.append("-" * 80)
        lines.append(medical_note.additional_notes)
        lines.append("")

    lines.append("=" * 80)

    return "\n".join(lines)
