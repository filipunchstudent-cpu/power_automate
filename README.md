# Framework de funciones RPA para Power Automate Desktop

Plantilla Python con dos modos de ejecución que comparten las mismas funciones de negocio: PAD puede orquestar y llamar acciones puntuales, o Python puede ejecutar un workflow completo sin depender de PAD.

## Estructura

```text
src/pad_rpa/
  functions/       Funciones de negocio puras
  errors.py        Errores esperados con códigos estables
  registry.py      Lista explícita de acciones que PAD puede invocar
  entrypoint.py    Contrato JSON y adaptadores de archivo
  cli.py           Entrada estándar para ejecución local
  workflows/       Workflows Python que componen funciones
  workflow_registry.py  Lista explícita de workflows ejecutables
  workflow_cli.py  Entrada estándar para correr un workflow completo
examples/
  pad_request.json Ejemplo del mensaje que PAD entrega a Python
  pad_script.py    Código para la acción Run Python script
  standalone_request.json  Ejemplo del mensaje para el runner Python
```

Las reglas comunes viven en funciones reutilizables. Los workflows de Python pueden coordinar esas funciones y conectores de aplicaciones; PAD puede invocar las mismas reglas como acciones puntuales.

## Requisitos

- CPython 3.10 o posterior.
- PAD con soporte para intérprete CPython personalizado. Microsoft documenta esta opción desde la versión 2607, para instalaciones CPython 3.7 o posteriores. Las opciones IronPython 2.7 y 3.4 no sirven para esta plantilla, que requiere Python 3.10+.
- No hay dependencias externas de ejecución.

## Integración recomendada con PAD

El adaptador usa un archivo JSON UTF-8 para que los datos variables no se interpolen dentro del código Python. Así se evitan errores de comillas, barras y saltos de línea.

1. En PAD, construye un objeto con `action` y `payload`, conviértelo a JSON y guárdalo como UTF-8 en un archivo de solicitud, por ejemplo `C:\RPA\intercambio\request.json`.
2. En la acción **Run Python script**, selecciona el intérprete CPython 3.10+.
3. En **Module folder paths**, añade la carpeta `src` de esta plantilla. Si instalaste el paquete en el intérprete seleccionado, ese paso no es necesario.
4. Usa el contenido de `examples/pad_script.py` en la acción. Cambia `request_path` por la ruta del archivo creado por PAD.
5. Lee `PythonScriptOutput` y conviértelo de JSON a un objeto de PAD. Si `ok` es `true`, usa `result`; si es `false`, consulta `error.code` y `error.message`.

Ejemplo de solicitud:

```json
{
  "action": "normalize_text",
  "payload": {"text": "  Pedido    listo  "}
}
```

Respuesta:

```json
{"ok":true,"result":"Pedido listo"}
```

Cuando uses el mismo flujo en ejecuciones concurrentes, asigna un archivo de solicitud distinto a cada ejecución.

## Ejecución completa desde Python

Define el proceso en `src/pad_rpa/workflows/`, y ejecútalo con el runner sin iniciar PAD. El ejemplo encadena normalización y validación:

```powershell
'{"workflow":"prepare_text","payload":{"text":"  Pedido    listo  "}}' | .venv\Scripts\python -m pad_rpa.workflow_cli
```

La respuesta usa el mismo sobre JSON (`ok`, `result` o `error`). Para automatizar aplicaciones, agrega adaptadores específicos del sistema bajo el paquete y llámalos desde un workflow; las funciones de negocio no deben depender de esos adaptadores.

Así quedan las dos opciones:

- **PAD orquesta:** el flujo PAD maneja UI, pasos y decisiones; Python ejecuta funciones específicas.
- **Python orquesta:** el runner Python maneja la secuencia y puede llamar las mismas funciones y adaptadores sin PAD.

### Llamada directa

Para funciones con datos fijos o sencillos, también puedes importarlas directamente desde **Run Python script**:

```python
from pad_rpa.functions.text import normalize_text

print(normalize_text("  Pedido    listo  "))
```

PAD devuelve el texto escrito con `print` en `PythonScriptOutput`.

## Uso local

Desde la carpeta del proyecto, crea un entorno e instala el paquete en modo editable:

```powershell
py -3.10 -m venv .venv
.venv\Scripts\python -m pip install -e .
```

Ejecuta una solicitud desde consola:

```powershell
'{"action":"normalize_text","payload":{"text":"  Pedido    listo  "}}' | .venv\Scripts\python -m pad_rpa.cli
```

La salida estándar contiene solo el JSON de respuesta. Los errores técnicos inesperados se registran en la salida de error.

## Cómo añadir una función

1. Crea una función de negocio en `src/pad_rpa/functions/`, sin dependencias de PAD ni lectura de variables globales.
2. Valida sus entradas y lanza `ValidationError` cuando la solicitud sea incorrecta.
3. Añade un adaptador pequeño para esa función y su nombre explícito en `src/pad_rpa/registry.py`.
4. Actualiza el flujo PAD para enviar ese nombre en `action` y los datos en `payload`.

Para añadir un proceso Python completo, crea un módulo en `src/pad_rpa/workflows/` que coordine funciones y adaptadores; luego registra el workflow en `src/pad_rpa/workflow_registry.py`.

El registro limita las operaciones que se pueden llamar desde PAD; no se ejecutan nombres arbitrarios ni código recibido en el JSON.

## Contrato y pautas

- Solicitud: `{"action":"nombre","payload":{...}}`.
- Éxito: `{"ok":true,"result":...}`.
- Error: `{"ok":false,"error":{"code":"...","message":"..."}}`.
- Mantén las funciones pequeñas, con entradas y salidas explícitas, y separa reglas de negocio de los detalles de PAD.
- Evita guardar credenciales en código, archivos de solicitud o registros. Usa las capacidades seguras de PAD para credenciales.
- Para operaciones con efectos externos, define claramente idempotencia, timeout y política de reintentos; reintenta solo fallos transitorios.
- No mezcles mensajes de diagnóstico con la salida JSON que PAD consume.
