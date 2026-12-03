from datetime import datetime, date
from sqlalchemy import String, Integer, Boolean, Text, DateTime, Date, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    full_name : Mapped[str] = mapped_column(String(100), nullable=False)

    email : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    phone : Mapped[str] = mapped_column(String(15), nullable=False)

    password : Mapped[str] = mapped_column(String(255), nullable=False)

    gender : Mapped[str|None] = mapped_column(String(100), nullable=False)

    date_of_birth : Mapped[date|None] = mapped_column(Date)

    address : Mapped[str | None] = mapped_column(Text)

    city : Mapped[str | None] = mapped_column(String(100), nullable=False)

    state : Mapped[str | None] = mapped_column(String(100), nullable=False)

    designation : Mapped[str | None] = mapped_column(String(100), nullable=False)

    department : Mapped[str | None] = mapped_column(String(100), nullable=False)

    role : Mapped[str] = mapped_column(String(50), default="user")

    is_active : Mapped[bool] = mapped_column(Boolean, default=True)

    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    updated_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())