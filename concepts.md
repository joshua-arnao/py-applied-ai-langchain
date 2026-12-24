# LANGCHAIN
Es un framework opensource creado en 2022. Su propósito es simplificar la construcción de aplicaciones que usan modelos de lenguaje.


## CÓMO FUNCIONA
Organiza el uso de los modelos de lenguaje en componentes reutilziables:
- Models: Como OpenAI o Anthropic.
- Prompts: Instrucciones que les das al modelo.
- Chain: Secuencias de pasos.
- Agents: Sistemas que deciden que hacer según la situación.
- Memory: Permite recordar la información en una conversación.

## QUÉ ES LCEL?
Son las siglas de LangChain Expression Languaje. Es la sintaxis de LangChain que usa e operador **pipe* "|" para encadenar componentes de forma declarativa.

## QUÉ ES RUNNABLE
Todos los compeontes de LangChain implementan la interfaz **Runnable**. Significa que tienen los métodos: `.invoke()`, `.batch()`, `.stream()`
> Esto es lo que hace posible encadenarlos con |

## QUÉ ES UV
Es un gestor de paquetes para Python escrito en Rust, creado por Astral.

### `uv.lock`
UV genera `uv.lock` automáticamentet, un archivo que congela las versiones exactas de todas las dependencias y sus dependencias transitivas

### CONCEPTOS UV IMPORTANTES

- `uv init`: Inicializa un nuevo proyecto
- `uv add`: Instala un paquete
- `uv remove`: Desisntala un paquete y lo elimina de pyproject.toml
- `uv sync`: Ejecuta este comando dentro del entorno virtual sin necesidad de activarlo
- `pyproject.toml`: Archivo standar moderno de Python

