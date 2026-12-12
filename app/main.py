import os

from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# Verbindung kommt aus der Umgebung (Docker Compose / Kubernetes-Secret).
# Fallback für lokale Entwicklung: SQLite-Datei im aktuellen Ordner.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./platten.db")
engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class Platte(Base):
    __tablename__ = "platten"

    id: Mapped[int] = mapped_column(primary_key=True)
    interpret: Mapped[str] = mapped_column(String(200))
    titel: Mapped[str] = mapped_column(String(200))
    jahr: Mapped[int | None] = mapped_column(Integer, nullable=True)


# Tabelle beim Start anlegen, falls sie noch nicht existiert
Base.metadata.create_all(engine)


class PlatteIn(BaseModel):
    interpret: str
    titel: str
    jahr: int | None = None


class PlatteOut(PlatteIn):
    id: int
    model_config = {"from_attributes": True}


app = FastAPI(title="Plattensammlung")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/platten", response_model=list[PlatteOut])
def list_platten():
    with Session(engine) as session:
        return session.scalars(select(Platte).order_by(Platte.interpret)).all()


@app.post("/platten", response_model=PlatteOut, status_code=201)
def add_platte(platte_in: PlatteIn):
    with Session(engine) as session:
        platte = Platte(**platte_in.model_dump())
        session.add(platte)
        session.commit()
        session.refresh(platte)
        return platte
