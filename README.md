# Edge LLM Chat - Complete Setup Guide

A modern web interface for running local LLM models on edge devices.

## 🎯 Architecture

This application consists of two parts:

1. **React Frontend** (this project) - Modern web UI with model selection and chat
2. **Python Flask Backend** - Wraps your existing LLM code and provides REST API

## 🚀 Quick Start

### Part 1: Setup Python Backend

#### Step 1: Prepare Backend Directory
```bash
cd python-backend
```

#### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Step 3: Add Your Files

Copy your existing files into the `python-backend/` directory:

1. **llm_handler.py** - Your LLMHandler class
2. **models/** directory with your .gguf files:
   - `llama-2-7b-chat.Q2_K.gguf`
   - `tinyllama-1.1b-chat-v1.0.Q2_K.gguf`

Your structure should look like:
```
python-backend/
├── app.py
├── llm_handler.py          ← Your file
├── requirements.txt
└── models/                 ← Your directory
    ├── llama-2-7b-chat.Q2_K.gguf
    └── tinyllama-1.1b-chat-v1.0.Q2_K.gguf
```

#### Step 4: Start Backend Server
```bash
python app.py
```

You should see:
```
============================================================
🚀 Edge LLM Chat Backend Server
============================================================
📍 Server will run on: http://localhost:5000
📦 Available models: ['llama-2-7b', 'tinyllama-1.1b']
⚡ Ready to serve requests from React frontend
============================================================
```

### Part 2: Setup React Frontend

#### Step 1: Install Dependencies
```bash
npm install
```

#### Step 2: Start Development Server
```bash
npm run dev
```

#### Step 3: Open Browser
Navigate to `http://localhost:8080`

## 💡 Usage

1. **Select a Model** - Choose from the dropdown (Llama 2 7B or TinyLlama 1.1B)
2. **Enter Your Prompt** - Type your question or instruction
3. **Send** - Click the button or press Enter
4. **View Response** - See the model's response with timing information

## 🔧 Configuration

### Change Backend Port
If port 5000 is in use, edit:
- `python-backend/app.py` line 95: `app.run(port=5001)`
- `src/pages/Index.tsx` line 24: `const [apiUrl] = useState("http://localhost:5001")`

### Add More Models
Edit `python-backend/app.py` lines 16-19:
```python
MODELS = {
    "your-model-id": "./models/your-model-file.gguf",
}
```

And update `src/pages/Index.tsx` lines 14-17:
```typescript
const models = [
  { value: "your-model-id", label: "Your Model Name" },
];
```

### Customize Template
Edit the prompt template in `python-backend/app.py` lines 21-25

## 📝 How It Works

### Backend (`app.py`)
1. Imports your existing `LLMHandler` class
2. Provides REST API endpoints (`/generate`, `/health`)
3. Handles model loading (lazy loading on first use)
4. Returns responses with timing information
5. **No modifications to your core LLM logic**

### Frontend (React App)
1. Provides clean, modern UI
2. Communicates with Flask backend via HTTP
3. Displays chat history
4. Shows response times
5. Handles errors gracefully

### Communication Flow
```
User Input → React UI → HTTP POST → Flask Backend → LLMHandler
                                                         ↓
User Sees Response ← React UI ← JSON Response ← Flask ← Model Output
```

## 🐛 Troubleshooting

### "Failed to connect to backend"
- Ensure Flask server is running on port 5000
- Check console for CORS errors
- Verify `apiUrl` in `src/pages/Index.tsx`

### "Import Error: llm_handler"
- Ensure `llm_handler.py` is in `python-backend/` directory
- Check Python path/imports

### "Model not found"
- Verify model files are in `python-backend/models/`
- Check paths in `MODELS` dict in `app.py`

### Models load slowly
- This is normal for first load (lazy initialization)
- Subsequent requests will be faster (model cached in memory)

## 🎨 Features

✅ Model selection dropdown  
✅ Interactive chat interface  
✅ Response time tracking  
✅ Message history  
✅ Keyboard shortcuts (Enter to send)  
✅ Loading indicators  
✅ Error handling  
✅ Responsive design  
✅ Clean, minimal UI  

## 🔐 Security Note

This setup is designed for **local/edge device use**. For production deployment:
- Add authentication
- Implement rate limiting
- Use HTTPS
- Validate/sanitize inputs
- Add proper error handling

## 📦 Dependencies

### Python
- Flask 3.0.0
- flask-cors 4.0.0
- (Your LLM dependencies from llm_handler.py)

### JavaScript
- React 18.3.1
- TypeScript
- Tailwind CSS
- Shadcn UI components

## 🎯 Next Steps

Once running, you can:
- Customize the UI design
- Add conversation history persistence
- Implement model comparison features
- Add system message customization
- Export/import conversations
