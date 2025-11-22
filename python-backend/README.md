# Edge LLM Chat - Python Backend

This Flask backend wraps your existing LLMHandler code and provides a REST API for the web interface.

## Setup Instructions

### 1. Install Dependencies

```bash
cd python-backend
pip install -r requirements.txt
```

### 2. File Structure

Place your files in this structure:

```
python-backend/
├── app.py                    # Flask server (provided)
├── llm_handler.py           # Your existing LLMHandler class
├── requirements.txt         # Python dependencies (provided)
└── models/                  # Your model files
    ├── llama-2-7b-chat.Q2_K.gguf
    └── tinyllama-1.1b-chat-v1.0.Q2_K.gguf
```

### 3. Copy Your Existing Code

1. Copy your `llm_handler.py` file (containing the LLMHandler class) into the `python-backend/` directory
2. Create a `models/` directory and place your `.gguf` model files there
3. Update the model paths in `app.py` if needed (lines 16-19)

### 4. Run the Backend

```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### Health Check
```
GET /health
Response: {"status": "ok", "available_models": [...]}
```

### Generate Response
```
POST /generate
Body: {
  "model": "llama-2-7b",  // or "tinyllama-1.1b"
  "prompt": "Your prompt here"
}
Response: {
  "response": "Model's response",
  "response_time": 1.234,
  "model": "llama-2-7b"
}
```

## How It Works

1. **Lazy Loading**: Models are only loaded when first requested (not at startup)
2. **Caching**: Once a model is loaded, it stays in memory for faster subsequent requests
3. **CORS Enabled**: The API can be accessed from the React frontend running on a different port
4. **Error Handling**: Proper error messages are returned for invalid requests

## Integration with Your Existing Code

The Flask app uses your existing code without modification:
- Imports your `LLMHandler` class
- Uses the same template system
- Calls `handler.prompt(prompt)` exactly as your original code does
- The only change is replacing the benchmark loop with interactive HTTP endpoints

## Troubleshooting

### Port Already in Use
If port 5000 is busy, change it in `app.py` line 95:
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```
And update the frontend URL in `src/pages/Index.tsx` line 24.

### Models Not Found
Ensure your model files are in the correct path relative to `app.py`

### Import Error for llm_handler
Make sure `llm_handler.py` is in the same directory as `app.py`
