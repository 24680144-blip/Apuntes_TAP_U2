
### APUNTES UNIDAD 2 
### 2.1 Definición conceptual de componentes, paquetes y librerías

En esta unidad, la clave es la **reutilización de código**. En lugar de escribir mil líneas en un solo archivo, aprendimos a fragmentar la aplicación en estructuras lógicas.

### A. Componentes (Visuales y No Visuales)
Un componente es una unidad de software con una responsabilidad única. En tus proyectos, implementamos ambos tipos:

1.  **Componentes Visuales:** Aquellos que extienden la interfaz. En tus códigos `2_3.py` y `2_3Clases.py`, creaste el componente `TarjetaPerfil`. 
    * **Referencia en código:** Heredamos de `ft.Container` para crear una pieza de UI personalizada.
    ```python
    # Ejemplo de componente visual (de 2_3.py)
    class TarjetaPerfil(ft.Container):
        def __init__(self, nombre, rol, color_borde=ft.Colors.BLUE):
            super().__init__()
            self.content = ft.Column(
                controls=[
                    ft.Text(nombre, weight=ft.FontWeight.BOLD, size=20),
                    ft.Text(rol, italic=True)
                ]
            )
    ```

2.  **Componentes No Visuales:** Son estructuras que manejan datos o lógica de negocio sin "dibujar" nada por sí mismas.
    * **Referencia en código:** En `2_3Dataclass.py`, la clase `Usuario` es un componente no visual que organiza la información antes de enviarla a la tarjeta.
    ```python
    @dataclass
    class Usuario:
        nombre: str
        rol: str
        color_borde: str = ft.Colors.BLUE
    ```

### B. Paquetes (Packages)
Un paquete es una agrupación de módulos relacionados. En el **Proyecto Integrador (Punto de Venta)**, esto es vital para separar, por ejemplo, la lógica de la base de datos de la lógica de la interfaz. 
* Para Python, cualquier carpeta que contenga tus módulos `.py` (como donde guardas `Grafica.py` o `g.py`) forma parte de tu estructura de paquetes local.

### C. Librerías (Libraries)
Son conjuntos de paquetes distribuidos para resolver problemas específicos. En esta unidad explotamos tres niveles de librerías:

| Librería | Tipo | Uso en tus códigos |
| :--- | :--- | :--- |
| **Flet (0.82.0)** | UI Framework | Motor principal de todas las interfaces. |
| **Matplotlib** | Científica/Gráfica | Generación de figuras matemáticas en `g.py`. |
| **flet_charts** | Integración | El "puente" para renderizar gráficas dentro de Flet. |

---

### ¿Por qué esta estructura es superior? (Análisis Técnico)
Al usar esta metodología (especialmente en el **Proyecto Integrador**), logramos:
1.  **Encapsulamiento:** El componente `TarjetaPerfil` sabe cómo dibujarse a sí mismo; el `main` solo tiene que llamarlo.
2.  **Mantenibilidad:** Si queremos cambiar el radio del borde de todas las tarjetas de la app, solo editamos la clase en un lugar, no en cada instancia de la interfaz.
3.  **Abstracción:** En tu código `Grafica.py`, la función `generar_figura` abstrae toda la complejidad de Matplotlib, entregando un objeto listo para usar.


---

## 2.2 Uso de librerías proporcionadas por el lenguaje y externas

En esta etapa de la Unidad 2, el proyecto evoluciona al integrar capacidades de graficación científica y estructuras de datos avanzadas. El enfoque principal es la interoperabilidad entre **Flet 0.82.0** y el ecosistema de análisis de datos de Python.

### A. Visualización de Datos (Matplotlib + Flet_charts)
Para los módulos de analítica en el repositorio, como los archivos `g.py` y `Grafica.py`, se implementó una arquitectura donde una librería externa procesa la información y Flet actúa como el contenedor visual.

**Implementación de Dashboards Dinámicos:**
En el archivo `Grafica.py`, utilizamos `matplotlib.pyplot` para definir la lógica de las gráficas (barras, dispersión, líneas) y `flet_charts` para inyectarlas directamente en la interfaz.

```python
# Referencia: Grafica.py
import matplotlib.pyplot as plt
import flet_charts as fch 

def generar_figura(titulo, color_hex, tipo="bar"):
    fig, ax = plt.subplots(figsize=(4, 3))
    # ... lógica de creación de la gráfica ...
    return fig

# Integración en el Dashboard
contenedor = ft.Container(
    content=fch.MatplotlibChart(figure=fig, expand=True), 
    bgcolor=ft.Colors.WHITE_10,
    # ...
)
```

### B. Generación de Datos y Simulación (Módulo `random`)
Para probar la reactividad de los componentes sin depender de hardware externo o bases de datos estáticas, inyectamos lógica de simulación en el archivo `g.py`. Esto permite que el Dashboard se actualice con valores aleatorios simulando la lectura de sensores o ventas en tiempo real.

