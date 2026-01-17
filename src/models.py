from sqlalchemy import (
    String,
    Integer,
    BigInteger,
    DateTime,
    Interval,
    Index,
    Enum,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
import enum
from datetime import datetime, timedelta, timezone
import sqlalchemy as sa
from src.database import Base


class VideoStatus(str, enum.Enum):
    NEW = "new"
    TRANSCODED = "transcoded"
    RECOGNIZED = "recognized"


class VideoORM(Base):
    __tablename__ = "videos"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    video_path: Mapped[str] = mapped_column(String(255), nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    duration: Mapped[int] = mapped_column(Integer, nullable=False)
    camera_number: Mapped[int] = mapped_column(Integer, nullable=False)
    location: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[VideoStatus] = mapped_column(
        Enum(VideoStatus), default=VideoStatus.NEW, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        sa.TIMESTAMP(timezone=True), server_default=func.now()
    )

    __table_args__ = (
        Index("ix_videos_camera_number", "camera_number"),
        Index("ix_videos_status", "status"),
        Index("ix_videos_start_time", "start_time"),
        Index("ix_videos_camera_status", "camera_number", "status"),
    )
