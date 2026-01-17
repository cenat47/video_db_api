from datetime import datetime
from pydantic import BaseModel
from sqlalchemy import between, insert, select
from src.models import VideoORM
from src.schemas import VideoRead


class VideoRepository:
    model = VideoORM
    schema: VideoRead

    def __init__(self, session):
        self.session = session

    async def get_all(
        self,
        status: list[str] | None = None,
        camera_number: list[int] | None = None,
        location: list[str] | None = None,
        start_time_from: datetime | None = None,
        start_time_to: datetime | None = None,
    ):
        query = select(self.model)

        if status:
            query = query.where(self.model.status.in_(status))
        if camera_number:
            query = query.where(self.model.camera_number.in_(camera_number))
        if location:
            query = query.where(self.model.location.in_(location))

        if start_time_from and start_time_to:
            query = query.where(
                between(self.model.start_time, start_time_from, start_time_to)
            )
        elif start_time_from:
            query = query.where(self.model.start_time >= start_time_from)
        elif start_time_to:
            query = query.where(self.model.start_time <= start_time_to)

        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_one_or_none(self, **filter_by):
        query = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(query)
        return result.scalars().one_or_none()

    async def add(self, data: BaseModel):
        stmt = insert(self.model).values(**data.model_dump()).returning(self.model)
        result = await self.session.execute(stmt)
        return result.scalars().one()