```python
# Referencia: g.py
import random 

def generar_grafica_dispersion():
    # Simulando 20 lecturas de un sensor
    x = [i for i in range(20)]
    y = [random.randint(10, 50) for _ in range(20)] # Datos dinámicos
    
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.scatter(x, y, color="purple", alpha=0.6)
    return fig
```

### C. Estructuras de Datos Eficientes (`dataclasses`)
En el archivo `2_3Dataclass.py`, dejamos de utilizar tipos de datos primitivos para adoptar componentes no visuales de la librería estándar de Python. Esto garantiza que la información que fluye hacia los componentes visuales sea íntegra y fácil de depurar.

```python
# Referencia: 2_3Dataclass.py
from dataclasses import dataclass

@dataclass
class Usuario:
    nombre: str
    rol: str
    color_borde: str = ft.Colors.BLUE
```

---



## 2.2 Uso de librerías proporcionadas por el lenguaje y externas


### 1. El Puente de Datos: Matplotlib + Flet_charts
La integración en `Grafica.py` y `g.py` es el ejemplo más avanzado de este punto. Matplotlib genera un objeto `Figure` (un lienzo matemático) que Flet no puede leer directamente. Aquí es donde `flet_charts` actúa como un traductor.

* **Matplotlib (Lógica de Datos):** Define el backend. Configura colores, etiquetas y escalas.
* **Flet_charts (Visualización):** Toma la figura de Matplotlib y la convierte en un control de Flet compatible con el sistema de ventanas de Windows 10.

```python
# Referencia: g.py (Lógica de la librería externa)
def generar_grafica_lineas():
    meses = ["Ene", "Feb", "Mar", "Abr", "May"]
    rendimiento = [10, 25, 18, 40, 35]
    
    # Creamos la figura con Matplotlib
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.plot(meses, rendimiento, color="orange", marker='o') 
    plt.tight_layout() # Ajuste automático de márgenes de la librería
    return fig

# Referencia: Grafica.py (Inyección en la UI)
# El componente MatplotlibChart es el que permite esta unión
contenedor = ft.Container(
    content=fch.MatplotlibChart(figure=fig, expand=True)
)
```



### 2. Simulación de Hardware y Eventos (`random`)
En el archivo `g.py`, se utiliza la librería `random` no solo para "rellenar" la pantalla, sino para simular la **Unidad 4.3 (Manipulación de datos)** de forma anticipada. Esto permite probar el comportamiento de los gráficos de dispersión (`scatter`) antes de tener datos reales de una base de datos o sensores.

```python
# Referencia: g.py
import random

# Simulación de 20 lecturas dinámicas
y = [random.randint(10, 50) for _ in range(20)] 
```
Este uso de librerías estándar es vital para el **Punto de Venta (Proyecto Integrador)**, donde se pueden simular folios de tickets o ID de transacciones únicos.

### 3. Optimización de Memoria (`plt.close`)
Un detalle técnico crítico que implementamos en `g.py` y `Grafica.py` es el uso de `plt.close()`. Al trabajar con librerías externas de graficación en una app de escritorio, cada vez que refrescamos la pantalla se crea una nueva figura en la memoria RAM. 

* **Solución en código:** Usamos `plt.close(fig)` después de pasar la imagen a Flet para liberar recursos del sistema en Windows 10, evitando que la aplicación se vuelva lenta tras varios clics en el botón de "Actualizar".

```python
# Referencia: Grafica.py
def cargar_tablero():
    for titulo, color, tipo in config_graficos:
        fig = generar_figura(titulo, color, tipo)
        # ... se añade al tablero ...
        plt.close(fig) # Gestión de memoria de la librería externa
```

### 4. Resumen de Flujo de Trabajo en el Repositorio
Para este punto 2.2, el flujo de trabajo documentado en los archivos es:
1.  **Importación:** `import matplotlib.pyplot as plt`.
2.  **Instanciación:** Crear el objeto de la librería (`fig, ax`).
3.  **Encapsulamiento:** Envolver el objeto en un control de Flet (`MatplotlibChart`).
4.  **Limpieza:** Liberar la memoria del lenguaje (`plt.close`).

---
## 2.3 Creación de componentes (visuales y no visuales) definidos por el usuario

En esta sección, se demuestra cómo encapsular la interfaz y la lógica en clases reutilizables. Esto evita la duplicación de código y permite que cada elemento de la UI gestione su propio estado.

### A. Componentes Visuales con Herencia Directa (`2_3.py` y `2_3Clases.py`)
En lugar de construir filas y columnas dentro del `main`, creamos una clase que **es** un contenedor. Esto permite instanciar múltiples "Tarjetas" con una sola línea de código.

