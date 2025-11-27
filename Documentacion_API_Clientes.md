# DOCUMENTACIÓN TÉCNICA: API DE CLIENTES

Esta documentación detalla la estructura y funcionamiento de la **API de Clientes**, desarrollada bajo una arquitectura **limpia, mantenible y escalable**. El objetivo es explicar la finalidad de cada directorio y archivo que compone el proyecto.

> [!NOTE]
> Las carpetas `__pycache__` y archivos `__init__.py` son generados automáticamente por Python para la gestión de módulos y caché, por lo que no requieren manipulación manual.

## 1. ESTRUCTURA GENERAL DEL PROYECTO

A continuación, se presenta la estructura de directorios y archivos principales del proyecto:

```text
API_clientes/
│
├── app/                       # Núcleo de la aplicación (Lógica, BD, Rutas, etc.)
├── .env                       # Variables de entorno (Configuración sensible)
├── Documentacion_API_Clientes.md # Documentación técnica (Este archivo)
├── main.py                    # Punto de entrada de la aplicación
├── requirements.txt           # Dependencias del proyecto
├── Dockerfile                 # Definición de imagen Docker para la API
└── docker-compose.yml         # Orquestación de contenedores (API + BD)
```

### Descripción de Archivos Raíz

*   **`app/`**: Contiene el código fuente principal del proyecto: conexión a base de datos, rutas (endpoints), lógica de negocio (servicios), repositorios y configuraciones. Es el "corazón" del sistema.
*   **`.env`**: Almacena variables de entorno críticas como credenciales de base de datos, `SECRET_KEY`, y configuraciones de entorno. **No debe subirse al repositorio** por seguridad.
*   **`Documentacion_API_Clientes.md`**: Archivo actual que sirve como guía de referencia técnica.
*   **`main.py`**: Archivo principal que inicializa la aplicación FastAPI, configura los middlewares e incluye los routers. Es el punto de partida para ejecutar el servidor.
*   **`requirements.txt`**: Lista todas las librerías y versiones necesarias para ejecutar el proyecto. Fundamental para la instalación de dependencias y despliegue.
*   **`Dockerfile`**: Instrucciones para construir la imagen Docker de la aplicación, asegurando un entorno de ejecución consistente.
*   **`docker-compose.yml`**: Define y ejecuta servicios multicontenedor. Permite levantar la API y la base de datos (MongoDB) simultáneamente con un solo comando, simplificando el despliegue y desarrollo local.

---

## 2. EL CORAZÓN DEL PROYECTO (`app/`)

La carpeta `app/` modulariza la aplicación siguiendo principios de responsabilidad única:

```text
app/
├── core/
│   ├── config.py          # Configuración centralizada (env vars)
│   └── security.py        # Lógica de seguridad y autenticación (JWT, Hashing)
│
├── db/
│   ├── cliente_mongodb.py # Cliente de conexión a MongoDB
│   ├── models/            # Modelos de base de datos (ODM)
│   └── schemas/           # Esquemas Pydantic (Validación y Serialización)
│
├── repositories/
│   └── cliente_repository.py # Capa de acceso a datos (CRUD puro)
│
├── services/
│   └── cliente_service.py   # Lógica de negocio y reglas de aplicación
│
├── routers/
│   ├── clientes_router.py   # Endpoints de gestión de clientes
│   └── auth_router.py       # Endpoints de autenticación
│
├── utils/
│   └── helpers.py           # Funciones de utilidad reutilizables
│
└── tests/                   # Suite de pruebas automatizadas
    ├── __init__.py
    ├── conftest.py          # Configuración y Fixtures de pruebas
    ├── test_auth_router.py  # Pruebas de autenticación
    ├── test_clientes_router.py # Pruebas de endpoints de clientes
    └── test_clientes_service.py # Pruebas unitarias de servicios
```

### Detalle de Componentes

#### `core/`
Contiene la configuración base.
*   **`config.py`**: Carga y valida las variables de entorno desde el archivo `.env`, proveyendo una interfaz tipada para la configuración.
*   **`security.py`**: Implementa funciones críticas de seguridad, como el hasheo de contraseñas y la generación/validación de tokens JWT.

#### `db/`
Maneja la persistencia de datos.
*   **`cliente_mongodb.py`**: Establece y gestiona la conexión con MongoDB.
*   **`models/`**: Define la estructura de los datos tal como se almacenan en la base de datos.
*   **`schemas/`**: Define los esquemas de entrada y salida (DTOs) para la validación de datos en la API, traduciendo entre el formato JSON y los modelos internos.

#### `repositories/`
Abstrae el acceso a la base de datos.
*   **`cliente_repository.py`**: Encapsula las operaciones directas con MongoDB (insertar, buscar, actualizar, eliminar). Aquí se usa el driver (ej. `pymongo` o `motor`) para interactuar con las colecciones.

#### `services/`
Contiene la lógica pura del negocio.
*   **`cliente_service.py`**: Orquesta las operaciones. Recibe datos de los routers, aplica reglas de negocio (validaciones lógicas, cálculos), y delega la persistencia a los repositorios. Es independiente del framework web.

#### `routers/`
Define la interfaz HTTP de la API.
*   **`clientes_router.py`** y **`auth_router.py`**: Agrupan los endpoints por funcionalidad. Reciben las peticiones HTTP, validan los esquemas de entrada y llaman a los servicios correspondientes. Permiten mantener `main.py` limpio y organizado.

#### `utils/`
*   **`helpers.py`**: Funciones auxiliares genéricas (ej. formateo de fechas, validaciones comunes) que son utilizadas transversalmente por varios componentes.

---

## 3. SUITE DE PRUEBAS (`tests/`)

La calidad del software se asegura mediante una suite de pruebas robusta ubicada en `app/tests/`. Estas pruebas verifican que cada componente funcione aisladamente y en conjunto.

### Estructura de Pruebas

*   **`conftest.py`**:
    *   Archivo de configuración de `pytest`.
    *   Define **fixtures** compartidos, como clientes de prueba (`TestClient`) y conexiones simuladas a base de datos (mocking), que se reutilizan en múltiples archivos de prueba para evitar redundancia y asegurar un entorno limpio para cada test.

*   **`test_auth_router.py`**:
    *   Valida los flujos de autenticación.
    *   Pruebas: Registro de usuarios, inicio de sesión (login) exitoso, manejo de credenciales inválidas y generación correcta de tokens.

*   **`test_clientes_router.py`**:
    *   Pruebas de integración para los endpoints de clientes.
    *   Verifica que las rutas (GET, POST, PUT, DELETE) respondan con los códigos de estado HTTP correctos (200, 201, 404, etc.) y que la estructura del JSON de respuesta sea la esperada.

*   **`test_clientes_service.py`**:
    *   Pruebas unitarias para la lógica de negocio.
    *   Se enfoca en probar las funciones de `cliente_service.py` aislando las dependencias (como la base de datos) mediante **mocks**. Esto asegura que la lógica interna (validaciones, transformaciones) sea correcta independientemente de la base de datos.

### 4. PRUEBAS DE FUNCIONALIDAD DE LA API(CON DOCKER y SIN DOCKER):

* 📽️ Explicación de funcionalidad de la API sin docker: [Funcionalidad API sin Docker](https://www.youtube.com/watch?v=6e4JxPGOaTo)
* 📽️ Explicación de funcionalidad de la API con docker: [Funcionalidad API con Docker](https://www.youtube.com/watch?v=mJu1Lbqx4Bs)