# Medical AI Assistant 🏥

A professional Streamlit web application that processes audio or text inputs using Azure OpenAI to generate structured medical notes for healthcare professionals.

## Features

- 🎤 **Audio Transcription**: Upload medical consultation audio files and get automatic transcription using Azure OpenAI Whisper
- 📝 **Text Processing**: Directly paste or type medical consultation text
- 🏗️ **Smart Structuring**: AI-powered extraction and organization of medical information into standardized clinical note format
- 💾 **Export Options**: Download structured notes as JSON or formatted text files
- 🎨 **Beautiful UI**: Intuitive, medical-focused interface designed for healthcare professionals
- 🔒 **Secure**: All processing through Azure OpenAI with enterprise-grade security

## Structured Medical Note Format

The application extracts and organizes information into the following sections:

- **Patient Information**: Name, ID, date of visit
- **Chief Complaint**: Primary reason for visit
- **History of Present Illness**: Detailed description of current condition
- **Past Medical History**: Previous medical conditions
- **Medications**: Current medications and dosages
- **Allergies**: Known allergies
- **Vital Signs**: Blood pressure, heart rate, temperature, respiratory rate, oxygen saturation, weight, height
- **Physical Examination**: Examination findings
- **Assessment**: Clinical assessment and diagnosis
- **Treatment Plan**: Recommended treatments and interventions
- **Follow-up**: Follow-up instructions
- **Additional Notes**: Any other relevant information

## Prerequisites

- Python 3.8 or higher
- Azure OpenAI account with deployed GPT model
- Azure OpenAI API credentials

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/medical-ai.git
   cd medical-ai
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:

   Create a `.env` file in the root directory with the following variables:
   ```env
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-12-01-preview
   AZURE_OPENAI_MINI_DEPLOYMENT=your_deployment_name
   ```

## Deployment Options

The application supports three deployment methods:

### 1. Docker (Recommended for Local Development)

```bash
# Quick start with Docker
docker-compose up --build

# Access at http://localhost:8501
```

### 2. Streamlit Cloud (Recommended for Production)

Deploy directly from GitHub with one click! See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

### 3. Manual Setup

```bash
# Traditional virtual environment approach
streamlit run app/main.py
```

**For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)**

## Usage

### Starting the Application

**With Docker:**
```bash
docker-compose up
```

**With Manual Setup:**
```bash
streamlit run app/main.py
```

**Access the application:**
Open your browser and navigate to `http://localhost:8501`

### Processing Medical Information

**Option 1 - Text Input**:
- Click on the "Text Input" tab
- Paste or type your medical consultation text
- Click "Process Text"

**Option 2 - Audio Input**:
- Click on the "Audio Input" tab
- Upload an audio file (.mp3, .wav, .m4a, .ogg, .flac)
- Click "Transcribe & Process"

**View and export results**:
- Review the structured medical note in the right panel
- Download as JSON or formatted text using the export buttons

**Try the sample:**
Use the example text in `examples/sample_medical_text.txt` to test the application

## Project Structure

```
medical-ai/
├── app/
│   ├── __init__.py           # Package initialization
│   ├── main.py               # Main Streamlit application
│   ├── models.py             # Data models for medical information
│   ├── config.py             # Configuration management (supports env & secrets)
│   ├── services.py           # Azure OpenAI service integration
│   └── ui_components.py      # UI components and styling
├── .streamlit/
│   ├── config.toml           # Streamlit configuration
│   └── secrets.toml.example  # Secrets template for Streamlit Cloud
├── examples/
│   └── sample_medical_text.txt  # Sample medical consultation
├── .env                      # Environment variables (not in git)
├── .gitignore               # Git ignore rules
├── .dockerignore            # Docker ignore rules
├── Dockerfile               # Docker container definition
├── docker-compose.yml       # Docker Compose configuration
├── requirements.txt          # Python dependencies
├── DEPLOYMENT.md            # Detailed deployment guide
└── README.md                # This file
```

## Configuration

The application supports both environment variables (local/Docker) and Streamlit secrets (Cloud).

### Local/Docker Configuration

Use `.env` file:
```env
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_MINI_DEPLOYMENT=your_deployment
```

### Streamlit Cloud Configuration

Use Streamlit secrets (see `.streamlit/secrets.toml.example`):
- Go to app settings → Secrets
- Add your Azure OpenAI credentials
- See [DEPLOYMENT.md](DEPLOYMENT.md) for details

### Application Settings

Edit `app/config.py` to customize:
- Maximum audio file size (default: 25 MB)
- Supported audio formats
- Maximum text length
- UI appearance

### Streamlit Settings

Edit `.streamlit/config.toml` to customize:
- Theme colors
- Upload size limits
- Server settings

## Docker Quick Reference

```bash
# Start application
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Rebuild after changes
docker-compose up --build

# Stop application
docker-compose down
```

For detailed Docker instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## Best Practices

1. **Data Privacy**: Ensure compliance with HIPAA and local healthcare data regulations
2. **Audio Quality**: Use clear audio recordings for best transcription results
3. **Review Output**: Always review AI-generated notes for accuracy
4. **Secure Credentials**: Never commit `.env` file to version control
5. **Regular Updates**: Keep dependencies updated for security patches

## Troubleshooting

**Issue**: "Missing required environment variables"
- **Solution**: Ensure all environment variables are set in `.env` file

**Issue**: Audio transcription fails
- **Solution**: Check audio file format and size limits, ensure Azure OpenAI Whisper is available

**Issue**: Slow processing
- **Solution**: Check your internet connection and Azure OpenAI service status

## Security Considerations

- All API keys and credentials are stored in environment variables
- No medical data is permanently stored by the application
- All processing occurs through Azure OpenAI's secure endpoints
- XSRF protection is enabled by default

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This application is designed to assist healthcare professionals with documentation. It is not a replacement for professional medical judgment. Always review and verify AI-generated content before using it in clinical practice.

## Support

For issues, questions, or suggestions, please open an issue on GitHub or contact your system administrator.
