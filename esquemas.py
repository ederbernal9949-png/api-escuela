from pydantic import BaseModel

class AlumnoBase(BaseModel):
    nombre: str

class AlumnoCreate(AlumnoBase):
    pass

class MateriaBase(BaseModel):
    nombre: str

class MateriaCreate(MateriaBase):
    pass

class CalificacionBase(BaseModel):
    alumno_id: int
    materia_id: int
    calificacion: float

class CalificacionCreate(CalificacionBase):
    pass