from pydantic import BaseModel, Field
from datetime import datetime, timedelta, timezone
import enum


class VideoStatus(str, enum.Enum):
    NEW = "new"
    TRANSCODED = "transcoded"
    RECOGNIZED = "recognized"


class VideoBase(BaseModel):
    video_path: str = Field(..., min_length=1, description="Путь до видеофайла")
    start_time: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    duration: int = Field(
        ..., gt=0, description="Длительность видео должна быть положительной"
    )
    camera_number: int = Field(
        ..., gt=0, description="Номер камеры должен быть положительным"
    )
    location: str = Field(
        ..., min_length=1, description="Локация камеры не должна быть пустой"
    )


class VideoAdd(VideoBase):
    pass


class VideoRead(VideoBase):
    id: int
    status: VideoStatus
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        from_attributes = True


class VideoUpdateStatus(BaseModel):
    status: VideoStatus
