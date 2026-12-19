from decimal import Decimal
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True)
    seat_id: Mapped[int] = mapped_column(ForeignKey("seats.id"), unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    price_paid: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    booked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
