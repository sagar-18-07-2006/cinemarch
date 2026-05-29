import './globals.css'

export const metadata = {
  title: 'CineMatch – Find Your Next Watch',
  description: 'AI-Powered Movie & Series Recommendation System',
  icons: {
    icon: '🎬',
  },
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
