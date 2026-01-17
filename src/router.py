from datetime import datetime
from typing import Annotated
from fastapi import APIRouter, Depends, Query

from exceptions import NotFoundError
from src.service import VideoService
from src.schemas import VideoAdd, VideoRead, VideoUpdateStatus
from src.db_manager import DBManager
from src.database import async_session_maker


async def get_db():
    async with DBManager(session_factory=async_session_maker) as db:
        yield db


DBDep = Annotated[DBManager, Depends(get_db)]

router = APIRouter(prefix="/videos", tags=["Видео"])


@router.post("/", response_model=VideoRead, summary="Добавление нового видео")
async def add_video(video_data: VideoAdd, db: DBDep):
    return await VideoService(db).add_video(video_data)


@router.get(
    "/", response_model=list[VideoRead], summary="Получение всех видео с фильтрами"
)
async def get_all_videos(
    db: DBDep,
    status: list[str] | None = Query(None),
    camera_number: list[int] | None = Query(None),
    location: list[str] | None = Query(None),
    start_time_from: datetime | None = Query(None),
    start_time_to: datetime | None = Query(None),
):
    videos = await VideoService(db).get_all_videos(
        status=status,
        camera_number=camera_number,
        location=location,
        start_time_from=start_time_from,
        start_time_to=start_time_to,
    )

    if not videos:
        raise NotFoundError("Видео не найдено")
    return videos


@router.get("/{video_id}", response_model=VideoRead, summary="Получение видео по ID")
async def get_video(video_id: int, db: DBDep):
    return await VideoService(db).get_video(video_id)


@router.patch(
    "/{video_id}/status", response_model=VideoRead, summary="Обновление статуса видео"
)
async def update_video_status(video_id: int, status_data: VideoUpdateStatus, db: DBDep):
    return await VideoService(db).update_status(video_id, status_data)
