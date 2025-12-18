# Canvas AI

AI-Powered Academic Assistance Platform

## Features

- **Document Ingestion**: Upload PDF lecture materials
- **AI Summarization**: Generate concise summaries of lectures
- **Flashcard Generation**: Automatically create study flashcards
- **RAG Q&A System**: Ask questions about your uploaded documents

## Prerequisites

- **Backend**: Python 3.8+
- **Frontend**: Node.js 20.9.0+ (required for Next.js 16)
- **API Key**: OpenAI API key

## Setup

### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your OpenAI API key:
   ```bash
   OPENAI_API_KEY=your_api_key_here
   ```

5. Start the backend server:
   ```bash
   uvicorn main:app --reload
   ```

   The backend will run on `http://localhost:8000`

### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

   The frontend will run on `http://localhost:3000`

   **Note**: If you encounter a Node.js version error, please upgrade to Node.js 20.9.0 or higher. You can use [nvm](https://github.com/nvm-sh/nvm) to manage Node.js versions:
   ```bash
   nvm install 20
   nvm use 20
   ```

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Upload a PDF lecture document
3. Click "Summarize" to generate a summary
4. Click "Generate Flashcards" to create study flashcards
5. Use the chat interface to ask questions about your documents

## API Endpoints

- `POST /upload` - Upload and process a PDF document
- `POST /summarize` - Generate a summary from text
- `POST /flashcards` - Generate flashcards from text
- `POST /chat` - Ask questions using RAG

## Technologies

- **Backend**: FastAPI, LangChain, FAISS, OpenAI
- **Frontend**: Next.js 16, React, TailwindCSS
- **AI**: OpenAI GPT-3.5-turbo, OpenAI Embeddings
