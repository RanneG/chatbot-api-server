#!/bin/bash
set -e

echo "🤖 Starting Chatbot API Server..."

# Start Ollama in background
echo "📦 Starting Ollama..."
ollama serve &
sleep 5

# Pull model if not exists
echo "📥 Checking model: $MODEL_NAME..."
ollama pull $MODEL_NAME || true

# Start the API server
echo "🚀 Starting Flask server on port $PORT..."
exec gunicorn app.main:app \
    --bind 0.0.0.0:$PORT \
    --workers 2 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -

