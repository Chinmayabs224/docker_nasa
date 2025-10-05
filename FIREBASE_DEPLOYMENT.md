# Firebase Deployment Guide for ExoClassify

## Architecture Overview

This deployment uses:
- **Firebase Hosting** - Serves the static frontend
- **Google Cloud Run** - Hosts the Flask API backend
- **Container Registry** - Stores the Docker image

## Prerequisites

1. **Google Cloud Account** with billing enabled
2. **Firebase Project** created at https://console.firebase.google.com
3. **Node.js** installed (for Firebase CLI)
4. **Google Cloud SDK** installed

## Installation Steps

### 1. Install Required Tools

**Firebase CLI:**
```bash
npm install -g firebase-tools
```

**Google Cloud SDK:**
- Windows: Download from https://cloud.google.com/sdk/docs/install
- Mac: `brew install google-cloud-sdk`
- Linux: Follow official guide

### 2. Create Firebase Project

1. Go to https://console.firebase.google.com
2. Click "Create a project"
3. Enter project name (e.g., "exoclassify-app")
4. Enable Google Analytics (optional)
5. Note your **Project ID**

### 3. Enable Required Services

In Google Cloud Console:
1. Go to https://console.cloud.google.com
2. Select your project
3. Enable these APIs:
   - Cloud Build API
   - Cloud Run API
   - Container Registry API

## Deployment Options

### Option A: Automated Deployment (Windows)

```bash
# Run the deployment script
deploy.bat
```

### Option B: Automated Deployment (Mac/Linux)

```bash
# Make script executable
chmod +x deploy.sh

# Run deployment
./deploy.sh
```

### Option C: Manual Deployment

#### Step 1: Authenticate

```bash
# Login to Firebase
firebase login

# Login to Google Cloud
gcloud auth login

# Set your project
gcloud config set project YOUR_PROJECT_ID
```

#### Step 2: Update Configuration

Edit `.firebaserc`:
```json
{
  "projects": {
    "default": "your-actual-project-id"
  }
}
```

#### Step 3: Deploy Backend

```bash
# Build and push Docker image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/exoclassify .

# Deploy to Cloud Run
gcloud run deploy exoclassify-api \
    --image gcr.io/YOUR_PROJECT_ID/exoclassify \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated \
    --memory 2Gi \
    --cpu 2
```

#### Step 4: Deploy Frontend

```bash
firebase deploy --only hosting
```

## Configuration Files

### firebase.json
Configures Firebase Hosting to:
- Serve static files from `public/` directory
- Route API calls to Cloud Run service
- Handle SPA routing

### cloudbuild.yaml
Defines the build process:
- Builds Docker image
- Pushes to Container Registry
- Deploys to Cloud Run

### main.py
Production Flask app with:
- Optimized imports
- Health check endpoint
- CORS configuration
- Error handling

## Environment Variables

Set in Cloud Run:
- `PORT`: 8080 (default)
- `FLASK_ENV`: production
- `PYTHONUNBUFFERED`: 1

## Monitoring & Logs

### View Logs
```bash
# Cloud Run logs
gcloud logs read --service=exoclassify-api

# Firebase Hosting logs
firebase hosting:logs
```

### Monitor Performance
- **Cloud Run**: https://console.cloud.google.com/run
- **Firebase**: https://console.firebase.google.com

## Custom Domain (Optional)

### Add Custom Domain to Firebase Hosting

1. Go to Firebase Console → Hosting
2. Click "Add custom domain"
3. Enter your domain (e.g., exoclassify.com)
4. Follow DNS configuration steps
5. SSL certificate is automatically provisioned

## Scaling Configuration

### Cloud Run Auto-scaling
```bash
gcloud run services update exoclassify-api \
    --min-instances=0 \
    --max-instances=10 \
    --concurrency=80
```

### Resource Limits
- **Memory**: 2Gi (can increase to 8Gi)
- **CPU**: 2 vCPU (can increase to 4)
- **Timeout**: 300s (5 minutes)

## Cost Optimization

### Firebase Hosting
- **Free tier**: 10GB storage, 10GB/month transfer
- **Paid**: $0.026/GB storage, $0.15/GB transfer

### Cloud Run
- **Free tier**: 2 million requests/month
- **Paid**: $0.40/million requests + compute time

### Estimated Monthly Cost
- **Low usage** (< 10k requests): Free
- **Medium usage** (100k requests): $5-15
- **High usage** (1M requests): $50-100

## Troubleshooting

### Common Issues

**Build fails:**
```bash
# Check build logs
gcloud builds log [BUILD_ID]
```

**Service not accessible:**
```bash
# Check service status
gcloud run services describe exoclassify-api --region=us-central1
```

**CORS errors:**
- Ensure Cloud Run service allows unauthenticated requests
- Check firebase.json rewrite rules

### Debug Commands

```bash
# Test local deployment
firebase serve --only hosting

# Test Cloud Run locally
docker build -t exoclassify .
docker run -p 8080:8080 exoclassify

# Check service health
curl https://your-service-url/health
```

## Security Considerations

1. **API Authentication**: Currently allows unauthenticated access
2. **Rate Limiting**: Consider adding rate limiting for production
3. **Input Validation**: Implemented in Flask app
4. **HTTPS**: Automatically enforced by Firebase/Cloud Run

## Updates & Maintenance

### Update Model
1. Replace `kepler_rf_planet_classifier.joblib`
2. Redeploy: `gcloud builds submit --tag gcr.io/PROJECT_ID/exoclassify .`

### Update Frontend
1. Modify files in `public/`
2. Deploy: `firebase deploy --only hosting`

### Update Backend
1. Modify `main.py`
2. Rebuild and deploy Cloud Run service

## Support

- **Firebase Support**: https://firebase.google.com/support
- **Cloud Run Docs**: https://cloud.google.com/run/docs
- **Pricing Calculator**: https://cloud.google.com/products/calculator

## Success Checklist

- [ ] Firebase project created
- [ ] Google Cloud APIs enabled
- [ ] Firebase CLI installed and authenticated
- [ ] Google Cloud SDK installed and authenticated
- [ ] Model file (`kepler_rf_planet_classifier.joblib`) present
- [ ] Project ID updated in `.firebaserc`
- [ ] Backend deployed to Cloud Run
- [ ] Frontend deployed to Firebase Hosting
- [ ] Custom domain configured (optional)
- [ ] Monitoring set up

Your ExoClassify app will be available at:
- **Firebase URL**: https://YOUR_PROJECT_ID.web.app
- **Custom Domain**: https://your-domain.com (if configured)