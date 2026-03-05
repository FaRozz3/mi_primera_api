import models
from database import SessionLocal, engine
from auth import encriptar_password

# Sincronizamos las tablas
models.Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    try:
        # 1. Crear Usuario Admin
        admin_existe = db.query(models.UsuarioDB).filter(models.UsuarioDB.username == "admin").first()
        if not admin_existe:
            admin = models.UsuarioDB(
                username="admin",
                password_encriptada=encriptar_password("admin123")
            )
            db.add(admin)
            print("✅ Usuario admin creado (admin / admin123)")

        # 2. Crear un Dueño de prueba
        dueno = models.DuenoDB(nombre="Juan Pérez", telefono="555-0199")
        db.add(dueno)
        db.flush() # flush() nos da el ID sin cerrar la transacción

        # 3. Crear Mascotas de prueba
        mascota1 = models.PacienteDB(nombre="Rex", especie="Perro", edad=5, dueno_id=dueno.id)
        mascota2 = models.PacienteDB(nombre="Michi", especie="Gato", edad=2, dueno_id=dueno.id)
        
        db.add_all([mascota1, mascota2])
        db.commit()
        print("✅ Datos de prueba insertados con éxito")
        
    except Exception as e:
        print(f"❌ Error al sembrar datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()