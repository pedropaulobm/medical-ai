"""
Medical AI Assistant - Streamlit Application
A professional tool for processing medical audio and text into structured clinical notes.
"""
import streamlit as st
from pathlib import Path
import tempfile
import traceback
from typing import Optional
import sys
import os

# Add the app directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import AzureOpenAIConfig, AzureAudioConfig, AppConfig
from services import AzureOpenAIService
from models import MedicalNote
from ui_components import (
    render_header,
    render_input_section,
    render_medical_note,
    render_sidebar,
    apply_custom_css,
)


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "medical_note" not in st.session_state:
        st.session_state.medical_note = None
    if "processing" not in st.session_state:
        st.session_state.processing = False
    if "transcribed_text" not in st.session_state:
        st.session_state.transcribed_text = None


def initialize_services() -> Optional[AzureOpenAIService]:
    """
    Initialize Azure OpenAI service.

    Returns:
        AzureOpenAIService instance or None if initialization fails
    """
    try:
        config = AzureOpenAIConfig.from_env()
        audio_config = AzureAudioConfig.from_env()
        return AzureOpenAIService(config, audio_config)
    except ValueError as e:
        st.error(f":material/error: Configuration Error: {str(e)}")
        st.info("Please ensure all required environment variables are set in your .env file.")
        return None
    except Exception as e:
        st.error(f":material/error: Service Initialization Error: {str(e)}")
        return None


def process_input(
    service: AzureOpenAIService,
    input_type: str,
    text_input: Optional[str] = None,
    audio_file = None,
) -> None:
    """
    Process user input and generate structured medical note.

    Args:
        service: AzureOpenAIService instance
        input_type: Type of input ("text" or "audio")
        text_input: Optional text input
        audio_file: Optional uploaded audio file
    """
    st.session_state.processing = True
    st.session_state.medical_note = None
    st.session_state.transcribed_text = None

    try:
        if input_type == "text":
            if not text_input or not text_input.strip():
                st.error(":material/error: Please enter some medical text to process.")
                return

            with st.spinner(":material/autorenew: Processing medical text..."):
                medical_note = service.process_medical_input(text=text_input)
                st.session_state.medical_note = medical_note
                st.success(":material/check_circle: Medical note structured successfully!")

        elif input_type == "audio":
            if audio_file is None:
                st.error(":material/error: Please upload an audio file.")
                return

            # Save uploaded file to temporary location
            with tempfile.NamedTemporaryFile(delete=False, suffix=Path(audio_file.name).suffix) as tmp_file:
                tmp_file.write(audio_file.read())
                tmp_file_path = tmp_file.name

            try:
                with st.spinner(":material/mic: Transcribing audio..."):
                    transcribed_text = service.transcribe_audio(tmp_file_path)
                    st.session_state.transcribed_text = transcribed_text

                with st.spinner(":material/autorenew: Structuring medical information..."):
                    medical_note = service.process_medical_input(text=transcribed_text)
                    st.session_state.medical_note = medical_note
                    st.success(":material/check_circle: Audio transcribed and structured successfully!")

            finally:
                # Clean up temporary file
                Path(tmp_file_path).unlink(missing_ok=True)

    except Exception as e:
        st.error(f":material/error: Error: {str(e)}")
        with st.expander(":material/info: Error Details"):
            st.code(traceback.format_exc())
    finally:
        st.session_state.processing = False


def main():
    """Main application entry point."""
    # Page configuration
    app_config = AppConfig()
    st.set_page_config(
        page_title=app_config.page_title,
        page_icon=app_config.page_icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Apply custom CSS
    apply_custom_css()

    # Initialize session state
    initialize_session_state()

    # Initialize services
    service = initialize_services()
    if service is None:
        st.stop()

    # Render sidebar
    render_sidebar(app_config)

    # Render header
    render_header()

    # Main content area
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("### :material/input: Input")
        input_type, text_input, audio_file, submit_button = render_input_section(app_config)

        if submit_button and not st.session_state.processing:
            process_input(service, input_type, text_input, audio_file)

    with col2:
        st.markdown("### :material/assignment: Structured Medical Note")

        if st.session_state.medical_note:
            render_medical_note(st.session_state.medical_note, st.session_state.transcribed_text)
        else:
            st.info(":material/arrow_back: Process audio or text input to generate a structured medical note.")


if __name__ == "__main__":
    main()
