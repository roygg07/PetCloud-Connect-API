from fastapi import APIRouter, Query, Depends
from app.circuit_breaker import check_database_status

router = APIRouter()

@router.get("/servicios/tarifas", dependencies=[Depends(check_database_status)])
async def calcular_tarifa_adaptativa(
    epidemiological_index: float = Query(..., alias="epidemiologicalIndex"),
    saturation_level: float = Query(..., alias="saturationLevel"),
    time_of_day: int = Query(..., alias="timeOfDay", ge=0, le=23)
):
    tarifa_base = 100.0

    # Metasistema: Cambio dinámico de reglas según variables del entorno
    multiplicador_epidemico = 1.0 + (epidemiological_index * 0.5)
    multiplicador_saturacion = 1.0 + (saturation_level * 0.8)
    multiplicador_nocturno = 1.5 if (time_of_day >= 22 or time_of_day <= 6) else 1.0

    tarifa_total = tarifa_base * multiplicador_epidemico * multiplicador_saturacion * multiplicador_nocturno

    return {
        "tarifaBase": tarifa_base,
        "tarifaAdaptativaTotal": round(tarifa_total, 2),
        "factoresAplicados": {
            "indiceEpidemico": multiplicador_epidemico,
            "nivelSaturacion": multiplicador_saturacion,
            "recargoHorario": multiplicador_nocturno
        }
    }