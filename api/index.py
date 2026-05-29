"""
Vercel Serverless API for CineMatch Recommendations
"""

import json
import pickle
import os
from typing import Dict
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

# Global state for model
_model_cache = {}

def load_model():
    """Load model from cache or disk"""
    if 'vectorizer' in _model_cache:
        return _model_cache
    
    # Load CSV dataset
    csv_path = os.path.join(os.path.dirname(__file__), '../imdb_dataset.csv')
    df = pd.read_csv(csv_path)
    
    # Load or build vectorizer
    pkl_path = os.path.join(os.path.dirname(__file__), '../tfidf_model.pkl')
    
    try:
        with open(pkl_path, 'rb') as f:
            vectorizer = pickle.load(f)
            tfidf_matrix = vectorizer.transform(df['feature_soup'].fillna(''))
    except:
        # Build model if not found
        vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform(df['feature_soup'].fillna(''))
        with open(pkl_path, 'wb') as f:
            pickle.dump(vectorizer, f)
    
    _model_cache['vectorizer'] = vectorizer
    _model_cache['tfidf_matrix'] = tfidf_matrix
    _model_cache['df'] = df
    
    return _model_cache

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Main recommendation endpoint"""
    try:
        data = request.json
        query = data.get('query', '').strip()
        content_filter = data.get('filter', 'All')
        top_n = data.get('top_n', 10)
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        # Load model
        model = load_model()
        df = model['df']
        vectorizer = model['vectorizer']
        tfidf_matrix = model['tfidf_matrix']
        
        # Filter by content type
        filtered_df = df.copy()
        if content_filter != 'All':
            filtered_df = filtered_df[filtered_df['type'] == content_filter]
        
        # Find exact or substring match
        matches = filtered_df[
            filtered_df['title'].str.lower().str.contains(query.lower(), na=False)
        ]
        
        if matches.empty:
            return jsonify({'source': None, 'recommendations': []}), 200
        
        source_movie = matches.iloc[0]
        source_idx = filtered_df.index.get_loc(source_movie.name)
        
        # Get TF-IDF vector and compute similarities
        source_vector = tfidf_matrix[filtered_df.index.get_loc(source_movie.name)]
        filtered_tfidf = tfidf_matrix[filtered_df.index]
        
        similarities = cosine_similarity(source_vector, filtered_tfidf)[0]
        
        # Get top recommendations
        top_indices = similarities.argsort()[-top_n-1:-1][::-1]
        recommendations = []
        
        for idx in top_indices:
            if idx != source_idx:
                rec_movie = filtered_df.iloc[idx]
                recommendations.append({
                    'title': rec_movie['title'],
                    'year': rec_movie.get('year', 'N/A'),
                    'genres': rec_movie.get('genres', 'N/A'),
                    'imdb_rating': rec_movie.get('imdb_rating', 'N/A'),
                    'similarity': float(similarities[idx]),
                    'type': rec_movie.get('type', 'Movie'),
                })
        
        source_data = {
            'title': source_movie['title'],
            'year': source_movie.get('year', 'N/A'),
            'genres': source_movie.get('genres', 'N/A'),
            'imdb_rating': source_movie.get('imdb_rating', 'N/A'),
            'type': source_movie.get('type', 'Movie'),
            'director': source_movie.get('director', 'N/A'),
            'cast': source_movie.get('cast', 'N/A'),
            'imdb_url': f"https://www.imdb.com/title/{source_movie.get('tconst', '')}/",
        }
        
        return jsonify({
            'source': source_data,
            'recommendations': recommendations[:top_n]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8000)
