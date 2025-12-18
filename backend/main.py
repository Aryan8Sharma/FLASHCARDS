from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Canvas AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Canvas AI Backend is running"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}

from fastapi import UploadFile, File, HTTPException
from services.ingestion import IngestionService
from services.rag import RAGService
from services.analytics import AnalyticsService

ingestion_service = IngestionService()
rag_service = RAGService()
analytics_service = AnalyticsService()

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        file_path = await ingestion_service.save_file(file, file.filename)
        result = ingestion_service.process_document(file_path)
        

        rag_service.add_documents(result["chunks"], [{"source": file.filename}] * len(result["chunks"]))
        

        analytics_service.track_upload(file.filename)
        
        return {"message": "File processed and indexed successfully", "data": result}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

from services.summarization import SummarizationService
from pydantic import BaseModel

summarization_service = SummarizationService()

class SummarizeRequest(BaseModel):
    text: str

@app.post("/summarize")
async def summarize_text(request: SummarizeRequest):
    try:
        summary = summarization_service.summarize(request.text)
        

        analytics_service.track_summary()
        
        return {"summary": summary}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

from services.flashcards import FlashcardService

flashcard_service = FlashcardService()

class FlashcardRequest(BaseModel):
    text: str
    count: int = 5

@app.post("/flashcards")
async def generate_flashcards(request: FlashcardRequest):
    try:
        flashcards = flashcard_service.generate_flashcards(request.text, request.count)
        

        analytics_service.track_flashcards(len(flashcards))
        
        return {"flashcards": flashcards}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        answer = rag_service.answer_question(request.question)
        
        # Track analytics
        analytics_service.track_question(request.question)
        
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics")
async def get_analytics():
    try:
        analytics = analytics_service.get_analytics()
        return analytics
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
