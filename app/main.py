from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import video
import uvicorn

app = FastAPI(
    title="YouTube AI Platform",
    description="Download, process, and analyze YouTube content using yt-dlp",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(video.router)

@app.get("/")
def root():
    return {
        "message": "YouTube AI Platform is running 🚀",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.on_event("startup")
def startup_event():
    print("🚀 Application started")


@app.on_event("shutdown")
def shutdown_event():
    print("🛑 Application stopped")

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)