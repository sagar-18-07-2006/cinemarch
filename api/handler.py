"""
Vercel serverless function handler for CineMatch
"""

import json
import pickle
import os
from pathlib import Path
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load data at module import time (cold start)
def get_recommendation_model():
    """Load the recommendation model"""
    base_path = Path(__file__).parent.parent
    
    # Load dataset
    df = pd.read_csv(str(base_path / 'imdb_dataset.csv'))
    
    # Load vectorizer
    with open(str(base_path / 'tfidf_model.pkl'), 'rb') as f:
        vectorizer = pickle.load(f)
    
    # Transform data
    tfidf_matrix = vectorizer.transform(df['feature_soup'].fillna(''))
    
    return df, vectorizer, tfidf_matrix

# Initialize at import
try:
    df, vectorizer, tfidf_matrix = get_recommendation_model()
except:
    df = None
    vectorizer = None
    tfidf_matrix = None

def handler(request):
    """Vercel serverless function handler"""
    
    # CORS headers
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
    }
    
    # Handle preflight
    if request.method == 'OPTIONS':
        return ('', 204, headers)
    
    if request.path == '/api/health' and request.method == 'GET':
        return json.dumps({'status': 'ok'}), 200, {**headers, 'Content-Type': 'application/json'}
    
    if request.path == '/api/recommend' and request.method == 'POST':
        try:
            data = request.json if hasattr(request, 'json') else json.loads(request.get_data(as_text=True))
            
            query = data.get('query', '').strip()
            content_filter = data.get('filter', 'All')
            top_n = data.get('top_n', 10)
            
            if not query:
                return json.dumps({'error': 'Query is required'}), 400, {**headers, 'Content-Type': 'application/json'}
            
            if df is None or vectorizer is None:
                return json.dumps({'error': 'Model not loaded'}), 500, {**headers, 'Content-Type': 'application/json'}
            
            # Filter by content type
            filtered_df = df.copy()
            if content_filter != 'All':
                filtered_df = filtered_df[filtered_df['type'] == content_filter]
            
            # Find match
            matches = filtered_df[
                filtered_df['title'].str.lower().str.contains(query.lower(), na=False)
            ]
            
            if matches.empty:
                response = json.dumps({'source': None, 'recommendations': []})
                return response, 200, {**headers, 'Content-Type': 'application/json'}
            
            source_movie = matches.iloc[0]
            source_idx_in_filtered = filtered_df.index.get_loc(source_movie.name)
            
            # Get similarities
            source_vector = tfidf_matrix[df.index.get_loc(source_movie.name)]
            filtered_indices = filtered_df.index.tolist()
            filtered_tfidf = tfidf_matrix[filtered_indices]
            
            similarities = cosine_similarity(source_vector, filtered_tfidf)[0]
            
            # Get top N
            top_indices = similarities.argsort()[-top_n-1:-1][::-1]
            recommendations = []
            
            for idx in top_indices:
                if idx != source_idx_in_filtered:
                    rec_movie = filtered_df.iloc[idx]
                    recommendations.append({
                        'title': rec_movie.get('title', 'Unknown'),
                        'year': str(rec_movie.get('year', 'N/A')),
                        'genres': str(rec_movie.get('genres', 'N/A')),
                        'imdb_rating': float(rec_movie.get('imdb_rating', 0)) if rec_movie.get('imdb_rating') else 'N/A',
                        'similarity': float(similarities[idx]),
                        'type': str(rec_movie.get('type', 'Movie')),
                    })
            
            source_data = {
                'title': str(source_movie.get('title', 'Unknown')),
                'year': str(source_movie.get('year', 'N/A')),
                'genres': str(source_movie.get('genres', 'N/A')),
                'imdb_rating': float(source_movie.get('imdb_rating', 0)) if source_movie.get('imdb_rating') else 'N/A',
                'type': str(source_movie.get('type', 'Movie')),
                'director': str(source_movie.get('director', 'N/A')),
                'cast': str(source_movie.get('cast', 'N/A')),
            }
            
            response = json.dumps({
                'source': source_data,
                'recommendations': recommendations[:top_n]
            })
            
            return response, 200, {**headers, 'Content-Type': 'application/json'}
        
        except Exception as e:
            return json.dumps({'error': str(e)}), 500, {**headers, 'Content-Type': 'application/json'}
    
    return json.dumps({'error': 'Not Found'}), 404, {**headers, 'Content-Type': 'application/json'}
