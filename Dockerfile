FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend ./backend
COPY frontend ./frontend
COPY data ./data
ENV DATABASE_URL=sqlite:////app/data/ads.db
EXPOSE 8000
# Pass GEMINI_API_KEY, GOOGLE_CLOUD_PROJECT and JWT_SECRET_KEY at run time, e.g. docker run --env-file .env
CMD ["uvicorn", "backend.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
