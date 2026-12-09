# Traductor de burocracia

Aplicación hecha con Streamlit y LangChain que ayuda a entender notificaciones de la Administración.

Autores: David Pérez Núñez y Marwa El Hy Yam Aribate.

 Esta herramienta es orientativa y no sustituye el asesoramiento de un profesional.

## Qué hace

1. **Ficha:** saca los datos importantes de la notificación (organismo, importe, plazo, referencia, urgencia...) y los muestra de forma visual.
2. **Explicación:** explica el documento con palabras sencillas. Hay tres niveles: Sencillo, Normal y Detallado.
3. **Preguntas:** un chat para hacer preguntas sobre esa notificación. Recuerda la conversación.
4. **Borrador de respuesta:** crea un escrito formal (alegaciones, aplazamiento, ampliación de plazo o recurso de reposición) con las partes EXPONE y SOLICITA.

## Cómo ejecutarla

1. Instala las librerías:

pip install "langchain==0.3.*" langchain-openai langchain-google-genai streamlit

2. Guarda tu clave de API en una variable de entorno. Solo necesitas la del proveedor que vayas a usar. En PowerShell:
"$env:GOOGLE_API_KEY="Aqui pones tu clave"

3. Arranca la aplicación:
streamlit run traductor_burocracia.py

## Cómo se usa

1. Sube un archivo ".txt" o ".md", o pega el texto de la notificación.
2. Pulsa **Analizar**.
3. Usa las cuatro pestañas: Ficha, Explicación, Preguntas y Borrador de respuesta.
4. Para empezar con otra notificación, pulsa **Analizar otra notificación**.

En la barra lateral se elige el proveedor, el modelo, la temperatura y el nivel de explicación. La extracción de datos usa siempre temperatura 0.

## Proveedores y modelos

Solo tenemos a Google Gemini con el modelo gemini-3.8-flash y si falta la clave del proveedor, la app muestra un mensaje de error.

## Archivos
**traductor_burocracia.py:** Aplicación principal

**configuracion.py:** Barra lateral y creación del modelo

**modelos.py:** Modelo Pydantic

**extraccion.py:** Cadena que extrae la ficha

**ficha.py:** Pestaña Ficha

**explicacion.py:** Pestaña Explicación

**chat.py:** Pestaña Preguntas

**borrador.py:** Pestaña Borrador de respuesta

## Mejoras opcionales

- **M2:** el borrador se puede descargar como archivo `.txt`.

Además, la ficha tiene dos campos extra: `tipo_plazo` (días naturales o hábiles) y `fecha_limite` (solo si aparece en el documento).

## Respuestas a las preguntas del apartado 5.1

**1. ¿Qué es Pydantic y cómo se define una clase con BaseModel? ¿Para qué sirve Field(description=...) y por qué influye en lo que extrae el modelo?**

Pydantic es una librería de Python para definir datos con tipos y comprobar que son correctos. Se define una clase que hereda de `BaseModel` y cada campo lleva su tipo. `Field(description=...)` añade una explicación a cada campo. LangChain envía esa descripción al modelo de IA, así que le ayuda a saber qué dato debe poner en cada campo.

**2. ¿Qué devuelve `modelo.with_structured_output(MiClase)`? ¿Se puede encadenar con una plantilla mediante `|`? ¿Qué devuelve `invoke()` en ese caso?**

Devuelve un modelo que responde con un objeto de la clase indicada, en vez de texto libre. Sí se puede encadenar con una plantilla: `plantilla | modelo_estructurado`. En ese caso `invoke()` devuelve directamente un objeto de la clase (en nuestro caso, `FichaNotificacion`), no un `AIMessage`.

**3. ¿Cómo se indica que un campo es opcional? ¿Qué ocurre si el documento no contiene ese dato?**

Se usa un tipo que admite vacío, por ejemplo `float | None` con valor por defecto `None`. Si el dato no aparece en el documento, el campo queda en `None` (o vacío, en los campos de texto). Por ejemplo, en el requerimiento de Hacienda el importe queda vacío porque no hay nada que pagar.

**4. ¿Funciona igual con ChatOpenAI y con ChatGoogleGenerativeAI?**

Sí, se usa igual con los dos (`modelo.with_structured_output(MiClase)`), porque es un método de la interfaz común de LangChain.

**5. ¿Se puede hacer streaming de una salida estructurada? ¿Tiene sentido en este caso?**

En este caso no tiene sentido. Necesitamos la ficha completa antes de mostrarla, porque hay que pintar los importes, el plazo y el aviso de urgencia. Por eso usamos `invoke()` y mostramos un spinner mientras se analiza.

**6. ¿Cómo conviertes el objeto a texto (por ejemplo, JSON) para pasarlo como variable a otra plantilla?**

Con `ficha.model_dump_json()`. Ese texto se pasa como la variable `{ficha}` en las plantillas de la explicación, el chat y el borrador.