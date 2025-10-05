# Quick Deployment Steps for ExoClassify

## Your Firebase Project Details
- **Project ID**: `exoplanet-7c6d6`
- **Domain**: `https://exoplanet-7c6d6.web.app`

## Step 1: Authenticate with Firebase

Open a **new command prompt** and run:
```bash
firebase login
```
This will open your browser for authentication.

## Step 2: Check Authentication
```bash
firebase projects:list
```
You should see your `exoplanet-7c6d6` project listed.

## Step 3: Initialize Firebase (if needed)
```bash
firebase init hosting
```
- Select "Use an existing project"
- Choose `exoplanet-7c6d6`
- Set public directory to: `public`
- Configure as single-page app: `Yes`
- Don't overwrite index.html: `No`

## Step 4: Deploy Frontend Only (Quick Start)
```bash
firebase deploy --only hosting
```

## Step 5: Test Your Deployment
Visit: **https://exoplanet-7c6d6.web.app**

## For Full Backend Deployment (Optional)

### Prerequisites:
1. Install Google Cloud SDK
2. Run: `gcloud auth login`
3. Run: `gcloud config set project exoplanet-7c6d6`

### Enable APIs:
```bash
gcloud services enable cloudbuild.googleapis.com
gcloud services enable run.googleapis.com
```

### Deploy Backend:
```bash
# Build image
gcloud builds submit --tag gcr.io/exoplanet-7c6d6/exoclassify .

# Deploy to Cloud Run
gcloud run deploy exoclassify-api --image gcr.io/exoplanet-7c6d6/exoclassify --platform managed --region us-central1 --allow-unauthenticated --memory 2Gi
```

## Current Status
✅ Firebase project created: `exoplanet-7c6d6`
✅ Configuration files ready
✅ Frontend code prepared in `public/` folder
⏳ Waiting for authentication to deploy

## What You'll Get
- **Frontend**: https://exoplanet-7c6d6.web.app
- **Backend API**: https://exoclassify-api-[hash]-uc.a.run.app (after Cloud Run deployment)

## Quick Test (Frontend Only)
The frontend will work with your local backend:
1. Keep `python flask_app.py` running locally
2. Deploy frontend: `firebase deploy --only hosting`
3. Frontend will connect to `localhost:5000` for API calls

## Need Help?
- Firebase Console: https://console.firebase.google.com/project/exoplanet-7c6d6
- Google Cloud Console: https://console.cloud.google.com/welcome?project=exoplanet-7c6d6