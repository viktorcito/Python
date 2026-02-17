from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Incidencia
from schemas import IncidenciaCreate, IncidenciaResponse, LoginRequest, Token
from auth import create_access_token, get_current_user, USUARIO_FIJO

app = FastAPI(
    title="API de Incidencias",
    description="API REST para gestionar incidencias de soporte técnico",
    version="1.0.0"
)


# --- Endpoints públicos ---

@app.get("/incidencias", response_model=List[IncidenciaResponse])
def obtener_incidencias(db: Session = Depends(get_db)):
    incidencias = db.query(Incidencia).all()
    return incidencias


@app.post("/login", response_model=Token)
def login(datos: LoginRequest):
    if datos.username != USUARIO_FIJO["username"] or datos.password != USUARIO_FIJO["password"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )
    access_token = create_access_token(data={"sub": datos.username})
    return Token(access_token=access_token)


# --- Endpoints protegidos ---

@app.get("/usuarios/me")
def obtener_usuario(usuario: str = Depends(get_current_user)):
    return {"username": usuario, "mensaje": "Acceso autorizado"}


@app.post("/incidencias", response_model=IncidenciaResponse, status_code=status.HTTP_201_CREATED)
def crear_incidencia(
    incidencia: IncidenciaCreate,
    db: Session = Depends(get_db),
    usuario: str = Depends(get_current_user)
):
    nueva_incidencia = Incidencia(
        titulo=incidencia.titulo,
        descripcion=incidencia.descripcion,
        prioridad=incidencia.prioridad,
        estado=incidencia.estado
    )
    db.add(nueva_incidencia)
    db.commit()
    db.refresh(nueva_incidencia)
    return nueva_incidencia
