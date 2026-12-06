from pydantic import BaseModel, Field
from typing import Literal


class FichaNotificacion(BaseModel):
    organismo: str = Field(default="", description="Organismo que envía la notificación")
    tipo_tramite: str = Field(default="", description="Tipo de trámite administrativo")
    resumen: str = Field(default="", description="Resumen de la notificación")
    referencia: str = Field(default="", description="Referencia del expediente")
    fecha_notificacion: str = Field(default="", description="Fecha de notificación en formato AAAA-MM-DD")
    importe: float | None = Field(default=None, description="Importe que debe pagarse")
    importe_reducido: float | None = Field(default=None, description="Importe con reducción por pronto pago")
    plazo_dias: int | None = Field(default=None, description="Número de días del plazo")
    tipo_plazo: str = Field(default="", description="Tipo de días del plazo: naturales o hábiles. Dejar vacío si no aparece.")
    fecha_limite: str = Field(default="", description="Fecha límite en formato AAAA-MM-DD si aparece expresamente")
    accion_requerida: str = Field(default="", description="Acción que debe realizar el destinatario")
    consecuencias: str = Field(default="", description="Consecuencias de no actuar")
    opciones: list[str] = Field(default_factory=list, description="Opciones disponibles para el destinatario")
    urgencia: Literal["alta", "media", "baja"] = Field(description="Urgencia de la notificación")