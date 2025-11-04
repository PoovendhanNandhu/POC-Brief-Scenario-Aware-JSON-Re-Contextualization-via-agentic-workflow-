# Railway Deployment Guide

This guide will help you deploy your FastAPI LangGraph application to Railway.

## Prerequisites

- GitHub account
- Railway account (sign up at [railway.app](https://railway.app))
- This codebase pushed to a GitHub repository

## Step-by-Step Deployment

### 1. Push Code to GitHub

```bash
# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Prepare for Railway deployment"

# Add remote and push (replace with your repo URL)
git remote add origin https://github.com/yourusername/your-repo.git
git branch -M main
git push -u origin main
```

### 2. Create Railway Project

1. Go to [railway.app](https://railway.app)
2. Click **"Start a New Project"**
3. Select **"Deploy from GitHub repo"**
4. Authorize Railway to access your GitHub account
5. Select your repository: `poc_cartedo_langgraph`
6. Click **"Deploy Now"**

### 3. Configure Environment Variables

In the Railway dashboard:

1. Click on your deployed service
2. Go to **"Variables"** tab
3. Add the following environment variables:

```
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0
OPENAI_SEED=42
APP_NAME=Re-Contextualization API
APP_VERSION=1.0.0
LOG_LEVEL=INFO
```

**Important:** Replace `your-openai-api-key-here` with your actual OpenAI API key.

### 4. Deploy

Railway will automatically:
- Detect it's a Python project
- Install dependencies from `requirements.txt`
- Use the `Procfile` or `railway.toml` to start the app
- Assign a public URL

### 5. Verify Deployment

Once deployed, Railway will provide you with a URL like:
```
https://your-app-name.up.railway.app
```

Test the endpoints:

```bash
# Health check
curl https://your-app-name.up.railway.app/api/v1/health

# Root endpoint
curl https://your-app-name.up.railway.app/
```

Expected response from health endpoint:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "openai_connected": true
}
```

## Configuration Files

### `Procfile`
Tells Railway how to start the application:
```
web: uvicorn src.main:app --host 0.0.0.0 --port $PORT
```

### `railway.toml`
Railway-specific configuration:
```toml
[build]
builder = "NIXPACKS"

[deploy]
startCommand = "uvicorn src.main:app --host 0.0.0.0 --port $PORT"
healthcheckPath = "/api/v1/health"
healthcheckTimeout = 100
restartPolicyType = "ON_FAILURE"
restartPolicyMaxRetries = 10
```

## Testing the Deployed API

### Using cURL

```bash
# Transform JSON (replace with your Railway URL)
curl -X POST "https://your-app-name.up.railway.app/api/v1/transform/stream-openai" \
  -H "Content-Type: application/json" \
  -d '{
    "input_json": {...},
    "selected_scenario": 3
  }'
```

### Using Python

```python
import requests

# Replace with your Railway URL
BASE_URL = "https://your-app-name.up.railway.app"

# Test health
response = requests.get(f"{BASE_URL}/api/v1/health")
print(response.json())

# Transform JSON
payload = {
    "input_json": {...},  # Your JSON data
    "selected_scenario": 3
}
response = requests.post(f"{BASE_URL}/api/v1/transform/stream-openai", json=payload)
```

## Monitoring

### View Logs

1. In Railway dashboard, click on your service
2. Go to **"Deployments"** tab
3. Click on the latest deployment
4. View real-time logs

### Metrics

Railway provides:
- CPU usage
- Memory usage
- Network traffic
- Response times

Access these in the **"Metrics"** tab.

## Troubleshooting

### Deployment Failed

Check the build logs:
1. Go to **"Deployments"** tab
2. Click on the failed deployment
3. Review error messages

Common issues:
- Missing environment variables
- Incorrect Python version
- Dependency conflicts

### App Not Responding

1. Check if environment variables are set correctly
2. Verify OpenAI API key is valid
3. Check logs for errors
4. Ensure health check endpoint is working

### OpenAI Connection Issues

If health check shows `openai_connected: false`:
1. Verify `OPENAI_API_KEY` is set correctly
2. Check API key has sufficient credits
3. Verify network connectivity in logs

## Updating Your App

When you push changes to GitHub:

```bash
git add .
git commit -m "Update: description of changes"
git push
```

Railway will automatically:
1. Detect the changes
2. Rebuild the application
3. Redeploy with zero downtime

## Custom Domain (Optional)

To use your own domain:

1. In Railway dashboard, go to **"Settings"**
2. Scroll to **"Domains"**
3. Click **"Add Domain"**
4. Follow the DNS configuration instructions

## Scaling

Railway automatically scales based on:
- Traffic
- Resource usage
- Plan limits

For production workloads:
- Upgrade to **Developer Plan** ($5/month)
- Or **Team Plan** for larger teams

## Cost Estimation

- **Hobby Plan**: $5/month starter plan
- **Developer Plan**: $5/month + usage
- Free $5 credit per month

Typical usage for this app:
- Compute: ~$5-10/month (depending on traffic)
- OpenAI costs: Separate (based on API usage)

## Environment-Specific Settings

### Production
```
OPENAI_MODEL=gpt-4o
OPENAI_TEMPERATURE=0
LOG_LEVEL=INFO
```

### Development/Staging
```
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0
LOG_LEVEL=DEBUG
```

## Security Best Practices

1. **Never commit `.env` file** - it's in `.gitignore`
2. **Use Railway's environment variables** for secrets
3. **Rotate API keys regularly**
4. **Enable CORS properly** for production
5. **Monitor logs** for suspicious activity

## Support

- Railway Documentation: [docs.railway.app](https://docs.railway.app)
- Railway Discord: [discord.gg/railway](https://discord.gg/railway)
- Railway Status: [railway.statuspage.io](https://railway.statuspage.io)

## Next Steps

After deployment:
1. Test all API endpoints thoroughly
2. Set up monitoring and alerts
3. Configure custom domain (optional)
4. Set up CI/CD pipeline (optional)
5. Enable backups (optional)

---

**Your FastAPI LangGraph app is now live on Railway! 🚀**
