from pydantic import BaseModel
from typing import List, Optional


class FormatResponse(BaseModel):
    format_id: str
    ext: Optional[str]
    resolution: Optional[str]
    filesize: Optional[int]
    fps: Optional[float]
    vcodec: Optional[str]
    acodec: Optional[str]
    format_note: Optional[str]


class VideoInfoResponse(BaseModel):
    video_id: str
    title: str
    duration: int
    thumbnail: Optional[str]
    formats: List[FormatResponse]