from sqlalchemy import Column, Integer, String
from events_api.external.database import Base

class Evenimente(Base):
    __tablename__ = "EVENIMENTE"

    ID = Column(Integer, primary_key=True, index=True, autoincrement=True)
    ID_OWNER = Column(Integer, nullable=False)
    nume = Column(String(50), unique=True, nullable=False)
    locatie = Column(String(50), nullable=False)
    tip = Column(String(50), nullable=False)
    descriere = Column(String(255), nullable=True)
    numarLocuri = Column(Integer, nullable=False)
