"""
Flask Backend for Edge LLM Chat
This wraps your existing LLMHandler code and provides a REST API
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import time

# Import your existing LLMHandler
from llm_handler import LLMHandler

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configure logging
logging.basicConfig(level=logging.INFO)

# Model configurations
MODELS = {
    "llama-2-7b": "./models/llama-2-7b-chat.Q2_K.gguf",
    "tinyllama-1.1b": "./models/tinyllama-1.1b-chat-v1.0.Q2_K.gguf"
}

template_tiny = """<|system|>
                   You are a smart mini computer named Raspberry Pi. 
                   Write a short but funny answer.</s>
                   <|user|>
                   {question}</s>
                   <|assistant|>"""

# Store LLM handlers for each model (lazy loading)
llm_handlers = {}

def get_or_create_handler(model_key):
    """Get existing handler or create new one"""
    if model_key not in llm_handlers:
        model_path = MODELS[model_key]
        logging.info(f"Initializing model: {model_path}")
        llm_handlers[model_key] = LLMHandler(
            model_path, 
            template_tiny, 
            enable_tts=False
        )
    return llm_handlers[model_key]

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok", "available_models": list(MODELS.keys())})

@app.route('/generate', methods=['POST'])
def generate():
    """
    Generate response from selected model
    Expected JSON: {"model": "model-key", "prompt": "user prompt"}
    """
    try:
        data = request.get_json()
        model_key = data.get('model')
        prompt = data.get('prompt')
        
        if not model_key or not prompt:
            return jsonify({"error": "Missing model or prompt"}), 400
        
        if model_key not in MODELS:
            return jsonify({"error": f"Invalid model: {model_key}"}), 400
        
        # Get or create handler
        handler = get_or_create_handler(model_key)
        
        # Generate response
        logging.info(f"Generating response for: {prompt[:50]}...")
        start_time = time.time()
        # response = handler.prompt(prompt)
        response = handler.prompt(user_input=prompt)
        end_time = time.time()
        
        response_time = end_time - start_time
        logging.info(f"Response generated in {response_time:.3f}s")
        
        return jsonify({
            "response": response,
            "response_time": response_time,
            "model": model_key
        })
        
    except Exception as e:
        logging.error(f"Error generating response: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Edge LLM Chat Backend Server")
    print("="*60)
    print(f"📍 Server will run on: http://localhost:5000")
    print(f"📦 Available models: {list(MODELS.keys())}")
    print(f"⚡ Ready to serve requests from React frontend")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
