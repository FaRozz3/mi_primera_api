from pydantic import BaseModel
from typing import List, Optional
from pydantic import BaseModel, Field

class UsuarioCreate(BaseModel):
    username: str = Field(..., example="admin_vet")
    password: str = Field(..., example="secreto123")

class Token(BaseModel):
    access_token: str
    token_type: str

# Ejemplo de documentación avanzada en Paciente
class PacienteCreate(BaseModel):
    nombre: str = Field(..., description="El nombre de la mascota", example="Rex")
    especie: str = Field(..., description="Perro, Gato, Ave, etc.", example="Perro")
    edad: int = Field(..., gt=0, description="Edad en años", example=5)
    dueno_id: int = Field(..., description="ID del dueño previamente registrado")

class DuenoBase(BaseModel):
    nombre: str
    telefono: str

class DuenoCreate(DuenoBase):
    pass

class Dueno(DuenoBase):
    id: int
    class Config:
        from_attributes = True

class PacienteBase(BaseModel):
    nombre: str
    especie: str
    edad: int

class PacienteCreate(PacienteBase):
    dueno_id: int

class Paciente(PacienteBase):
    id: int
    dueno_id: int
    class Config:
        from_attributes = True