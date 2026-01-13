from sqlalchemy import Column, Integer, String, Enum
from auth_api.db.database import Base

class Utilizatori(Base):
    __tablename__ = 'UTILIZATORI'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    email = Column(String(50), unique=True, nullable=False)
    parola = Column(String(255), nullable=False)
    rol = Column(Enum('admin', 'event-owner', 'client', 'service', name='rol_enum'), nullable=False)

