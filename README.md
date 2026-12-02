# Proyecto Final - Automation Testing

## Autor

Cristian Luna

Curso de Automation Testing - Talento Tech

## Objetivo

Desarrollar un framework de automatización de pruebas utilizando Python,
integrando pruebas de interfaz web (UI) y pruebas de API.

El proyecto aplica el patrón Page Object Model (POM), parametrización,
manejo de datos externos, logging y generación automática de reportes
HTML con capturas de pantalla ante fallos.

## Tecnologías utilizadas

- Python 3.12.5
- Pytest
- Selenium WebDriver
- Requests
- Pytest HTML
- JSON
- Git y GitHub

## Sitios utilizados

- UI: https://www.saucedemo.com/
- API: https://jsonplaceholder.typicode.com/

## Estructura del proyecto

```text
proyecto-final-automation-testing-cristian-luna/
├── data/
│   ├── usuarios.json
│   ├── checkout.json
│   └── posts.json
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_step_one_page.py
│   ├── checkout_step_two_page.py
│   └── checkout_complete_page.py
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_cart.py
│   │   └── test_checkout.py
│   └── api/
│       └── test_posts.py
├── utils/
│   ├── data_loader.py
│   ├── metodos_http.py
│   └── logger.py
├── evidencias/
│   ├── reporte_exitoso.html
│   └── reporte_fallo_controlado.html
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

Las carpetas `logs/` y `reports/` se generan automáticamente
durante la ejecución y están excluidas del control de versiones.

## Casos de prueba

### Pruebas UI - SauceDemo

| Caso | Descripción | Tipo |
|---|---|---|
| UI-01 | Login con usuario válido | Positivo |
| UI-02 | Login con usuario bloqueado | Negativo |
| UI-03 | Validación de cantidad, nombres y precios del inventario | Positivo |
| UI-04 | Agregar un producto al carrito y validar sus datos | Positivo |
| UI-05 | Flujo completo de compra hasta su confirmación | Positivo |

### Pruebas API - JSONPlaceholder

| Caso | Método | Endpoint | Código esperado |
|---|---|---|---|
| API-01 | GET | /posts/1 | 200 |
| API-02 | POST | /posts | 201 |
| API-03 | DELETE | /posts/1 | 200 |
| API-04 | GET | /posts/99999 | 404 |

Las pruebas API validan los códigos de estado HTTP, la estructura,
los tipos de datos y el contenido de las respuestas JSON.

JSONPlaceholder simula las operaciones de creación y eliminación,
por lo que los cambios no se almacenan permanentemente en el servidor.

## Instalación

### Requisitos previos

- Python 3.12
- Git
- Google Chrome
- Conexión a Internet

### 1. Clonar el repositorio

```bash
git clone https://github.com/CristianLuna88/proyecto-final-automation-testing-cristian-luna.git
cd proyecto-final-automation-testing-cristian-luna
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows utilizando Git Bash:

```bash
source .venv/Scripts/activate
```

En Windows utilizando PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

## Ejecución de las pruebas

### Ejecutar todas las pruebas

```bash
python -m pytest
```

### Ejecutar únicamente las pruebas UI

```bash
python -m pytest -m ui
```

### Ejecutar únicamente las pruebas API

```bash
python -m pytest -m api
```

### Ejecutar una prueba específica

```bash
python -m pytest tests/ui/test_checkout.py
```

## Page Object Model

Las pruebas UI están organizadas utilizando el patrón POM.

Cada clase dentro de la carpeta `pages/` representa una página
de SauceDemo y contiene sus localizadores y métodos de interacción.

Las validaciones se encuentran en los archivos de prueba,
separadas de la lógica de interacción con el navegador.

Se utilizan esperas explícitas mediante WebDriverWait y
Expected Conditions para sincronizar las acciones de Selenium.

Cada prueba UI utiliza una instancia independiente del navegador,
administrada mediante un fixture de Pytest.

## Manejo de datos

Los datos de prueba se almacenan en archivos JSON dentro de `data/`.

El módulo `data_loader.py` permite cargar estos archivos y reutilizar
la información en las pruebas.

Se utiliza `pytest.mark.parametrize` para ejecutar los escenarios
positivo y negativo de login con diferentes conjuntos de datos.

