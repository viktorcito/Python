from pydantic import BaseModel


# --- Esquemas para Incidencias ---

class IncidenciaBase(BaseModel):
    titulo: str
    descripcion: str
    prioridad: str
    estado: str


class IncidenciaCreate(IncidenciaBase):
    pass


class IncidenciaResponse(IncidenciaBase):
    id: int

    class Config:
        from_attributes = True


# --- Esquemas para Autenticación ---

class LoginRequest(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
