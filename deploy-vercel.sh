#!/bin/bash

# Quick deployment script for Vercel

echo "🎬 CineMatch - Vercel Deployment Setup"
echo "======================================="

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

# Build model locally
echo "Building TF-IDF model..."
python movie_analysis.py

# Install Vercel CLI
echo "Installing Vercel CLI..."
npm install -g vercel

# Initialize git
if [ ! -d .git ]; then
    echo "Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: CineMatch for Vercel"
fi

# Deploy
echo "Deploying to Vercel..."
vercel --prod

echo "✅ Deployment complete!"
