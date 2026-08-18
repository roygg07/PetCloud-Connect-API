from fastapi import APIRouter, Header, HTTPException, status, Depends
from app.circuit_breaker import check_database_status

router = APIRouter()

# Simulación de versión ETag guardada en BD
STOCK_DATABASE = {"v123": {"stock": 50, "version": "etag-v1-2026"}}

@router.patch("/inventario/vacunas/{vaccine_id}", dependencies=[Depends(check_database_status)])
async def actualizar_inventario(
    vaccine_id: str,
    cantidad: int,
    if_match: str = Header(..., alias="If-Match")
):
    vacuna = STOCK_DATABASE.get(vaccine_id)
    if not vacuna:
        raise HTTPException(status_code=404, detail="Vacuna no encontrada")

    # Detección de Colisión por Concurrencia (Retroalimentación Negativa)
    if if_match != vacuna["version"]:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Conflicto de concurrencia: Reintentar con ETag actual"
        )

    # Actualizar Stock e Incrementar ETag
    vacuna["stock"] -= cantidad
    nuevo_stock = vacuna["stock"]
    vacuna["version"] = f"etag-v2-{hash(nuevo_stock)}"

    return {
        "status": "Reserva exitosa", 
        "stockRestante": vacuna["stock"], 
        "newETag": vacuna["version"]
    }