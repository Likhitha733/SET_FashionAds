# Context-Aware Fashion Ad Generator

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-red.svg)

An AI-powered system that generates personalized fashion advertisements using multimodal context including weather, location, events, and user preferences. This project combines text-to-image synthesis with context enrichment using Google Gemini and Stable Diffusion models.

## 📸 Screenshots

| Generate an ad | Generated ad |
|---|---|
| ![Generate ad](screenshots/03-generate-ad-image.png) | ![Generated ad](screenshots/04-generated-sample-ad-for-text.png) |
| **A/B variants** | **Manage and search ads** |
| ![Variants](screenshots/08-generating-variants.png) | ![Manage ads](screenshots/07-search-manage-ads.png) |

More screens (sign-up, templates, download) are in the [`screenshots/`](screenshots/) folder.

## 🎯 Features

- **Multimodal Ad Generation**: Create fashion ads from product descriptions and images
- **Context-Aware**: Enrich ads with weather, location, and trending event data
- **High Performance**: 97% generation success rate with 4× throughput improvement
- **Virtual Try-On**: Integrated try-on capabilities for personalized experiences
- **User Study Validated**: 73.3% user preference for context-aware ads

## 📊 Performance Metrics

- **Generation Success Rate**: 97.0%
- **Mean Latency**: 26.3 seconds
- **Throughput Improvement**: 4× over synchronous prompting
- **Evaluation Scenarios**: 80 test cases
- **User Study Size**: n=15 participants

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Cloud Platform account (for Vertex AI access)
- At least 8GB RAM
- GPU recommended (but not required)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Likhitha733/SET_FashionAds.git
cd SET_FashionAds
```

2. **Create and activate virtual environment**
```bash
python -m venv venv

# On Windows
venv\\Scripts\\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
cd backend
pip install -r requirements.txt
```

4. **Set up environment variables**

Copy [`.env.example`](.env.example) to `backend/.env` and fill in your own keys. The service-account JSON for Vertex AI goes anywhere outside the repo; point `GOOGLE_APPLICATION_CREDENTIALS` at it. `.env` and key files are listed in `.gitignore`, so they are never committed.

## 🏃‍♂️ Running the Application

### Method 1: Run Backend and Frontend Separately

**Terminal 1 - Start FastAPI Backend:**
```bash
cd backend/api
uvicorn main:app --reload --port 8000
```

Backend will be available at: `http://localhost:8000`
API Documentation: `http://localhost:8000/docs`

**Terminal 2 - Start Streamlit Frontend:**
```bash
cd frontend/streamlit_app
streamlit run app.py
```

Frontend will be available at: `http://localhost:8501`

## 📁 Project Structure

```
SET_FashionAds/
├── backend/
│   ├── api/                 # FastAPI app (main.py) and services: LLM, image, A/B testing, analytics, export
│   ├── db/                  # SQLAlchemy models and database setup
│   ├── mcp/                 # MCP context server
│   ├── sources/             # Weather and geo context sources
│   ├── try_on/              # Virtual try-on server
│   ├── services/, utils/    # Data loading and error handling
│   └── requirements.txt
├── frontend/streamlit_app/  # Streamlit UI (app.py, api.py)
├── data/                    # Evaluation and benchmark CSVs
├── docs/                    # M.Tech thesis (LaTeX source and PDF)
├── screenshots/             # UI screenshots
├── .env.example             # Environment variables template
└── README.md
```

## 🔧 API Endpoints

### Generate Ad
```http
POST /api/generate-ad
Content-Type: application/json

{
  "product_description": "Blue denim jacket",
  "product_image_url": "https://example.com/image.jpg",
  "context": {
    "weather": "sunny",
    "location": "New York",
    "event": "summer festival"
  }
}
```

### Other endpoints
- `POST /register`, `POST /login`: JWT sign-up and sign-in
- `POST /api/generate-ad-with-image`: generate from a reference image
- `POST /api/generate-ab-variants`, `GET /api/ab-test/{parent_ad_id}/compare`: A/B variants
- `GET /api/my-ads`, `GET /api/search-ads`: ad history and search
- `GET /api/my-analytics`, `GET /api/dashboard-summary`: analytics

Full interactive docs are at `/docs` once the backend is running.

## 🛠️ Technologies Used

- **Backend**: FastAPI, Python 3.8+
- **Frontend**: Streamlit
- **AI Models**: 
  - Google Gemini (LLM)
  - Stable Diffusion (Image Generation)
  - Vertex AI (Model Deployment)
- **Database**: SQLAlchemy with SQLite/PostgreSQL
- **Cloud**: Google Cloud Platform (GCP)

## 📈 Evaluation Results

- Evaluated across **80 diverse scenarios**
- **97.0% generation success rate**
- **26.3s mean latency** for complete ad generation
- **4× throughput improvement** over synchronous approaches
- User study (n=15) showed **73.3% preference** for context-aware ads


## 📝 License

MIT. See [LICENSE](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 👤 Author

**Sai Likhitha Bollu**
- GitHub: [@Likhitha733](https://github.com/Likhitha733)
- LinkedIn: [bollu-sai-likhitha](https://linkedin.com/in/bollu-sai-likhitha)
- Email: likhithabollu733@gmail.com

## 🙏 Acknowledgments
- Google Cloud Platform for Vertex AI access
- Research advisors and peer reviewers

## 📞 Support

Questions or issues: open an issue on GitHub or email likhithabollu733@gmail.com.

---

⭐ If you find this project useful, please consider giving it a star!