## Logging

El módulo `utils/logger.py` centraliza los registros de las pruebas
UI y API.

Los registros se almacenan automáticamente en:

```text
logs/suite.log
```

Se registra información sobre:

- Fecha y hora.
- Inicio y finalización de las pruebas.
- Acciones realizadas.
- Datos obtenidos y enviados.
- Validaciones realizadas.
- Códigos HTTP y tiempos de respuesta.
- Errores durante la ejecución.

Los registros de diferentes ejecuciones se acumulan en el mismo archivo.

## Reportes HTML

El archivo `pytest.ini` configura la generación automática de
reportes HTML mediante pytest-html.

El reporte se genera en:

```text
reports/report.html
```

Puede abrirse con cualquier navegador web.

El reporte permite visualizar:

- Información del entorno de ejecución.
- Cantidad total de pruebas ejecutadas.
- Estado de cada prueba.
- Duración individual y total.
- Detalles de ejecución y errores.
- Capturas de pantalla de pruebas UI fallidas.

### Interpretación de los resultados

- Passed: la prueba se ejecutó correctamente y cumplió las validaciones.
- Failed: la prueba presentó un fallo durante su ejecución.
- Error: ocurrió un error, por ejemplo, durante la preparación
  o finalización de una prueba.
- Skipped: la prueba no fue ejecutada.

Un escenario negativo puede tener resultado Passed cuando
el comportamiento obtenido coincide con el esperado.

El reporte HTML se actualiza con cada ejecución.

## Capturas de pantalla

El hook `pytest_runtest_makereport`, implementado en `conftest.py`,
detecta los fallos durante la ejecución de las pruebas.

Cuando falla una prueba UI durante su ejecución, se obtiene una
captura de pantalla antes de cerrar el navegador.

Las capturas se almacenan en:

```text
reports/screenshots/
```

El nombre de cada captura contiene el nombre del test,
la fecha y la hora del fallo.

La imagen también se incorpora al reporte HTML, permitiendo
visualizarla dentro del detalle de la prueba fallida.

## Evidencias de ejecución

En la carpeta `evidencias/` se incluyen dos reportes representativos:

- [Reporte exitoso](evidencias/reporte_exitoso.html):
  ejecución completa con cinco pruebas UI y cuatro pruebas API aprobadas.

- [Reporte de fallo controlado](evidencias/reporte_fallo_controlado.html):
  evidencia del funcionamiento del mecanismo de captura automática.

Para comprobar las capturas se modificó temporalmente la cantidad
esperada de productos del inventario, de seis a siete.

Esto produjo un fallo intencional que permitió verificar el registro
del error, la generación del archivo PNG y su incorporación al HTML.

Posteriormente se restauró la validación original.

Los reportes pueden descargarse desde GitHub y abrirse en un navegador.

## Consideraciones sobre Chrome

Selenium Manager administra el controlador del navegador.

Si existe una versión incompatible de ChromeDriver instalada
en el PATH, puede utilizarse la siguiente configuración
en Git Bash antes de ejecutar las pruebas:

```bash
export SE_SKIP_DRIVER_IN_PATH=true
```

Durante el desarrollo se detectaron advertencias del administrador
de contraseñas de Chrome al utilizar las credenciales públicas
de SauceDemo.

Para evitar interferencias durante la automatización se configuraron
preferencias específicas en la instancia de Chrome utilizada por Selenium.

Esta configuración no modifica las preferencias del navegador personal.

## Control de versiones

El desarrollo se realizó utilizando ramas para separar
las funcionalidades del proyecto:

- main: rama principal.
- feature/ui-testing: automatización de pruebas UI.
- feature/api-testing: automatización de pruebas API.
- feature/reporting: logging, reportes y capturas de pantalla.

Las ramas de desarrollo fueron integradas a main mediante merges,
manteniendo un historial de commits descriptivos.

## Resultado final

- 5 casos de prueba UI.
- 4 casos de prueba API.
- 9 casos de prueba aprobados en la ejecución de referencia.
- Reportes HTML automáticos.
- Capturas de pantalla ante fallos UI.
- Logging centralizado para UI y API.

Proyecto desarrollado como Trabajo Final Integrador
del curso de Automation Testing.
