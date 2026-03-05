from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi.security import OAuth2PasswordBearer
import auth

# Importamos los modelos, esquemas y la base de datos de los archivos vecinos
import models
import schemas
from database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") # Esto habilita el candado en Swagger

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])

# --- 1. CREAR PACIENTE ---
@router.post("/", response_model=schemas.Paciente)
def crear_paciente(paciente: schemas.PacienteCreate, db: Session = Depends(get_db)):
    # Verificamos si el dueño existe usando el ID que viene en el esquema
    dueno = db.query(models.DuenoDB).filter(models.DuenoDB.id == paciente.dueno_id).first()
    if not dueno:
        raise HTTPException(status_code=404, detail="El ID del dueño no existe")
    
    nuevo_paciente = models.PacienteDB(**paciente.model_dump())
    db.add(nuevo_paciente)
    db.commit()
    db.refresh(nuevo_paciente)
    return nuevo_paciente

# --- 2. LISTAR PACIENTES (con filtro opcional) ---
@router.get("/", response_model=List[schemas.Paciente])
def listar_pacientes(
    especie: Optional[str] = Query(None), 
    db: Session = Depends(get_db)
):
    query = db.query(models.PacienteDB)
    if especie:
        query = query.filter(models.PacienteDB.especie.ilike(f"%{especie}%"))
    return query.all()

# --- 3. OBTENER UN PACIENTE POR ID ---
@router.get("/{id}", response_model=schemas.Paciente)
def obtener_uno(id: int, db: Session = Depends(get_db)):
    paciente = db.query(models.PacienteDB).filter(models.PacienteDB.id == id).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente

# --- 4. BORRAR PACIENTE (PRIVADO) ---
@router.delete("/{id}", 
    summary="Eliminar un paciente",
    description="Borra permanentemente una mascota de la base de datos. Requiere Token JWT.",
    responses={
        401: {"description": "No estás autorizado"},
        404: {"description": "Paciente no encontrado"}
    }
)
def borrar_paciente(id: int, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    # Al poner 'token: str = Depends(oauth2_scheme)', esta ruta ahora es privada
    paciente_db = db.query(models.PacienteDB).filter(models.PacienteDB.id == id).first()
    if not paciente_db:
        raise HTTPException(status_code=404, detail="No existe")
    
    db.delete(paciente_db)
    db.commit()
    return {"mensaje": "Borrado con éxito"}