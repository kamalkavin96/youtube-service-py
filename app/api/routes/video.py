from fastapi import APIRouter, HTTPException, Query
from models.video import VideoInfoResponse, FormatResponse
from services.video_service import VideoService

router = APIRouter(prefix="/video", tags=["Video"])

video_service = VideoService()


@router.get("/info", response_model=VideoInfoResponse)
def get_video_info(urlId: str = Query(..., description="YouTube video URL")):
    """
    Get all available video/audio formats + metadata
    """
    try:
        info = video_service.extract_info("https://www.youtube.com/watch?v="+urlId)
        return info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/download")
def download_video(
    urlId: str,
    format_id: str,
    filename: str = None
):
    """
    Download video using selected format_id
    """
    try:
        path = video_service.download_video("https://www.youtube.com/watch?v="+urlId, format_id, filename)
        return {
            "status": "success",
            "file_path": path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
