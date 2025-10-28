from sqlalchemy import Column, Integer, String, ForeignKey
from app.external.database import Base

class Join_pe(Base):
    __tablename__ = "JOIN_PE"

    PachetID = Column(Integer, ForeignKey("PACHETE.ID"), primary_key=True)
    EvenimentID = Column(Integer, ForeignKey("EVENIMENTE.ID"), primary_key=True)
    numarLocuri = Column(Integer, nullable=False)
