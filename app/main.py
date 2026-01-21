"""
Chatbot API Server - Production-ready REST API.

Usage:
    Development: python app/main.py
    Production:  gunicorn app.main:app -b 0.0.0.0:5000
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot_rag import ChatbotAPI
import os
import logging
from functools import wraps
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
DOCUMENTS_PATH = os.environ.get("DOCUMENTS_PATH", "./documents")
MODEL_NAME = os.environ.get("MODEL_NAME", "llama3.2")
API_KEY = os.environ.get("API_KEY", None)  # Optional API key protection

# Initialize chatbot
logger.info(f"Loading documents from: {DOCUMENTS_PATH}")
logger.info(f"Using model: {MODEL_NAME}")

try:
    bot = ChatbotAPI(DOCUMENTS_PATH, model_name=MODEL_NAME)
    logger.info(f"Loaded {len(bot.get_document_sources())} documents")
except Exception as e:
    logger.error(f"Failed to initialize chatbot: {e}")
    bot = None


def require_api_key(f):
    """Decorator to require API key if configured."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if API_KEY:
            provided_key = request.headers.get('X-API-Key')
            if provided_key != API_KEY:
                return jsonify({'error': 'Invalid or missing API key'}), 401
        return f(*args, **kwargs)
    return decorated


def log_request(f):
    """Decorator to log requests."""
    @wraps(f)
    def decorated(*args, **kwargs):
        start = time.time()
        result = f(*args, **kwargs)
        duration = time.time() - start
        logger.info(f"{request.method} {request.path} - {duration:.2f}s")
        return result
    return decorated


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    if bot is None:
        return jsonify({
            'status': 'unhealthy',
            'error': 'Chatbot not initialized'
        }), 503
    
    return jsonify({
        'status': 'healthy',
        'model': MODEL_NAME,
        'documents': len(bot.get_document_sources())
    })


@app.route('/api/chat', methods=['POST'])
@require_api_key
@log_request
def chat():
    """
    Chat endpoint - Ask a question.
    
    Request:
        POST /api/chat
        Content-Type: application/json
        X-API-Key: your-api-key (if configured)
        
        {"question": "Your question here"}
    
    Response:
        {
            "question": "...",
            "answer": "...",
            "sources": [...],
            "response_time": 1.23
        }
    """
    if bot is None:
        return jsonify({'error': 'Chatbot not available'}), 503
    
    data = request.json
    
    if not data or 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400
    
    question = data['question'].strip()
    
    if not question:
        return jsonify({'error': 'Empty question'}), 400
    
    if len(question) > 1000:
        return jsonify({'error': 'Question too long (max 1000 chars)'}), 400
    
    start = time.time()
    
    try:
        answer = bot.ask(question)
        response_time = time.time() - start
        
        return jsonify({
            'question': question,
            'answer': answer,
            'sources': bot.get_document_sources(),
            'response_time': round(response_time, 2)
        })
    
    except Exception as e:
        logger.error(f"Error processing question: {e}")
        return jsonify({'error': 'Failed to process question'}), 500


@app.route('/api/sources', methods=['GET'])
@require_api_key
def sources():
    """Get list of loaded documents."""
    if bot is None:
        return jsonify({'error': 'Chatbot not available'}), 503
    
    return jsonify({
        'sources': bot.get_document_sources(),
        'count': len(bot.get_document_sources())
    })


@app.route('/api/stats', methods=['GET'])
@require_api_key
def stats():
    """Get chatbot statistics."""
    if bot is None:
        return jsonify({'error': 'Chatbot not available'}), 503
    
    return jsonify(bot.get_stats())


@app.route('/api/reload', methods=['POST'])
@require_api_key
def reload():
    """Reload documents (admin only)."""
    if bot is None:
        return jsonify({'error': 'Chatbot not available'}), 503
    
    try:
        bot.reload_documents()
        logger.info(f"Documents reloaded: {len(bot.get_document_sources())} documents")
        
        return jsonify({
            'message': 'Documents reloaded successfully',
            'count': len(bot.get_document_sources())
        })
    
    except Exception as e:
        logger.error(f"Failed to reload documents: {e}")
        return jsonify({'error': 'Failed to reload documents'}), 500


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "false").lower() == "true"
    
    logger.info(f"Starting server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)

