# AI Model Inference API

🚀 Production-ready AI inference API built with FastAPI, Transformers, Docker, and AWS ECS.
Designed with real-world backend principles: validation, logging, rate limiting, and scalable deployment.

## 🔥 Features
⚡ FastAPI-based REST API
🤖 NLP model inference (sentiment analysis)
✅ Input validation using Pydantic
📦 Structured JSON responses
🧠 Robust error handling
📝 Request logging with unique request IDs
⏱️ Rate limiting (anti-abuse)
🐳 Dockerized application
☁️ Deployed on AWS ECS (Fargate)
🌐 Public endpoint via Load Balancer

## 🏗️ Architecture
Client → Load Balancer → ECS (Fargate) → FastAPI → ML Model
                         ↑
                        ECR (Docker Image)

## 📁 Project Structure
app/
├── main.py              # Entry point
├── routes/              # API routes
├── services/            # Model logic
├── models/              # Request/response schemas
└── core/                # Logging, rate limiting

Dockerfile
requirements.txt

## ⚙️ Local Setup
1. Clone Repo
git clone https://github.com/<your-username>/ai-inference-service.git
cd ai-inference-service

2. Create Virtual Environment
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)

3. Install Dependencies
pip install -r requirements.txt

4. Run Server
uvicorn app.main:app --reload

5. Test API

Open:

http://127.0.0.1:8000/docs

## 🧪 API Usage
POST /predict
Request:
{
  "text": "this is amazing"
}

Response:
{
  "success": true,
  "data": {
    "label": "POSITIVE",
    "score": 0.99
  },
  "error": null
}

## 🐳 Docker Usage
Build Image
docker build -t ai-inference-service .

Run Container
docker run -p 8000:8000 ai-inference-service

## ☁️ AWS Deployment

Deployed using:

AWS ECS (Fargate)
AWS ECR (container registry)
Application Load Balancer

## Steps Overview

Build Docker image
Push to ECR
Create ECS cluster
Define task & service
Configure load balancer
Enable public access