* **Encapsulamiento:** La lógica de diseño (bordes, radio, colores) vive dentro de la clase.
* **Interactividad:** El componente maneja sus propios eventos, como se ve en el método `saludar`.

```python
# Referencia: 2_3.py
class TarjetaPerfil(ft.Container):
    def __init__(self, nombre, rol, color_borde=ft.Colors.BLUE):
        super().__init__()
        # Definimos el contenido visual del componente
        self.content = ft.Column(
            controls=[
                ft.Text(nombre, weight=ft.FontWeight.BOLD, size=20),
                ft.Text(rol, italic=True),
                ft.ElevatedButton("Ver Perfil", on_click=self.saludar)
            ]
        )
        self.border = ft.border.all(2, color_borde)
        self.padding = 10
```



### B. Separación de Lógica y Vista (`2_3Dataclass.py`)
Para aplicaciones más robustas (como el **Proyecto Integrador**), implementamos **Componentes No Visuales** utilizando `dataclasses`. Aquí, el componente visual ya no recibe strings sueltos, sino un objeto de datos completo.

1.  **Componente No Visual (Data):** Estructura pura que representa la información.
2.  **Componente Visual (UI):** Toma la `dataclass` y la transforma en una interfaz.

```python
# Referencia: 2_3Dataclass.py
@dataclass
class Usuario:
    nombre: str
    rol: str
    color_borde: str = ft.Colors.BLUE

class TarjetaPerfil(ft.Container):
    def __init__(self, data: Usuario): # Recibe un componente no visual
        super().__init__()
        self.data = data
        self.content = ft.Column(
            controls=[
                ft.Text(self.data.nombre, weight="bold"),
                ft.Text(self.data.rol)
            ]
        )
```

### C. Implementación en el Punto de Venta (Proyecto Integrador)
En el Proyecto Integrador, aplicamos estos conceptos para crear componentes complejos como:
* **ItemCarrito:** Un componente visual que gestiona la cantidad y precio de un producto específico.
* **SelectorCategoria:** Botones personalizados que filtran productos, manteniendo su propio estado de "seleccionado".

---

### Comparativa de Implementación en el Repositorio

| Nivel | Archivo | Técnica Principal | Ventaja Técnica |
| :--- | :--- | :--- | :--- |
| **Básico** | `2_3.py` | Herencia de `ft.Container` | Creación rápida de elementos repetitivos. |
| **Avanzado** | `2_3Clases.py` | POO con `lambda` events | Control total sobre el contexto de ejecución. |
| **Profesional** | `2_3Dataclass.py` | Inyección de `dataclasses` | Desacoplamiento total entre datos e interfaz. |

---


## 2.3 Creación de componentes (visuales y no visuales) definidos por el usuario


### A. La Evolución del Componente Visual (`2_3.py` vs `2_3Clases.py`)
En los archivos del repositorio, implementamos la técnica de **Herencia de Clase**. Al hacer que `TarjetaPerfil` herede de `ft.Container`, el componente adquiere todas las propiedades de un contenedor (bordes, color, padding) pero con una lógica interna personalizada.

* **Identidad propia:** Cada tarjeta sabe qué nombre y rol mostrar sin necesidad de variables globales.
* **Manejo de Eventos interno:** En `2_3.py`, el método `saludar` está encapsulado dentro de la clase, lo que permite que el componente responda a la interacción del usuario de forma autónoma.

```python
# Referencia: 2_3.py
class TarjetaPerfil(ft.Container):
    def __init__(self, nombre, rol, color_borde=ft.Colors.BLUE):
        super().__init__()
        # Definición de la estructura interna (Componente Visual)
        self.content = ft.Column(
            controls=[
                ft.Text(nombre, weight=ft.FontWeight.BOLD, size=20),
                ft.Text(rol, italic=True),
                ft.ElevatedButton("Ver Perfil", on_click=self.saludar)
            ]
        )
        self.border = ft.border.all(2, color_borde) # Estilo encapsulado
```

### B. Componentes No Visuales: Data Classes (`2_3Dataclass.py`)

Utilizamos el decorador `@dataclass` para crear "moldes" de datos puros. Esto es vital para el **Proyecto Integrador (Punto de Venta)**, ya que permite separar la información del producto de su representación visual en el carrito.

```python
# Referencia: 2_3Dataclass.py
@dataclass
class Usuario:
    nombre: str
    rol: str
    color_borde: str = ft.Colors.BLUE

# El componente visual ahora solo se preocupa por mostrar la 'data'
class TarjetaPerfil(ft.Container):
    def __init__(self, data: Usuario): 
        super().__init__()
        self.data = data # Inyección de componente no visual
        self.content = ft.Column(
            controls=[
                ft.Text(self.data.nombre, weight=ft.FontWeight.BOLD),
                ft.Text(self.data.rol)
            ]
        )
```



