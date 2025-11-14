# Medical AI Assistant

A Streamlit web application that processes audio or text inputs using Azure OpenAI to generate structured medical notes for healthcare professionals.

## Features

- **Audio Transcription**: Upload medical consultation audio files and get automatic transcription using Azure OpenAI Whisper
- **Text Processing**: Directly paste or type medical consultation text
- **Smart Structuring**: AI-powered extraction and organization of medical information into standardized clinical note format
- **Export Options**: Download structured notes as JSON or formatted text files

## Local Development

To run the application locally using Docker:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/medical-ai.git
   cd medical-ai
   ```

2. **Create a `.env` file** in the root directory with your Azure OpenAI credentials:
   ```env
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-12-01-preview
   AZURE_OPENAI_MINI_DEPLOYMENT=your_deployment_name
   AZURE_AUDIO_OPEN_API_KEY=your_api_key_here
   AZURE_AUDIO_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_AUDIO_API_VERSION=2025-03-01-preview
   AZURE_AUDIO_MODEL=your_deployment_name
   ```

3. **Start the application**:
   ```bash
   docker-compose up --build
   ```

4. **Access the application**:
   Open your browser and navigate to `http://localhost:8501`

## Production Deployment

The application is automatically deployed to production through Streamlit Cloud whenever changes are pushed to the `main` branch.

## Usage

**Text Input**:
- Click on the "Text Input" tab
- Paste or type your medical consultation text
- Click "Process Text"

**Audio Input**:
- Click on the "Audio Input" tab
- Upload an audio file (.mp3, .wav, .m4a, .ogg, .flac)
- Click "Transcribe & Process"

**Export**:
- Review the structured medical note
- Download as JSON or formatted text using the export buttons

## Project Structure

```
medical-ai/
├── app/
│   ├── main.py               # Main Streamlit application
│   ├── models.py             # Data models for medical information
│   ├── config.py             # Configuration management
│   ├── services.py           # Azure OpenAI service integration
│   └── ui_components.py      # UI components and styling
├── .streamlit/
│   ├── config.toml           # Streamlit configuration
│   └── secrets.toml.example  # Secrets template for Streamlit Cloud
├── examples/
│   └── sample_medical_text.txt  # Sample medical consultation
├── .env                      # Environment variables (not in git)
├── Dockerfile               # Docker container definition
├── docker-compose.yml       # Docker Compose configuration
└── requirements.txt          # Python dependencies
```

## Disclaimer

This application is designed to assist healthcare professionals with documentation. It is not a replacement for professional medical judgment. Always review and verify AI-generated content before using it in clinical practice.
