# Company Policy Q&A Assistant

An AI-powered assistant that answers employee questions using company policy documents. It uses FastAPI, ChromaDB, and Google Gemini to retrieve relevant policy information and generate answers.

## Features
- Answers employee questions using company policy documents.
- Retrieves relevant policy sections using ChromaDB.
- Generates natural-language answers using Google Gemini.
- Provides source information for answers.
- Handles questions not covered by company policies.
- Validates questions between 1 and 1,000 characters.
- Provides a health-check endpoint.

## Technologies Used
- Python
- FastAPI
- ChromaDB
- Google Gemini API
- Uvicorn

## Project Setup

### 1. Create a virtual environment
```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a guide.

Add your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
```

Never upload your actual `.env` file or API key to GitHub.

## Run the Application
```bash
python -m app.main
```

The application runs at `http://127.0.0.1:8000`.

## API Endpoints

### Health Check
**GET** `/health`

Example response:
```json
{
  "status": "ok"
}
```

### Ask a Question
**POST** `/ask`

Example request:
```json
{
  "question": "How many days of annual leave do employees get?"
}
```

The response includes the employee's question, generated answer, and retrieved policy sources.

## API Documentation

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## Security
- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- `.env.example` provides placeholder configuration only.

## License

This project was developed as an educational project.