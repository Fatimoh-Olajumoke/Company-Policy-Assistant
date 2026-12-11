# Company Policy Q&A Assistant

An AI-powered assistant that answers employee questions using company policy documents. It uses FastAPI, ChromaDB, and Google Gemini to retrieve relevant policy information and generate natural-language answers.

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

### 1. Clone the Repository

```bash
git clone https://github.com/Fatimoh-Olajumoke/Company-Policy-Assistant.git
cd Company-Policy-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a guide.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
```

Never upload your actual `.env` file or API key to GitHub.

### 6. Build the Policy Index

Run:

```bash
python -m app.retrieval
```

This loads the company policy documents and stores searchable sections in ChromaDB.

## Run the Application

```bash
python -m app.main
```

The application runs at:

`http://127.0.0.1:8000`

The default port is 8000. You can configure a different port using the `PORT` environment variable.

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

Example response structure:

```json
{
  "question": "How many days of annual leave do employees get?",
  "answer": "Employees are entitled to annual leave according to the company policy.",
  "sources": []
}
```

The `sources` field contains retrieved policy sections used to generate the answer.

## API Documentation

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- `.env.example` provides placeholder configuration only.

## License

This project was developed as an educational project.