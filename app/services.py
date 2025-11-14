"""
Service layer for Azure OpenAI integration and audio processing.
"""
import json
import logging
from typing import Dict, Any, Optional
from pathlib import Path

from openai import AzureOpenAI
from openai.types.chat import ChatCompletion

from app.config import AzureOpenAIConfig, AzureAudioConfig
from app.models import MedicalNote, Vitals


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AzureOpenAIService:
    """Service for interacting with Azure OpenAI."""

    def __init__(self, config: AzureOpenAIConfig, audio_config: AzureAudioConfig):
        """
        Initialize the Azure OpenAI service.

        Args:
            config: Azure OpenAI configuration
            audio_config: Azure Audio configuration
        """
        self.config = config
        self.audio_config = audio_config

        # Client for chat completions
        self.client = AzureOpenAI(
            api_key=config.api_key,
            api_version=config.api_version,
            azure_endpoint=config.endpoint,
        )

        # Separate client for audio transcription
        self.audio_client = AzureOpenAI(
            api_key=audio_config.api_key,
            api_version=audio_config.api_version,
            azure_endpoint=audio_config.endpoint,
        )

    def transcribe_audio(self, audio_file_path: str) -> str:
        """
        Transcribe audio file using Azure OpenAI audio model.

        Args:
            audio_file_path: Path to the audio file

        Returns:
            Transcribed text

        Raises:
            Exception: If transcription fails
        """
        try:
            with open(audio_file_path, "rb") as audio_file:
                transcript = self.audio_client.audio.transcriptions.create(
                    model=self.audio_config.model,
                    file=audio_file,
                    response_format="text"
                )
            logger.info("Audio transcription successful")
            return transcript
        except Exception as e:
            logger.error(f"Audio transcription failed: {str(e)}")
            raise

    def structure_medical_text(self, text: str) -> Dict[str, Any]:
        """
        Structure medical text into a standardized format using Azure OpenAI.

        Args:
            text: Raw medical text or transcription

        Returns:
            Dictionary containing structured medical information

        Raises:
            Exception: If structuring fails
        """
        system_prompt = """You are a medical documentation assistant. Extract and structure medical information from the provided text into a standardized format.

Return a JSON object with the following structure (use null for missing information):
{
    "patient_name": "string or null",
    "patient_id": "string or null",
    "date_of_visit": "string (YYYY-MM-DD format) or null",
    "chief_complaint": "string or null",
    "history_of_present_illness": "detailed string or null",
    "past_medical_history": ["list of conditions"] or [],
    "medications": ["list of medications with dosages"] or [],
    "allergies": ["list of allergies"] or [],
    "vitals": {
        "blood_pressure": "string or null",
        "heart_rate": "string or null",
        "temperature": "string or null",
        "respiratory_rate": "string or null",
        "oxygen_saturation": "string or null",
        "weight": "string or null",
        "height": "string or null"
    },
    "physical_examination": "detailed string or null",
    "assessment": "clinical assessment string or null",
    "plan": "treatment plan string or null",
    "follow_up": "follow-up instructions or null",
    "additional_notes": "any other relevant information or null"
}

Extract all available information accurately. Be thorough and precise. If information is not present, use null or empty arrays as appropriate."""

        user_prompt = f"""Please structure the following medical information:

{text}"""

        try:
            response: ChatCompletion = self.client.chat.completions.create(
                model=self.config.deployment_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"}
            )

            content = response.choices[0].message.content
            if not content:
                raise ValueError("Empty response from Azure OpenAI")

            structured_data = json.loads(content)
            logger.info("Medical text structuring successful")
            return structured_data

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            raise ValueError(f"Invalid JSON response from AI: {str(e)}")
        except Exception as e:
            logger.error(f"Medical text structuring failed: {str(e)}")
            raise

    def process_medical_input(
        self, text: Optional[str] = None, audio_file_path: Optional[str] = None
    ) -> MedicalNote:
        """
        Process medical input from text or audio file.

        Args:
            text: Optional raw medical text
            audio_file_path: Optional path to audio file

        Returns:
            MedicalNote object with structured information

        Raises:
            ValueError: If neither text nor audio file is provided
            Exception: If processing fails
        """
        if not text and not audio_file_path:
            raise ValueError("Either text or audio_file_path must be provided")

        # Transcribe audio if provided
        if audio_file_path:
            logger.info(f"Transcribing audio file: {audio_file_path}")
            text = self.transcribe_audio(audio_file_path)

        # Structure the text
        if not text:
            raise ValueError("No text available for processing")

        logger.info("Structuring medical text")
        structured_data = self.structure_medical_text(text)

        # Convert to MedicalNote object
        vitals_data = structured_data.get("vitals", {})
        vitals = Vitals(**vitals_data) if vitals_data else Vitals()

        medical_note = MedicalNote(
            patient_name=structured_data.get("patient_name"),
            patient_id=structured_data.get("patient_id"),
            date_of_visit=structured_data.get("date_of_visit"),
            chief_complaint=structured_data.get("chief_complaint"),
            history_of_present_illness=structured_data.get("history_of_present_illness"),
            past_medical_history=structured_data.get("past_medical_history", []),
            medications=structured_data.get("medications", []),
            allergies=structured_data.get("allergies", []),
            vitals=vitals,
            physical_examination=structured_data.get("physical_examination"),
            assessment=structured_data.get("assessment"),
            plan=structured_data.get("plan"),
            follow_up=structured_data.get("follow_up"),
            additional_notes=structured_data.get("additional_notes"),
        )

        logger.info("Medical input processing completed successfully")
        return medical_note
