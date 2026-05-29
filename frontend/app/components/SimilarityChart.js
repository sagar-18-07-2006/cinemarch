'use client'

import dynamic from 'next/dynamic'

const Plot = dynamic(() => import('react-plotly.js'), { ssr: false })

export default function SimilarityChart({ data }) {
  if (!data || data.length === 0) return null

  const chartData = [
    {
      x: data.map(d => d.title).slice(0, 10),
      y: data.map(d => (d.similarity * 100).toFixed(1)).slice(0, 10),
      type: 'bar',
      marker: {
        color: '#e50914',
      },
    },
  ]

  const layout = {
    title: 'Similarity Scores',
    xaxis: { title: 'Movie Title' },
    yaxis: { title: 'Similarity %' },
    plot_bgcolor: '#1a1a1a',
    paper_bgcolor: '#141414',
    font: { color: '#e5e5e5' },
    margin: { b: 100 },
  }

  return (
    <div className="mb-8 bg-gray-900 rounded p-4">
      <Plot
        data={chartData}
        layout={layout}
        style={{ width: '100%', height: '400px' }}
        config={{ responsive: true }}
      />
    </div>
  )
}
