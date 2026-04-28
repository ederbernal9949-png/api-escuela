from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, esquemas
from database import SessionLocal, engine, Base
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Gestión Escolar")

# Dependencia DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- ALUMNOS ----------------
@app.post("/alumnos")
def crear_alumno(alumno: esquemas.AlumnoCreate, db: Session = Depends(get_db)):
    nuevo = models.Alumno(nombre=alumno.nombre)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@app.get("/alumnos")
def listar_alumnos(db: Session = Depends(get_db)):
    return db.query(models.Alumno).all()

# ---------------- MATERIAS ----------------
@app.post("/materias")
def crear_materia(materia: esquemas.MateriaCreate, db: Session = Depends(get_db)):
    nueva = models.Materia(nombre=materia.nombre)
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@app.get("/materias")
def listar_materias(db: Session = Depends(get_db)):
    return db.query(models.Materia).all()

# ---------------- CALIFICACIONES ----------------
@app.post("/calificaciones")
def agregar_calificacion(cal: esquemas.CalificacionCreate, db: Session = Depends(get_db)):
    nueva = models.Calificacion(**cal.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@app.get("/calificaciones")
def listar_calificaciones(db: Session = Depends(get_db)):
    return db.query(models.Calificacion).all()

# ---------------- PROMEDIO ----------------
@app.get("/promedio/{alumno_id}")
def promedio(alumno_id: int, db: Session = Depends(get_db)):
    califs = db.query(models.Calificacion).filter(
        models.Calificacion.alumno_id == alumno_id
    ).all()

    if not califs:
        return {"mensaje": "No hay calificaciones"}

    promedio = sum(c.calificacion for c in califs) / len(califs)
    return {"alumno_id": alumno_id, "promedio": promedio}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)