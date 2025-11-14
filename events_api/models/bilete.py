from sqlalchemy import Column, Integer, String, ForeignKey
from events_api.external.database import Base

class Bilete(Base):
    __tablename__ = "BILETE"

    COD = Column(String(50), primary_key=True, index=True)
    PachetID = Column(Integer, ForeignKey("PACHETE.ID"), nullable=True)
    EvenimentID = Column(Integer, ForeignKey("EVENIMENTE.ID"), nullable=True)
