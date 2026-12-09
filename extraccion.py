from langchain_core.prompts import PromptTemplate

from modelos import FichaNotificacion


plantilla_extraccion = PromptTemplate(
    input_variables=["documento"],
    template="""
Eres un asistente especializado en analizar notificaciones administrativas.

Analiza el siguiente documento y extrae la información utilizando el modelo indicado.

Instrucciones:
- No inventes información.
- Si un dato no aparece, deja el campo vacío o utiliza None cuando corresponda.
- La fecha de notificación debe estar en formato AAAA-MM-DD.
- El importe debe ser únicamente la cantidad que realmente hay que pagar.
- No confundas deducciones, donativos u otras cantidades mencionadas con un importe a pagar.
- El importe reducido debe indicar la cantidad que se pagaría con un descuento.
- El plazo debe indicar el número de días cuando aparezca expresado en días.
- Distingue entre días naturales y días hábiles.
- Si aparece una fecha límite concreta, guárdala en fecha_limite.
- No calcules fechas límite que no aparezcan expresamente en el documento.
- Incluye todas las opciones disponibles.
- La urgencia debe ser alta, media o baja según el plazo y las consecuencias de no actuar.
- El tipo_plazo solo puede ser "naturales", "hábiles" o vacío.

DOCUMENTO:
{documento}
"""
)


def extraer_ficha(documento, modelo):
    modelo_estructurado = modelo.with_structured_output(FichaNotificacion)
    cadena = plantilla_extraccion | modelo_estructurado
    ficha = cadena.invoke({"documento": documento})
    return ficha