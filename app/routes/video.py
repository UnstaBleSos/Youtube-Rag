from fastapi import APIRouter
from app.models.video_model import VideoRequest
from app.utils.youtube_utils import extract_video_id

router = APIRouter()


@router.post("/process-video")
def process_video(video: VideoRequest):

    video_id = extract_video_id(video.url)

    return {
        "video_id": video_id,
        "status": "success"
    }