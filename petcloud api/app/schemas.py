from pydantic import BaseModel, Field
from typing import List, Optional

class ClinicaCercana(BaseModel):
    id: str
    nombre: str
    direccion: str

class TelemetriaNormalResponse(BaseModel):
    status: str = "Procesando en segundo plano"

class TelemetriaAlertaResponse(BaseModel):
    status: str = "Alerta Homeostática Activada"
    clinicas_recomendadas: List[ClinicaCercana] = Field(..., alias="clinicasRecomendadas")

class TelemetriaInput(BaseModel):
    heart_rate: int = Field(..., gt=0, alias="heartRate")
    temperature: float = Field(..., gt=0)
    oxygen_saturation: float = Field(..., ge=0, le=100, alias="oxygenSaturation")