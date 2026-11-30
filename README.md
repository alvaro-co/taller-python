# Introducción a Python — Taller práctico

> **Estás en la rama `soluciones`.** Aquí puedes consultar las soluciones
> completas, pero te recomendamos intentar primero los ejercicios. Para volver
> al taller sin spoilers, abre la
> [rama principal](https://github.com/alvaro-co/intro-python-taller/tree/main).

¡Bienvenido/a! En este taller de **30 minutos** vas a pasar de C/C++ a escribir
Python idiomático resolviendo cuatro ejercicios progresivos. No hace falta
experiencia previa con Python: empezamos por lo básico y terminamos con clases
y métodos especiales.

**Al terminar sabrás:**

- Crear y activar un entorno virtual, e instalar dependencias con `pip`.
- Usar listas, comprensiones, slicing, diccionarios y tuplas.
- Leer archivos de texto de forma segura.
- Comprobar tu código con `pytest` y ejecutar tus propios scripts.
- Entender clases, `__init__`, `__str__` y `__len__`.

> **Duración:** 30 minutos · **Nivel:** desde cero · **Requisitos:** portátil con
> Python 3.11 o superior. Git es recomendable, pero también puedes descargar el
> proyecto como ZIP.

## Contenido del repositorio

```text
intro-python-taller/
├── README.md
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── inputs/
│   ├── frases.txt       # Frases para el ejercicio de palíndromos
│   └── palabras.txt     # Palabras para el ejercicio de anagramas
├── ejercicios/          # Aquí escribirás tus soluciones
├── tests/               # Pruebas que comprueban tu código
└── soluciones/          # Soluciones completas (¡spoilers!)
```

## 1. Instala Python 3.11 o superior

Comprueba primero si ya lo tienes. Si la versión es 3.11 o mayor, puedes saltar
a la sección 2.

```bash
# macOS / Linux
python3 --version

# Windows
python --version
```

### Windows

**Opción rápida: `winget`**

```powershell
winget install -e --id Python.Python.3.12
```

Cuando termine la instalación, **cierra la terminal y abre una nueva** para que
Windows reconozca el comando `python`.

**Opción instalador oficial**

1. Entra en [python.org/downloads](https://www.python.org/downloads/).
2. Descarga el instalador de Windows (64-bit) y ejecútalo.
3. **Marca la casilla “Add python.exe to PATH”** antes de pulsar *Install Now*.
4. Al terminar, cierra y vuelve a abrir la terminal.

### macOS

Con Homebrew:

```bash
brew install python
```

Si no tienes Homebrew, descarga el instalador desde
[python.org/downloads](https://www.python.org/downloads/) y ábrelo.

### Linux

**Ubuntu / Debian**

```bash
sudo apt update && sudo apt install python3 python3-venv python3-pip
```

**Fedora**

```bash
sudo dnf install python3 python3-pip
```

**Arch Linux**

```bash
sudo pacman -S python
```

## 2. Configura el proyecto (solo una vez)

### 2.1. Clona el repositorio y entra en la carpeta

```bash
git clone https://github.com/alvaro-co/intro-python-taller.git
cd intro-python-taller
```

> **¿No tienes Git?** En GitHub pulsa el botón verde **Code → Download ZIP**,
> descomprime el archivo y abre una terminal dentro de esa carpeta. Después
> continúa en el paso 2.2.

### 2.2. Crea el entorno virtual `.venv`

| Sistema | Comando |
|---|---|
| **Windows** | `python -m venv .venv` |
| **macOS / Linux** | `python3 -m venv .venv` |

El entorno virtual es una carpeta con su propio Python y sus propios paquetes.
Así no modificas la instalación global del sistema.

### 2.3. Activa el entorno virtual

| Sistema | Comando |
|---|---|
| **macOS / Linux** | `source .venv/bin/activate` |
| **Windows (PowerShell)** | `.venv\Scripts\Activate.ps1` |
| **Windows (CMD)** | `.venv\Scripts\activate.bat` |

Sabrás que está activo porque verás `(.venv)` al principio de la línea de la
terminal. Si abres una terminal nueva más tarde, tendrás que activarlo otra vez.

### 2.4. Instala las dependencias

```bash
pip install -r requirements.txt
```

Esto instala únicamente `pytest`, así que debe tardar muy poco.

## 3. Problemas frecuentes

### PowerShell no deja activar el entorno

Si ves un error de permisos al ejecutar `.venv\Scripts\Activate.ps1`, ejecuta
esto una sola vez y vuelve a intentarlo:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

También puedes usar **CMD** en lugar de PowerShell y activar con:

```bat
.venv\Scripts\activate.bat
```

### En Windows, `python3` abre Microsoft Store

Windows no siempre tiene un comando `python3`. Usa `python` o `py`:

```powershell
python --version
py --version
```

Por ejemplo, para crear el entorno virtual:

```powershell
py -m venv .venv
```

### `python` no se reconoce como comando

Cierra y vuelve a abrir la terminal. Si sigue igual, reinstala Python marcando
**“Add python.exe to PATH”** o prueba con el lanzador `py`.

### `ModuleNotFoundError: No module named 'ejercicios'`

Ejecuta `pytest` desde la carpeta raíz del proyecto (la que contiene
`ejercicios/` y `tests/`) y comprueba que el entorno virtual está activo:

```bash
cd intro-python-taller
source .venv/bin/activate   # macOS/Linux
pytest
```

En Windows, activa con `.venv\Scripts\Activate.ps1` o `.venv\Scripts\activate.bat`.

## 4. Haz y prueba los ejercicios

Abre el proyecto en tu editor y edita los archivos de `ejercicios/`. Cada
función tiene un `raise NotImplementedError("¡Tu código va aquí!")`: sustituye
ese `raise` por tu implementación. **No necesitas modificar los tests**; puedes
leerlos para entender qué se espera.

### Ejecuta un ejercicio directamente

```bash
python ejercicios/ej0_fizzbuzz.py
python ejercicios/ej1_palindromos.py
python ejercicios/ej2_anagramas.py
python ejercicios/ej3_parking.py
```

Cada archivo tiene un bloque `if __name__ == "__main__":` preparado para mostrar
resultados por consola usando los archivos de `inputs/`.

### Comprueba un ejercicio con pytest

```bash
pytest tests/test_ej0_fizzbuzz.py
pytest tests/test_ej1_palindromos.py
pytest tests/test_ej2_anagramas.py
pytest tests/test_ej3_parking.py
```

### Comprueba todos los ejercicios a la vez

```bash
pytest
```

Al principio los tests fallarán: es lo normal, porque las funciones todavía no
están implementadas. Cuando veas todo en verde, ¡ejercicio terminado!

> Si `pytest` no se reconoce, prueba con `python -m pytest`. Asegúrate de tener
> el entorno virtual activado.

**Orden recomendado:** 0 → 1 → 2 → 3. Cada ejercicio introduce herramientas que
te servirán para el siguiente.

## 5. Resumen de los ejercicios

| Nivel | Ejercicio | Dificultad | Qué practicas |
|---|---|---|---|
| 0 | **FizzBuzz** | Calentamiento · 5 min | `range`, `%`, condicionales, listas y `str()` |
| 1 | **Palíndromos** | Fácil · 8 min | Comprensiones, slicing, `with open` y excepciones |
| 2 | **Anagramas** | Media · 8 min | Diccionarios, tuplas, `sorted()` y agrupación |
| 3 | **Parking** | Reto · 9 min | Clases, `__init__`, `__str__` y `__len__` |

- **Nivel 0 — FizzBuzz:** devuelve una lista del 1 al `n` sustituyendo los
  múltiplos de 3 por `Fizz`, los de 5 por `Buzz` y los de ambos por `FizzBuzz`.
- **Nivel 1 — Palíndromos:** detecta frases que se leen igual al revés, ignorando
  puntuación y mayúsculas, y cuenta las que aparecen en un archivo.
- **Nivel 2 — Anagramas:** agrupa palabras que comparten las mismas letras y lee
  esas palabras desde un archivo.
- **Nivel 3 — Parking:** crea una clase que gestiona plazas de tres tamaños y
  muestra su estado con `str()` y `len()`.

---

## Soluciones (¡spoilers!)

Las soluciones están en una **rama separada** para que puedas intentarlo primero.
No necesitas usar la terminal: puedes verlas directamente en GitHub. También
puedes ejecutar cada una desde la raíz del proyecto:

```bash
python soluciones/ej0_fizzbuzz.py
python soluciones/ej1_palindromos.py
python soluciones/ej2_anagramas.py
python soluciones/ej3_parking.py
```

- [Abrir la carpeta de soluciones en la rama `soluciones`](https://github.com/alvaro-co/intro-python-taller/tree/soluciones/soluciones)
- [Nivel 0 — FizzBuzz](https://github.com/alvaro-co/intro-python-taller/blob/soluciones/soluciones/ej0_fizzbuzz.py)
- [Nivel 1 — Palíndromos](https://github.com/alvaro-co/intro-python-taller/blob/soluciones/soluciones/ej1_palindromos.py)
- [Nivel 2 — Anagramas](https://github.com/alvaro-co/intro-python-taller/blob/soluciones/soluciones/ej2_anagramas.py)
- [Nivel 3 — Parking](https://github.com/alvaro-co/intro-python-taller/blob/soluciones/soluciones/ej3_parking.py)

<details>
<summary>Ver las soluciones desde la terminal (opcional)</summary>

```bash
git fetch origin soluciones
git switch soluciones
# ... revisa la carpeta soluciones/ ...
git switch main
```

</details>
