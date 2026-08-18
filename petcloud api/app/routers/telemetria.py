from typing import Union
from fastapi import APIRouter, Response, status, Depends
from app.schemas import TelemetriaInput, TelemetriaNormalResponse, TelemetriaAlertaResponse, ClinicaCercana
from app.circuit_breaker import check_database_status

router = APIRouter()

@router.post(
    "/telemetria/biometrica",
    response_model=Union[TelemetriaNormalResponse, TelemetriaAlertaResponse],
    dependencies=[Depends(check_database_status)]
)
async def procesar_telemetria(data: TelemetriaInput, response: Response):
    # Evaluación de Constantes Vitales (Homeostasis)
    es_critico = data.heart_rate > 140 or data.temperature > 39.5 or data.oxygen_saturation < 90

    if es_critico:
        # Mutación Homeostática -> Código 200 con inyección de clínicas
        response.status_code = status.HTTP_200_OK
        return TelemetriaAlertaResponse(
            clinicasRecomendadas=[
                ClinicaCercana(id="c1", nombre="Clínica Vet San Cristóbal", direccion="Av. 19 de Abril"),
                ClinicaCercana(id="c2", nombre="Hospital Anzoátegui", direccion="Barrio Obrero"),
                ClinicaCercana(id="c3", nombre="Centro Médico Mascotas", direccion="Pueblo Nuevo")
            ]
        )
    else:
        # Estado Estable -> Código 202 Accepted (Neguentropía)
        response.status_code = status.HTTP_202_ACCEPTED
        # Aquí se enviaría el trabajo a Celery de forma asíncrona
        return TelemetriaNormalResponse()