### C. Implementación en el Proyecto Integrador
Esta metodología de "Componente Visual + Componente de Datos" se aplicó en el Punto de Venta para:
1.  **Módulos de Inventario:** Donde cada producto es una `dataclass` y su tarjeta en la interfaz es un `ft.UserControl` personalizado.
2.  **Gestión de Totales:** Componentes no visuales que calculan impuestos y descuentos de forma independiente a la vista.

---

### Análisis de la Serie 2.3 en el Repositorio

* **`2_3.py`**: Enfoque inicial en la reutilización de código mediante clases.
* **`2_3Clases.py`**: Refinamiento estética y manejo de alineaciones mediante `ft.CrossAxisAlignment`.
* **`2_3Dataclass.py`**: Implementación profesional mediante la separación de capas (Datos vs. Interfaz).

---


## 2.4 Creación y uso de paquetes/librerías definidas por el usuario

Este nivel de organización es lo que permite que el **Proyecto Integrador (Punto de Venta)** no sea un solo archivo de 2,000 líneas, sino un ecosistema de módulos interconectados.

### A. Anatomía de un Paquete en el Repositorio
Un paquete es simplemente una carpeta que agrupa módulos `.py` con un propósito común. Para que Python 3.14.2 trate estas carpetas como bibliotecas locales, seguimos una estructura jerárquica:

* **Modularización:** Separamos la lógica de las gráficas (`Grafica.py`), los modelos de datos (`2_3Dataclass.py`) y la interfaz principal.
* **Reutilización:** Al definir componentes como `TarjetaPerfil` en archivos separados, podemos importarlos en diferentes vistas del proyecto sin duplicar código.



### B. Importación y Ámbito (Scope)
En el desarrollo de esta unidad, aprendimos a utilizar sentencias de importación para conectar nuestras propias "librerías de usuario". Por ejemplo, si quisiéramos usar la lógica de nuestras gráficas en el Punto de Venta:

```python
# Ejemplo de uso de librería propia (Punto 2.4)
from Grafica import generar_figura
import flet as ft

def main(page: ft.Page):
    # Usamos una función definida en otro archivo del repositorio
    figura_ventas = generar_figura("Ventas del Día", "#00FF00", tipo="bar")
    # ... lógica para mostrar en la UI ...
```

### C. Aplicación en el Proyecto Integrador
El **Punto de Venta** es la culminación de este punto del temario. Su arquitectura se divide en:

1.  **Capa de Datos:** Librerías de usuario para manejar el inventario (basadas en `2_3Dataclass.py`).
2.  **Capa de Componentes:** Módulos que contienen la definición de botones, tarjetas de productos y diálogos de confirmación.
3.  **Capa de Aplicación:** El archivo principal que orquesta la importación de todas las piezas anteriores para formar la app completa en **Windows 10**.

---

### Resumen de la Estructura del Repositorio (Unidad 2)

```bash
# Visualización de la jerarquía de archivos y paquetes
.
├── 2_3.py                # Componentes básicos
├── 2_3Clases.py          # Componentes con POO
├── 2_3Dataclass.py       # Librería de modelos de datos
├── Grafica.py            # Librería de visualización externa
├── g.py                  # Módulo de simulación de datos
└── Proyecto_Integrador/  # Paquete principal de la unidad
```

Referencias Bibliográficas (Formato APA)


* **Flet Team.** (2023). *Flet: Build real-time web, desktop and mobile apps in Python* (Version 0.82.0) [Software]. Google Cloud. [https://flet.dev/docs/](https://flet.dev/docs/)
* **Hunter, J. D.** (2007). *Matplotlib: A 2D graphics environment*. Computing in Science & Engineering, 9(3), 90-95. [https://doi.org/10.1109/MCSE.2007.55](https://doi.org/10.1109/MCSE.2007.55)
* **Python Software Foundation.** (2026). *The Python Standard Library: Data Classes & Random module* (Version 3.14.2) [Documentación oficial]. [https://docs.python.org/3/library/](https://docs.python.org/3/library/)
* **Van Rossum, G., & Drake, F. L.** (2023). *Python 3 Reference Manual*. CreateSpace.
* **Wickham, H.** (2014). *Tidy Data*. Journal of Statistical Software, 59(10), 1-23. (Referencia para la estructura de datos en `2_3Dataclass.py`).

---


1.  **Demostramos** que la interfaz de usuario (UI) debe ser modular para ser mantenible (`2_3Clases.py`).
2.  **Validamos** que la lógica de datos debe estar separada de la vista (`2_3Dataclass.py`).
3.  **Integramos** herramientas de terceros para resolver problemas complejos de visualización (`Grafica.py`).



