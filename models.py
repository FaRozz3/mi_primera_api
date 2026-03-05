from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class DuenoDB(Base):
    __tablename__ = "duenos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    telefono = Column(String)
    
    # Relación: "Un dueño tiene muchas mascotas"
    mascotas = relationship("PacienteDB", back_populates="dueno")

class PacienteDB(Base):
    __tablename__ = "pacientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    especie = Column(String)
    edad = Column(Integer)
    
    # Conexión con el dueño
    dueno_id = Column(Integer, ForeignKey("duenos.id"))
    dueno = relationship("DuenoDB", back_populates="mascotas")

from sqlalchemy import Column, Integer, String
# ... (tus otros modelos) ...

class UsuarioDB(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_encriptada = Column(String)    