from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import models
import auth
from database import engine, get_db
from routers import duenos, pacientes

# Creamos las tablas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="PetCare Profesional")

# "Incluimos" las rutas de los archivos externos
app.include_router(duenos.router)
app.include_router(pacientes.router)

@app.post("/login", tags=["Autenticación"])
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.UsuarioDB).filter(models.UsuarioDB.username == form_data.username).first()
    if not user or not auth.verificar_password(form_data.password, user.password_encriptada):
        raise HTTPException(status_code=400, detail="Usuario o contraseña incorrectos")
    
    token = auth.crear_token_acceso(data={"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/")
def home():
    return {"mensaje": "API Organizada y Profesional"}