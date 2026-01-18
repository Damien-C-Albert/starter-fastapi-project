from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone

from core.database import Base


class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    # user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    # Sometime for alembic migration, ForeignKey won't work. then do it manually for foreign key
    user_id: Mapped[int] = mapped_column()

    title: Mapped[str]
    content: Mapped[str] = mapped_column(Text)

    # created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))