"""
Configuration management for the Medical AI application.
Supports both environment variables (local/Docker) and Streamlit secrets (Cloud).
"""
import os
from dataclasses import dataclass
from typing import Optional


def get_config_value(key: str) -> Optional[str]:
    """
    Get configuration value from environment variables or Streamlit secrets.

    Args:
        key: Configuration key name

    Returns:
        Configuration value or None
    """
    # First try environment variables (local/Docker)
    value = os.getenv(key)

    # If not found, try Streamlit secrets (Cloud deployment)
    if value is None:
        try:
            import streamlit as st
            if hasattr(st, 'secrets') and key in st.secrets:
                value = st.secrets[key]
        except (ImportError, FileNotFoundError, KeyError):
            pass

    return value


@dataclass
class AzureOpenAIConfig:
    """Azure OpenAI configuration."""
    api_key: str
    endpoint: str
    api_version: str
    deployment_name: str

    @classmethod
    def from_env(cls) -> "AzureOpenAIConfig":
        """
        Load configuration from environment variables or Streamlit secrets.

        Supports both:
        - Local/Docker: .env file (via environment variables)
        - Streamlit Cloud: secrets.toml (via st.secrets)

        Returns:
            AzureOpenAIConfig: Configuration instance

        Raises:
            ValueError: If required configuration values are missing
        """
        api_key = get_config_value("AZURE_OPENAI_API_KEY")
        endpoint = get_config_value("AZURE_OPENAI_ENDPOINT")
        api_version = get_config_value("AZURE_OPENAI_API_VERSION")
        deployment_name = get_config_value("AZURE_OPENAI_MINI_DEPLOYMENT")

        missing_vars = []
        if not api_key:
            missing_vars.append("AZURE_OPENAI_API_KEY")
        if not endpoint:
            missing_vars.append("AZURE_OPENAI_ENDPOINT")
        if not api_version:
            missing_vars.append("AZURE_OPENAI_API_VERSION")
        if not deployment_name:
            missing_vars.append("AZURE_OPENAI_MINI_DEPLOYMENT")

        if missing_vars:
            raise ValueError(
                f"Missing required configuration: {', '.join(missing_vars)}. "
                "Set them in .env file (local/Docker) or Streamlit secrets (Cloud)."
            )

        return cls(
            api_key=api_key,
            endpoint=endpoint,
            api_version=api_version,
            deployment_name=deployment_name,
        )


@dataclass
class AzureAudioConfig:
    """Azure OpenAI Audio configuration."""
    api_key: str
    endpoint: str
    api_version: str
    model: str

    @classmethod
    def from_env(cls) -> "AzureAudioConfig":
        """
        Load audio configuration from environment variables or Streamlit secrets.

        Returns:
            AzureAudioConfig: Configuration instance

        Raises:
            ValueError: If required configuration values are missing
        """
        api_key = get_config_value("AZURE_AUDIO_OPEN_API_KEY")
        endpoint = get_config_value("AZURE_AUDIO_ENDPOINT")
        api_version = get_config_value("AZURE_AUDIO_API_VERSION")
        model = get_config_value("AZURE_AUDIO_MODEL")

        missing_vars = []
        if not api_key:
            missing_vars.append("AZURE_AUDIO_OPEN_API_KEY")
        if not endpoint:
            missing_vars.append("AZURE_AUDIO_ENDPOINT")
        if not api_version:
            missing_vars.append("AZURE_AUDIO_API_VERSION")
        if not model:
            missing_vars.append("AZURE_AUDIO_MODEL")

        if missing_vars:
            raise ValueError(
                f"Missing required audio configuration: {', '.join(missing_vars)}. "
                "Set them in .env file (local/Docker) or Streamlit secrets (Cloud)."
            )

        return cls(
            api_key=api_key,
            endpoint=endpoint,
            api_version=api_version,
            model=model,
        )


@dataclass
class AppConfig:
    """Application configuration."""
    max_audio_file_size_mb: int = 25
    supported_audio_formats: tuple = (".mp3", ".wav", ".m4a", ".ogg", ".flac")
    max_text_length: int = 10000
    page_title: str = "Medical AI Assistant"
    page_icon: str = ":material/medical_services:"
