'use client'

import { useState } from 'react'
import axios from 'axios'
import SearchBar from './components/SearchBar'
import SourceCard from './components/SourceCard'
import RecommendationCards from './components/RecommendationCards'
import SimilarityChart from './components/SimilarityChart'
import './globals.css'

export default function Home() {
  const [searchQuery, setSearchQuery] = useState('')
  const [sourceMovie, setSourceMovie] = useState(null)
  const [recommendations, setRecommendations] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [contentFilter, setContentFilter] = useState('All')

  const handleSearch = async (query) => {
    setSearchQuery(query)
    setLoading(true)
    setError(null)

    try {
      const response = await axios.post(
        `${process.env.NEXT_PUBLIC_API_URL}/api/recommend`,
        {
          query,
          filter: contentFilter,
          top_n: 10,
        }
      )

      if (response.data.source) {
        setSourceMovie(response.data.source)
        setRecommendations(response.data.recommendations || [])
      } else {
        setError('Movie not found in database. Try another title!')
        setSourceMovie(null)
        setRecommendations([])
      }
    } catch (err) {
      setError('Error fetching recommendations. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-netflix-dark text-white">
      {/* Header */}
      <header className="border-b border-red-700 py-6 px-4">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-4xl font-bold mb-2 tracking-wider">🎬 CineMatch</h1>
          <p className="text-gray-400">Discover your next favourite watch — powered by AI</p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto px-4 py-8">
        {/* Search & Filter */}
        <SearchBar onSearch={handleSearch} loading={loading} />

        <div className="mb-6">
          <label className="text-sm text-gray-400 mr-4">Filter:</label>
          <select
            value={contentFilter}
            onChange={(e) => setContentFilter(e.target.value)}
            className="bg-gray-800 text-white px-4 py-2 rounded border border-gray-700 focus:border-red-700 outline-none"
          >
            <option>All</option>
            <option>Movie</option>
            <option>TV Series</option>
            <option>TV Movie</option>
            <option>Mini Series</option>
          </select>
        </div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-900 border border-red-700 text-red-100 px-4 py-3 rounded mb-6">
            {error}
          </div>
        )}

        {/* Results */}
        {sourceMovie && (
          <>
            <SourceCard movie={sourceMovie} />
            {recommendations.length > 0 && (
              <>
                <SimilarityChart data={recommendations} />
                <RecommendationCards recommendations={recommendations} />
              </>
            )}
          </>
        )}

        {!sourceMovie && !loading && searchQuery && !error && (
          <div className="text-center py-12">
            <p className="text-gray-400">No results. Try searching for another title.</p>
          </div>
        )}
      </main>
    </div>
  )
}
