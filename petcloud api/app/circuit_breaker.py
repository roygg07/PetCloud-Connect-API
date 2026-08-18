from fastapi import HTTPException, status

# Simulación de estado de la Base de Datos Central
CENTRAL_DB_ONLINE = True

def check_database_status():
    if not CENTRAL_DB_ONLINE:
        # Si cae la BD, activa el Circuit Breaker y deriva a Estado Seguro Local
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Circuit Breaker Activo: Operando en Estado Seguro Local (Respuesta de caché/cola)"
        )