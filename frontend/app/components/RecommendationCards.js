'use client'

export default function RecommendationCards({ recommendations }) {
  return (
    <div className="mt-12">
      <h3 className="text-2xl font-bold mb-6">🎬 Recommended For You</h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {recommendations.map((rec, idx) => (
          <div key={idx} className="card hover:shadow-lg">
            <h4 className="font-bold text-lg mb-2 truncate">{rec.title}</h4>
            
            <div className="mb-3">
              <div className="flex items-center gap-2 mb-2">
                <span className="text-sm text-gray-400">Similarity</span>
                <span className="text-red-500 font-bold">{(rec.similarity * 100).toFixed(1)}%</span>
              </div>
              <div className="w-full bg-gray-700 rounded-full h-2">
                <div
                  className="bg-red-700 h-2 rounded-full"
                  style={{ width: `${rec.similarity * 100}%` }}
                ></div>
              </div>
            </div>

            <p className="text-sm text-gray-400 mb-2">{rec.year || 'N/A'}</p>
            <p className="text-sm text-gray-300 mb-3">{rec.genres?.split(',').slice(0, 2).join(', ') || 'N/A'}</p>
            <p className="text-sm text-gray-400">⭐ {rec.imdb_rating || 'N/A'}/10</p>
          </div>
        ))}
      </div>
    </div>
  )
}
