from datetime import datetime
from exceptions import NotFoundError
from schemas import VideoAdd, VideoRead, VideoUpdateStatus, VideoUpdateStatus
from src.db_manager import DBManager


class BaseService:
    db: DBManager | None

    def __init__(self, db: DBManager | None = None) -> None:
        self.db = db


class VideoService(BaseService):
    async def add_video(self, video_data: VideoAdd) -> VideoRead:
        video = await self.db.video.add(video_data)
        await self.db.commit()
        return video

    async def get_video(self, video_id: int) -> VideoRead:
        video = await self.db.video.get_one_or_none(id=video_id)
        if not video:
            raise NotFoundError(detail=f"Видео с id={video_id} не найдено")
        return video

    async def get_all_videos(
        self,
        status: list[str] | None = None,
        camera_number: list[int] | None = None,
        location: list[str] | None = None,
        start_time_from: datetime | None = None,
        start_time_to: datetime | None = None,
    ) -> list[VideoRead]:
        videos = await self.db.video.get_all(
            status=status,
            camera_number=camera_number,
            location=location,
            start_time_from=start_time_from,
            start_time_to=start_time_to,
        )
        return videos

    async def update_status(
        self, video_id: int, status_data: VideoUpdateStatus
    ) -> VideoRead:
        video = await self.db.video.get_one_or_none(id=video_id)
        if not video:
            raise NotFoundError(detail=f"Видео с id={video_id} не найдено")
        video.status = status_data.status
        await self.db.commit()
        return video
