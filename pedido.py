from sqlalchemy import Integer, String, Float
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Clase base para los modelos de SQLAlchemy."""
    pass


class Pedido(Base):
    """Clase que representa un pedido en la base de datos."""
    __tablename__ = "pedidos"

    codigo: Mapped[int] = mapped_column(Integer, primary_key=True)
    cliente: Mapped[str] = mapped_column(String)
    importe: Mapped[float] = mapped_column(Float)
    estado: Mapped[int] = mapped_column(Integer)