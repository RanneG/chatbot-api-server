# Chatbot API Server

🚀 **Production-ready REST API for RAG-powered chatbots.**

Deploy your chatbot with Docker • Zero configuration • Ready for production

## ✨ Features

- **REST API** - Simple HTTP endpoints
- **Docker Ready** - One command deployment
- **Auto-scales** - Handles multiple requests
- **Health Checks** - Monitoring built-in
- **API Key Protection** - Optional security
- **Local AI** - Uses Ollama (no API costs after deployment)

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repo
git clone https://github.com/RanneG/chatbot-api-server.git
cd chatbot-api-server

# Add your documents
cp /path/to/your/docs/* ./documents/

# Run with Docker Compose
docker-compose up -d

# Test it
curl http://localhost:5000/health
```

### Option 2: Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment
export DOCUMENTS_PATH=./documents
export MODEL_NAME=llama3.2

# Run server
python app/main.py
```

## 📡 API Endpoints

### Health Check
```bash
GET /health

Response: {"status": "healthy", "documents": 5}
```

### Chat
```bash
POST /api/chat
Content-Type: application/json

{"question": "What is this document about?"}

Response:
{
  "question": "...",
  "answer": "...",
  "sources": ["doc1.pdf", "doc2.md"],
  "response_time": 1.23
}
```

### List Sources
```bash
GET /api/sources

Response: {"sources": ["doc1.pdf", "doc2.md"], "count": 2}
```

### Statistics
```bash
GET /api/stats

Response: {"model": "llama3.2", "documents_loaded": 5, ...}
```

### Reload Documents
```bash
POST /api/reload

Response: {"message": "Documents reloaded", "count": 5}
```

## 🐳 Docker Deployment

### Basic Deployment

```bash
docker-compose up -d
```

### With Custom Documents

```yaml
# docker-compose.yml
services:
  chatbot-api:
    volumes:
      - /path/to/your/documents:/app/documents:ro
```

### With API Key Protection

```yaml
# docker-compose.yml
services:
  chatbot-api:
    environment:
      - API_KEY=your-secret-key
```

Then include header in requests:
```bash
curl -H "X-API-Key: your-secret-key" http://localhost:5000/api/chat
```

## ☁️ Cloud Deployment

### DigitalOcean

1. Create a Droplet (4GB RAM minimum)
2. SSH into the droplet
3. Install Docker:
   ```bash
   curl -fsSL https://get.docker.com | sh
   ```
4. Clone and run:
   ```bash
   git clone https://github.com/RanneG/chatbot-api-server.git
   cd chatbot-api-server
   docker-compose up -d
   ```

### AWS EC2

1. Launch EC2 instance (t3.medium or larger)
2. Install Docker
3. Clone and run (same as above)

### Railway / Render

1. Connect your GitHub repo
2. Set environment variables
3. Deploy!

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DOCUMENTS_PATH` | `./documents` | Path to documents folder |
| `MODEL_NAME` | `llama3.2` | Ollama model to use |
| `PORT` | `5000` | Server port |
| `DEBUG` | `false` | Enable debug mode |
| `API_KEY` | None | API key for protection |

## 📁 Adding Documents

Put your documents in the `documents/` folder:

```
documents/
├── product_manual.pdf
├── faq.md
├── policies/
│   └── returns.txt
└── guides/
    └── setup.docx
```

Supported formats: PDF, DOCX, TXT, MD, HTML, JSON, code files

## 💰 Cost

| Component | Cost |
|-----------|------|
| This server | **Free** |
| Ollama | **Free** |
| DigitalOcean Droplet | **$20-40/mo** |
| AWS EC2 t3.medium | **$30-50/mo** |

**Total: ~$20-50/month for unlimited queries!**

## 📊 Performance

- **Response time**: 1-5 seconds (depends on model/hardware)
- **Concurrent requests**: 10-50 (depends on hardware)
- **Memory usage**: 4-8 GB (depends on model)

### Recommended Hardware

| Use Case | RAM | CPU |
|----------|-----|-----|
| Light (personal) | 4GB | 2 cores |
| Medium (team) | 8GB | 4 cores |
| Heavy (production) | 16GB+ | 8+ cores |

## 🔒 Security

### API Key Protection

```bash
# Set API key
export API_KEY=your-secret-key

# Requests must include header
curl -H "X-API-Key: your-secret-key" ...
```

### HTTPS

For production, use a reverse proxy (nginx) with SSL:

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://localhost:5000;
    }
}
```

## 🐛 Troubleshooting

### "Ollama connection refused"
```bash
# Check if Ollama is running
docker exec chatbot-api ollama list
```

### "No documents found"
```bash
# Check documents are mounted
docker exec chatbot-api ls /app/documents
```

### "Out of memory"
- Increase container memory limit
- Use a smaller model (e.g., `llama3.2:1b`)

## 📝 License

MIT License - see [LICENSE](LICENSE)

## 🔗 Related

- [chatbot-rag-core](https://github.com/RanneG/chatbot-rag-core) - Core library
- [cursor_linkup_mcp](https://github.com/RanneG/cursor_linkup_mcp) - Cursor IDE integration

---

**Ready to deploy your chatbot? Start with Docker Compose!** 🚀

