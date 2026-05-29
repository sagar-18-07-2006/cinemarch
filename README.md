<div align="center">

# 🎬 CineMatch
### AI-Powered Movie & Series Recommendation System

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com)
[![IMDb](https://img.shields.io/badge/IMDb-F5C518?style=for-the-badge&logo=imdb&logoColor=black)](https://imdb.com)

*Discover your next favourite watch — powered by TF-IDF & Cosine Similarity*

---

![CineMatch Banner](https://img.shields.io/badge/🎬%20CineMatch-Netflix%20Dark%20Theme-E50914?style=for-the-badge)

</div>

---

## 📌 Table of Contents

- [About](#-about)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Test Cases](#-test-cases)
- [Deployment](#-deployment)

---

## 🎯 About

**CineMatch** is a content-based movie and web series recommendation system built with a Netflix-inspired dark UI. Search for any title and instantly get intelligent recommendations based on genre, theme, era, rating tier, director, and cast — not just popularity.

> Built as a **Data Mining Project** using TF-IDF vectorization and Cosine Similarity on 20,000 IMDb titles.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 **Smart Search** | Substring matching with "Did you mean?" suggestions |
| 🎬 **Source Card** | Full details of your searched title — rating, cast, director, IMDb link |
| 🃏 **Recommendation Cards** | Top N results with genre tags, similarity %, rating bars |
| 📊 **Similarity Chart** | Interactive Plotly bar chart showing cosine similarity scores |
| 🎛️ **Filters** | Filter by content type — Movie, TV Series, Mini Series, TV Movie |
| 🕐 **Will Be Added Soon** | Graceful screen when a title isn't in the library |
| 🌑 **Netflix Dark Theme** | Full Netflix-style UI with red accents and dark backgrounds |
| ⚡ **Auto Model Build** | Model builds automatically on first run — no manual setup needed |

---

## 🧠 How It Works

CineMatch uses a **hybrid weighted TF-IDF + Cosine Similarity** approach:

```
Search Query
     │
     ▼
┌─────────────────────────────────────┐
│         Substring Matching          │
│   Finds all titles containing query │
└─────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│       Feature Soup (Weighted)       │
│                                     │
│  Inferred Subgenre  ████████ 4x     │
│  Genre Tags         ██████████ 5x   │
│  Content Type       ██████ 3x       │
│  Decade Bucket      ████ 2x         │
│  Rating Tier        ████ 2x         │
│  Director           ██ 1x           │
│  Lead Actor         ██ 1x           │
└─────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│    TF-IDF Vectorization             │
│    20,000 features, bigrams         │
└─────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│    Cosine Similarity                │
│    Ranked Top-N Results             │
└─────────────────────────────────────┘
     │
     ▼
   Results + Similarity Chart
```

### Why Subgenre Inference?

The IMDb dataset uses broad genre tags — `Action, Adventure, Drama` is shared by **Game of Thrones**, **Star Trek**, and **Mahabharat**. To fix this, CineMatch infers thematic subgenres from title text:

| Subgenre Token | Trigger Keywords |
|---|---|
| `medieval_fantasy` | dragon, throne, knight, viking, witch, magic... |
| `scifi_space` | space, galaxy, alien, robot, future... |
| `crime_thriller` | heist, murder, detective, cop, mafia... |
| `superhero` | avenger, batman, spider, marvel... |
| `horror` | zombie, demon, haunted, vampire... |

This ensures **Game of Thrones → House of the Dragon, Vikings** rather than random action shows.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| **Frontend** | Next.js 14 + React 18 + Tailwind CSS |
| **Backend** | Python Flask + scikit-learn |
| **ML Model** | TF-IDF Vectorization + Cosine Similarity |
| **Visualisation** | Plotly interactive charts |
| **Data Processing** | Pandas, NumPy |
| **Deployment** | Railway.app or Vercel |
| **Language** | Python 3.9+ / JavaScript/Node.js 18+ |

---

## 📊 Dataset

- **Source:** IMDb Top 20,000 Titles
- **Size:** 20,000 titles
- **Fields:** `title`, `year`, `type`, `genre`, `rating`, `votes`, `director`, `cast`, `runtime`, `imdb_url`

| Content Type | Count |
|---|---|
| 🎬 Movies | 15,978 |
| 📺 TV Series | 3,110 |
| 📽️ Mini Series | 637 |
| 🎥 TV Movies | 275 |
| **Total** | **20,000** |

**Rating range:** 1.0 ⭐ to 9.6 ⭐

---

## 📁 Project Structure

```
CineMatch/
│
├── frontend/               # Next.js React application
│   ├── app/
│   │   ├── page.js        # Main search UI
│   │   ├── layout.js
│   │   ├── globals.css    # Netflix dark theme
│   │   └── components/    # React components
│   ├── package.json
│   └── next.config.js
│
├── api/                    # Python API backend
│   ├── handler.py         # Vercel serverless function
│   └── index.py           # Flask development server
│
├── imdb_dataset.csv        # Movie database (20,000 titles)
├── tfidf_model.pkl         # Pre-built ML model
├── requirements.txt        # Python dependencies
│
└── DEPLOYMENT.md           # Complete deployment guide

```

**Auto-generated on first run:**
- `tfidf_model.pkl` — Machine learning model (binary pickle file)

---

## ⚙️ Installation & Local Development

### Prerequisites
- Python 3.9+
- Node.js 18+
- Git

### Option 1: Full Stack Development

**1. Clone the repository:**
```bash
git clone https://github.com/yourusername/cineematch.git
cd cineematch
```

**2. Build the ML model (first time only):**
```bash
pip install scikit-learn pandas numpy
python movie_analysis.py
# Creates: tfidf_model.pkl
```

**3. Install API dependencies:**
```bash
pip install -r requirements.txt
```

**4. Install frontend dependencies:**
```bash
cd frontend
npm install
```

**5. Run the application:**

Terminal 1 — Start Backend:
```bash
python api/index.py
# API running at http://localhost:8000
```

Terminal 2 — Start Frontend:
```bash
cd frontend
npm run dev
# Frontend at http://localhost:3000
```

### Option 2: Frontend Only
```bash
cd frontend
npm install
npm run dev
# Frontend at http://localhost:3000
# (requires backend running separately)
```

---

## 🌐 Live Demo

**🚀 Deploy your own in 2 minutes:**

See [DEPLOYMENT.md](DEPLOYMENT.md) for complete guide.

Recommended platforms:
- **Railway.app** ✅ (Best for Python projects)
- **Vercel** (Best for Next.js)
- **Render** (Good alternative)


1. **Type** any movie or series name in the search bar
2. **View** the source card with full details of your searched title
3. **Browse** the recommendation cards below with similarity percentages
4. **Analyse** the cosine similarity chart to understand match strength
5. **Filter** by content type (Movie, TV Series, Mini Series, TV Movie)

### Quick Search Examples

| Search | What You Get |
|---|---|
| `Game of Thrones` | House of the Dragon, Vikings, The Last Kingdom |
| `Breaking Bad` | Better Call Saul, Ozark, Narcos |
| `Inception` | Interstellar, The Matrix, Tenet |
| `Stranger Things` | Dark, The OA, Haunting of Hill House |
| `Parasite` | Memories of Murder, Oldboy, The Host |

---

## 🌐 Deployment

🚀 **Deploy in 2 minutes** to Railway, Vercel, or Render!

See [DEPLOYMENT.md](DEPLOYMENT.md) for complete step-by-step guides.

**Recommended Setup:**
1. **Railway.app** ✅ — Best for this Python + Next.js stack
2. **Vercel** — Alternative for Next.js
3. **Render** — Good general purpose option

Quick deploy script:
```bash
chmod +x deploy-railway.sh
./deploy-railway.sh
```

Or use the Vercel script:
```bash
chmod +x deploy-vercel.sh
./deploy-vercel.sh
```

---

## 👨‍💻 Author

**Lakshya**
- GitHub: [@Lakshya438](https://github.com/Lakshya438)

---

## 📄 License

This project is for educational purposes as part of a Data Mining course project.

---

<div align="center">

Made with ❤️ and 🎬 | Data Mining Project 2026

⭐ Star this repo if you found it useful!

</div>
