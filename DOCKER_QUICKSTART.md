# Docker Quick Start Guide

Get your Medical AI Assistant running in Docker in under 5 minutes!

## Prerequisites

- ✅ Docker Desktop installed
- ✅ `.env` file with Azure OpenAI credentials

## Quick Start (30 seconds)

```bash
# 1. Start the application
./docker-run.sh start

# 2. Open your browser
# http://localhost:8501
```

That's it! 🎉

## Using the Helper Script

The `docker-run.sh` script makes Docker management easy:

```bash
# Start the application
./docker-run.sh start

# View logs in real-time
./docker-run.sh logs

# Stop the application
./docker-run.sh stop

# Restart after code changes
./docker-run.sh restart

# Check status
./docker-run.sh status

# Clean up everything
./docker-run.sh clean
```

## Manual Docker Commands

If you prefer using `docker-compose` directly:

```bash
# Start (builds automatically if needed)
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Rebuild after code changes
docker-compose up --build -d
```

## Development Workflow

The Docker setup is configured for hot-reloading:

1. **Edit your code** in the `app/` directory
2. **Save the file**
3. **Refresh your browser** - changes appear automatically!

No need to restart the container for code changes.

## Troubleshooting

### Port 8501 already in use

Edit `docker-compose.yml`:
```yaml
ports:
  - "8502:8501"  # Use different port
```

Then access at: `http://localhost:8502`

### Container won't start

Check logs:
```bash
./docker-run.sh logs
```

Or:
```bash
docker-compose logs
```

### Environment variables not loading

Verify your `.env` file exists and has correct format:
```bash
cat .env
```

Should contain:
```
AZURE_OPENAI_API_KEY=xxx
AZURE_OPENAI_ENDPOINT=https://xxx
AZURE_OPENAI_API_VERSION=xxx
AZURE_OPENAI_MINI_DEPLOYMENT=xxx
```

### Clean start

Remove everything and start fresh:
```bash
./docker-run.sh clean
./docker-run.sh start
```

## What's Running?

When you start the application:

- **Container name**: `medical-ai-assistant`
- **Port**: `8501` (host) → `8501` (container)
- **Network**: `medical-ai-network`
- **Health checks**: Enabled (every 30 seconds)
- **Restart policy**: `unless-stopped`

## Viewing Application Health

Check if the container is healthy:
```bash
docker ps
```

Look for "healthy" in the STATUS column.

## Next Steps

1. ✅ Start the application: `./docker-run.sh start`
2. 🌐 Open browser: `http://localhost:8501`
3. 📝 Test with sample: Copy text from `examples/sample_medical_text.txt`
4. 🎤 Try audio: Upload a medical audio file
5. 💾 Export: Download results as JSON or text

## Production Deployment

For production deployment:
- See [DEPLOYMENT.md](DEPLOYMENT.md) for Streamlit Cloud
- See [DEPLOYMENT.md](DEPLOYMENT.md) for manual server deployment
- Consider using Docker Swarm or Kubernetes for scaling

## Support

- **Documentation**: [README.md](README.md)
- **Deployment Guide**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **Issues**: Check logs with `./docker-run.sh logs`

---

**Pro Tip**: Use `./docker-run.sh logs` in a separate terminal to monitor the application while you use it!
