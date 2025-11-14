# Deployment Checklist

Use this checklist to ensure your Medical AI Assistant is properly configured and ready to deploy.

## Pre-Deployment Checklist

### 1. Environment Setup

- [ ] `.env` file created (for local/Docker)
  - [ ] `AZURE_OPENAI_API_KEY` set
  - [ ] `AZURE_OPENAI_ENDPOINT` set
  - [ ] `AZURE_OPENAI_API_VERSION` set
  - [ ] `AZURE_OPENAI_MINI_DEPLOYMENT` set

### 2. Code Verification

- [ ] All Python files compile without errors
  ```bash
  python3 -m py_compile app/*.py
  ```
- [ ] Dependencies listed in `requirements.txt`
- [ ] `.gitignore` includes `.env` file
- [ ] No secrets committed to Git

### 3. Azure OpenAI Configuration

- [ ] Azure OpenAI resource created
- [ ] GPT model deployed
- [ ] Whisper API available (for audio transcription)
- [ ] API keys valid and active
- [ ] Deployment name matches environment variable

## Docker Deployment Checklist

### Prerequisites
- [ ] Docker installed
- [ ] Docker Compose installed
- [ ] `.env` file configured

### Build & Test
- [ ] Dockerfile builds successfully
  ```bash
  docker-compose build
  ```
- [ ] Container starts without errors
  ```bash
  ./docker-run.sh start
  ```
- [ ] Application accessible at http://localhost:8501
- [ ] Health check passes
  ```bash
  docker ps  # Check for "healthy" status
  ```

### Functionality Tests
- [ ] Text input processes successfully
- [ ] Audio upload works (if Whisper is available)
- [ ] Structured output displays correctly
- [ ] JSON export downloads
- [ ] Text export downloads
- [ ] UI renders properly

### Cleanup
- [ ] Stop containers cleanly
  ```bash
  ./docker-run.sh stop
  ```

## Streamlit Cloud Deployment Checklist

### Repository Setup
- [ ] Code pushed to GitHub
- [ ] Repository is public or Streamlit has access
- [ ] `.env` NOT in repository (check `.gitignore`)
- [ ] `requirements.txt` is up to date
- [ ] Main file is `app/main.py`

### Streamlit Cloud Configuration
- [ ] Streamlit Cloud account created
- [ ] Repository connected
- [ ] Main file path set to `app/main.py`
- [ ] Python version set to 3.11
- [ ] Secrets configured:
  - [ ] `AZURE_OPENAI_API_KEY`
  - [ ] `AZURE_OPENAI_ENDPOINT`
  - [ ] `AZURE_OPENAI_API_VERSION`
  - [ ] `AZURE_OPENAI_MINI_DEPLOYMENT`

### Deployment
- [ ] App deploys successfully
- [ ] No deployment errors in logs
- [ ] App URL is accessible
- [ ] Configuration loads from secrets

### Functionality Tests
- [ ] Text input processes successfully
- [ ] Audio upload works
- [ ] All UI elements display correctly
- [ ] Export functions work
- [ ] No console errors

## Security Checklist

### Code Security
- [ ] No hardcoded API keys
- [ ] No sensitive data in code
- [ ] `.env` in `.gitignore`
- [ ] Secrets properly configured
- [ ] Error messages don't expose sensitive info

### Azure Security
- [ ] API keys rotated regularly
- [ ] Access controls configured
- [ ] Usage monitoring enabled
- [ ] Billing alerts set up

### Application Security
- [ ] HTTPS enabled (automatic on Streamlit Cloud)
- [ ] File upload size limits configured
- [ ] Input validation in place
- [ ] XSRF protection enabled

### Compliance
- [ ] HIPAA compliance reviewed (if applicable)
- [ ] Data processing agreement reviewed
- [ ] Privacy policy reviewed
- [ ] Terms of service accepted

## Post-Deployment Checklist

### Monitoring
- [ ] Application URL documented
- [ ] Health checks configured
- [ ] Logging enabled
- [ ] Error tracking set up

### Documentation
- [ ] Deployment method documented
- [ ] Access credentials secured
- [ ] User guide created
- [ ] Troubleshooting guide available

### Testing
- [ ] End-to-end test completed
- [ ] Sample data processed successfully
- [ ] Audio transcription tested (if applicable)
- [ ] Export functions verified
- [ ] UI tested in multiple browsers

### Maintenance
- [ ] Update schedule planned
- [ ] Backup strategy defined (if applicable)
- [ ] Incident response plan created
- [ ] Support contacts documented

## Troubleshooting Quick Reference

### If Docker won't start:
```bash
./docker-run.sh logs
docker-compose config  # Verify configuration
```

### If Streamlit Cloud fails:
1. Check deployment logs
2. Verify secrets are set
3. Check requirements.txt
4. Verify Python version

### If API calls fail:
1. Verify Azure OpenAI credentials
2. Check deployment name
3. Test API key in Azure portal
4. Check quota/rate limits

### If audio transcription fails:
1. Verify Whisper API is available
2. Check audio file format
3. Check file size limits
4. Review error logs

## Final Verification

Before going live:

- [ ] All checklist items completed
- [ ] End-to-end testing passed
- [ ] Documentation updated
- [ ] Team trained on usage
- [ ] Support process defined
- [ ] Backup plan in place

## Getting Help

- 📖 [README.md](README.md) - Project overview
- 🚀 [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- 🐳 [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md) - Docker guide
- 📋 [DEPLOYMENT.md](DEPLOYMENT.md) - Detailed deployment guide
- 🔍 Application logs - Check for errors
- 🌐 [Streamlit Documentation](https://docs.streamlit.io/)
- ☁️ [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)

---

**Note**: This checklist should be reviewed and updated as your deployment evolves.
