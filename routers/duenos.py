from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models, schemas, database

router = APIRouter(prefix="/duenos", tags=["Dueños"])

@router.post("/", response_model=schemas.Dueno)
def crear_dueno(dueno: schemas.DuenoCreate, db: Session = Depends(database.get_db)):
    nuevo = models.DuenoDB(**dueno.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo