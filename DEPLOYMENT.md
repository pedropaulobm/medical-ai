# Deployment Guide

This guide covers three deployment methods for the Medical AI Assistant:

1. **Docker (Local Development)** - Recommended for local testing
2. **Streamlit Cloud** - Recommended for production deployment
3. **Manual Setup** - For advanced users

---

## 1. Docker Deployment (Local Development)

Docker provides an isolated, consistent environment for running the application.

### Prerequisites

- Docker installed ([Download Docker](https://www.docker.com/products/docker-desktop))
- Docker Compose installed (included with Docker Desktop)
- `.env` file with Azure OpenAI credentials

### Quick Start

```bash
# 1. Ensure your .env file exists with valid credentials
cat .env

# 2. Build and start the container
docker-compose up --build

# 3. Access the application
# Open your browser to http://localhost:8501
```

### Docker Commands

```bash
# Start in detached mode (background)
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down

# Rebuild after code changes
docker-compose up --build

# Remove all containers and volumes
docker-compose down -v
```

### Development with Docker

The `docker-compose.yml` is configured with volume mounts for hot-reloading:

```yaml
volumes:
  - ./app:/app/app  # Code changes reflect immediately
```

Simply save your changes and refresh the browser!

### Troubleshooting Docker

**Port already in use:**
```bash
# Edit docker-compose.yml and change port mapping
ports:
  - "8502:8501"  # Use 8502 instead
```

**Container won't start:**
```bash
# Check logs
docker-compose logs

# Verify .env file
docker-compose config
```

**Permission issues:**
```bash
# Fix file permissions
chmod -R 755 app/
```

---

## 2. Streamlit Cloud Deployment

Streamlit Cloud offers free hosting for Streamlit applications with built-in CI/CD.

### Prerequisites

- GitHub account
- Streamlit Cloud account ([Sign up free](https://streamlit.io/cloud))
- Code pushed to GitHub repository
- Azure OpenAI credentials

### Step-by-Step Deployment

#### Step 1: Prepare Your Repository

```bash
# Ensure all files are committed
git add .
git commit -m "Prepare for Streamlit Cloud deployment"
git push origin main
```

**Required files for Streamlit Cloud:**
- ✅ `requirements.txt` - Dependencies
- ✅ `app/main.py` - Main application
- ✅ `.streamlit/config.toml` - Streamlit configuration

#### Step 2: Deploy to Streamlit Cloud

1. **Go to [share.streamlit.io](https://share.streamlit.io/)**

2. **Click "New app"**

3. **Configure your app:**
   - **Repository**: Select your GitHub repository
   - **Branch**: `main` (or your default branch)
   - **Main file path**: `app/main.py`
   - **App URL**: Choose a custom URL (optional)

4. **Click "Advanced settings"**

5. **Set Python version**: `3.11`

#### Step 3: Configure Secrets

In the "Advanced settings" or after deployment in app settings:

1. Click on **"Secrets"** section
2. Add your Azure OpenAI credentials:

```toml
# Paste this in the secrets editor with your actual values
AZURE_OPENAI_API_KEY = "your_api_key_here"
AZURE_OPENAI_ENDPOINT = "https://your-resource.openai.azure.com/"
AZURE_OPENAI_API_VERSION = "2024-12-01-preview"
AZURE_OPENAI_MINI_DEPLOYMENT = "gpt-5-mini"
```

3. **Click "Save"**

#### Step 4: Deploy

1. Click **"Deploy"**
2. Wait for deployment (typically 2-3 minutes)
3. Your app will be live at: `https://your-app-name.streamlit.app`

### Managing Your Streamlit Cloud App

**View logs:**
- Click on "Manage app" → "Logs"

**Update app:**
- Simply push to your GitHub repository
- Streamlit Cloud auto-deploys on push

**Reboot app:**
- Click "Manage app" → "Reboot"

**Update secrets:**
- Click "Manage app" → "Settings" → "Secrets"

### Streamlit Cloud Limits (Free Tier)

- **Apps**: Up to 1 public app
- **Resources**: 1 GB RAM, shared CPU
- **File uploads**: 200 MB max
- **Runtime**: Apps sleep after inactivity

For production use, consider [Streamlit Cloud paid plans](https://streamlit.io/cloud).

### Troubleshooting Streamlit Cloud

**ModuleNotFoundError:**
- Ensure all dependencies are in `requirements.txt`
- Check Python version compatibility

**Secrets not loading:**
- Verify secret names match exactly (case-sensitive)
- Check for typos in secrets configuration

**App crashes on startup:**
- Check logs in Streamlit Cloud dashboard
- Verify Azure OpenAI credentials are valid

---

## 3. Manual Setup (Advanced)

For deployment on your own servers or cloud platforms.

### Prerequisites

- Python 3.8 or higher
- Linux/macOS/Windows server
- Reverse proxy (optional, for HTTPS)

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/medical-ai.git
cd medical-ai

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
nano .env  # Edit with your credentials
```

### Running the Application

```bash
# Development
streamlit run app/main.py

# Production (with custom port and host)
streamlit run app/main.py \
  --server.port 8501 \
  --server.address 0.0.0.0 \
  --server.headless true
```

### Running as a Service (Linux)

Create a systemd service file:

```bash
sudo nano /etc/systemd/system/medical-ai.service
```

Add the following:

```ini
[Unit]
Description=Medical AI Assistant
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/medical-ai
Environment="PATH=/path/to/medical-ai/venv/bin"
ExecStart=/path/to/medical-ai/venv/bin/streamlit run app/main.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable medical-ai
sudo systemctl start medical-ai
sudo systemctl status medical-ai
```

### Nginx Reverse Proxy (Optional)

For HTTPS and custom domain:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 86400;
    }
}
```

---

## Security Considerations

### For All Deployments

1. **Never commit secrets**:
   - `.env` is in `.gitignore`
   - Use Streamlit secrets for cloud deployment

2. **Use HTTPS in production**:
   - Streamlit Cloud provides HTTPS automatically
   - Use reverse proxy (Nginx) for manual deployments

3. **Validate API keys**:
   - Regularly rotate Azure OpenAI keys
   - Monitor usage in Azure portal

4. **HIPAA Compliance**:
   - Ensure Azure OpenAI is configured for compliance
   - Review data processing agreements
   - Implement audit logging

### Docker-Specific

- Run container as non-root user (already configured)
- Keep base images updated
- Scan images for vulnerabilities:
  ```bash
  docker scan medical-ai-assistant
  ```

### Streamlit Cloud-Specific

- Enable app sharing restrictions
- Use private GitHub repositories for sensitive code
- Monitor app access logs

---

## Monitoring and Maintenance

### Health Checks

**Docker:**
```bash
# Check container health
docker ps
docker-compose ps
```

**Manual:**
```bash
# Check if app is responding
curl http://localhost:8501/_stcore/health
```

### Logs

**Docker:**
```bash
docker-compose logs -f --tail=100
```

**Streamlit Cloud:**
- Access via dashboard → Logs

**Manual:**
```bash
# If running as systemd service
journalctl -u medical-ai -f
```

### Updates

**Docker:**
```bash
git pull
docker-compose up --build -d
```

**Streamlit Cloud:**
```bash
git pull
git push  # Auto-deploys
```

**Manual:**
```bash
git pull
source venv/bin/activate
pip install -r requirements.txt --upgrade
sudo systemctl restart medical-ai
```

---

## Comparison of Deployment Methods

| Feature | Docker | Streamlit Cloud | Manual |
|---------|--------|-----------------|--------|
| **Ease of Setup** | Medium | Easy | Hard |
| **Cost** | Free | Free (limited) | Variable |
| **Scalability** | Medium | Auto | Manual |
| **Maintenance** | Medium | Low | High |
| **Control** | High | Low | Highest |
| **HTTPS** | Manual | Automatic | Manual |
| **Best For** | Development | Production (small) | Enterprise |

---

## Support

For deployment issues:

1. Check the troubleshooting section for your deployment method
2. Review logs for error messages
3. Verify all prerequisites are met
4. Ensure Azure OpenAI credentials are valid
5. Check [Streamlit Documentation](https://docs.streamlit.io/)
6. Open an issue on GitHub

---

**Next Steps:**
- Choose your deployment method
- Follow the step-by-step guide
- Test with sample data
- Configure monitoring
- Set up backups (if applicable)
