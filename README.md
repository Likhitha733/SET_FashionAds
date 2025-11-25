# Context-Aware Fashion Ad Generator

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-red.svg)

An AI-powered system that generates personalized fashion advertisements using multimodal context including weather, location, events, and user preferences. This project combines text-to-image synthesis with context enrichment using Google Gemini and Stable Diffusion models.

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

Create a `.env` file in the `backend` directory:
```bash
GCP_PROJECT_ID=your-project-id
VERTEX_AI_LOCATION=us-central1
GEMINI_API_KEY=your-gemini-api-key
DATABASE_URL=sqlite:///./ads.db
```

## 🏃‍♂️ Running the Application

### Method 1: Run Backend and Frontend Separately

**Terminal 1 - Start FastAPI Backend:**
```bash
cd backend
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

### Method 2: Run with Docker (Coming Soon)

```bash
docker-compose up --build
```

## 📁 Project Structure

```
SET_FashionAds/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── models/              # Data models
│   ├── services/            # Business logic
│   ├── api/                 # API endpoints
│   └── requirements.txt     # Python dependencies
├── frontend/
│   └── streamlit_app/
│       └── app.py           # Streamlit UI
├── data/                    # Sample data and datasets
├── docs/                    # Documentation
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

### Get Ad History
```http
GET /api/ads
```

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

For questions or issues, please:
1. Check the [API Documentation](http://localhost:8000/docs) when running locally
2. Open an issue on GitHub
3. Contact via email: likhithabollu733@gmail.com

---

⭐ If you find this project useful, please consider giving it a star!

