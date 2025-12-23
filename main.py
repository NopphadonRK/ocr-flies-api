from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controllers.upload_controller import router as upload_router

app = FastAPI(
    title="PaddleOCR API",
    description="OCR API for images and PDFs using PaddleOCR",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "PaddleOCR API is running"}
