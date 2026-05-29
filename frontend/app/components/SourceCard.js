'use client'

export default function SourceCard({ movie }) {
  const rating = movie.imdb_rating || 'N/A'
  const genres = movie.genres?.split(',').slice(0, 3).join(', ') || 'N/A'

  return (
    <div className="card mb-8 bg-gradient-to-r from-red-900 to-gray-900">
      <div className="flex gap-6">
        {movie.poster_url && (
          <div className="flex-shrink-0">
            <img
              src={movie.poster_url}
              alt={movie.title}
              className="w-32 h-48 rounded object-cover"
              onError={(e) => {
                e.target.style.display = 'none'
              }}
            />
          </div>
        )}
        <div className="flex-1">
          <h2 className="text-3xl font-bold mb-2">{movie.title}</h2>
          <p className="text-gray-400 mb-4">{movie.year || 'N/A'}</p>
          
          <div className="mb-4">
            <span className="inline-block bg-red-700 px-3 py-1 rounded text-sm mr-2 mb-2">
              ⭐ {rating}/10
            </span>
            <span className="inline-block bg-gray-700 px-3 py-1 rounded text-sm mr-2 mb-2">
              {movie.type || 'Movie'}
            </span>
          </div>

          <p className="text-gray-300 mb-4"><strong>Genres:</strong> {genres}</p>
          <p className="text-gray-300 mb-4"><strong>Director:</strong> {movie.director || 'N/A'}</p>
          <p className="text-gray-300 mb-4"><strong>Cast:</strong> {movie.cast || 'N/A'}</p>

          {movie.imdb_url && (
            <a
              href={movie.imdb_url}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-block bg-red-700 hover:bg-red-800 text-white px-4 py-2 rounded transition"
            >
              View on IMDb →
            </a>
          )}
        </div>
      </div>
    </div>
  )
}
