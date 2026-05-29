#!/bin/bash

# Quick deployment script for Railway

echo "🎬 CineMatch - Railway Deployment Setup"
echo "========================================"

# Check prerequisites
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Install from https://nodejs.org"
    exit 1
fi

if ! command -v git &> /dev/null; then
    echo "❌ Git not found. Install from https://git-scm.com"
    exit 1
fi

echo "✅ Prerequisites installed"

# Initialize git if needed
if [ ! -d .git ]; then
    echo "Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: CineMatch for Railway"
fi

# Install Railway CLI
echo "Installing Railway CLI..."
npm install -g @railway/cli

# Create Procfile if it doesn't exist
if [ ! -f Procfile ]; then
    echo "web: gunicorn app_railway:app" > Procfile
    echo "✅ Procfile created"
fi

# Login to Railway
echo "Logging in to Railway..."
railway login

# Initialize railway project
echo "Initializing Railway project..."
railway init

# Deploy
echo "Deploying to Railway..."
railway up

echo "✅ Deployment complete!"
echo "Check your deployment at: railway dashboard"
