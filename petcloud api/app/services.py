def procesar_telemetria_asincrona(data_dict: dict):
    """
    Simula el procesamiento en segundo plano de las constantes vitales.
    En producción, esto guardaría en DB o enviaría a Celery/RabbitMQ.
    """
    print(f"[BG-TASK] Procesando datos de telemetría en segundo plano: {data_dict}")


def obtener_clinicas_disponibles():
    """
    Simula la consulta de clínicas veterinarias en estado de emergencia.
    """
    return [
        {"id": "c1", "nombre": "Clínica Vet San Cristóbal", "direccion": "Av. 19 de Abril"},
        {"id": "c2", "nombre": "Hospital Anzoátegui", "direccion": "Barrio Obrero"},
        {"id": "c3", "nombre": "Centro Médico Mascotas", "direccion": "Pueblo Nuevo"}
    ]