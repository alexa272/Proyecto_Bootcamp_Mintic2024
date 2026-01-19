# proyecto-bootcamp-mintic - Impulsando Emprendimientos

**Autora:** Alexandra Santa M

## Descripción del Proyecto

Plataforma web desarrollada en Python y Flask diseñada para impulsar el ecosistema emprendedor mediante la educación, conexión y visualización de datos relacionados con el emprendimiento.

## Objetivos

1. **Educación:** Proporcionar información clara sobre los conceptos básicos del emprendimiento
2. **Guías Prácticas:** Ofrecer recursos y guías prácticas para emprendedores
3. **Inspiración:** Compartir historias de éxito de emprendedores para fomentar una mentalidad emprendedora
4. **Comunidad:** Crear un espacio para que emprendedores interactúen, compartan experiencias, hagan networking y encuentren colaboradores
5. **Conexiones:** Conectar a los emprendedores con inversores, mentores y otras oportunidades de negocio

## Tecnologías Utilizadas

- **Backend:** Python, Flask
- **Visualización de Datos:** Matplotlib, Pandas
- **Frontend:** HTML, CSS, JavaScript
- **Base de Datos:** Archivos CSV

## Estructura del Proyecto

```
impulsando-emprendimientos/
│
├── generalGraficos.py          # Archivo principal de la aplicación
├── templates/                  # Archivos HTML
├── static/                     # CSS, JS, imágenes
├── dato.csv                    # Datos principales
├── datoEncuesta.csv           # Datos de encuestas
├── datosTorta.csv             # Datos para gráficos tipo torta
└── venv/                       # Entorno virtual (no incluido en Git)
```

## Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/alexa272/Proyecto_Bootcamp_Mintic2024.git
cd Proyecto_Bootcamp_Mintic2024
```

### 2. Crear un entorno virtual

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar las dependencias

```bash
pip install flask pandas matplotlib
```

## Ejecución del Proyecto

### 1. Activar el entorno virtual

**En Windows:**
```bash
venv\Scripts\activate
```

**En Mac/Linux:**
```bash
source venv/bin/activate
```

### 2. Ejecutar la aplicación

```bash
python generalGraficos.py
```

### 3. Acceder a la aplicación

Abre tu navegador web y visita:
```
http://127.0.0.1:5000/
```

### 4. Detener la aplicación

Presiona `Ctrl + C` en la terminal

## Archivos de Datos

El proyecto utiliza tres archivos CSV para almacenar y visualizar información:

- **dato.csv:** Contiene los datos principales del proyecto
- **datoEncuesta.csv:** Almacena las respuestas de encuestas realizadas
- **datosTorta.csv:** Datos utilizados para generar gráficos tipo torta

## Características Principales

- Visualización de datos mediante gráficos interactivos
- Gestión de información sobre emprendimientos
- Interfaz web intuitiva y responsive
- Análisis de datos de encuestas
- Generación automática de reportes visuales

## Solución de Problemas

### Error: "Module not found"
Asegúrate de haber activado el entorno virtual y de haber instalado todas las dependencias:
```bash
pip install flask pandas matplotlib
```

### Error: "Port already in use"
Si el puerto 5000 está ocupado, puedes cambiar el puerto en el archivo `generalGraficos.py` o detener el proceso que está usando ese puerto.

### Las librerías aparecen subrayadas en VS Code
1. Presiona `Ctrl + Shift + P`
2. Escribe: `Python: Select Interpreter`
3. Selecciona el intérprete de tu entorno virtual (`./venv/Scripts/python.exe`)

## Contribuciones

Las contribuciones son bienvenidas. Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu característica (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## Repositorio

[https://github.com/alexa272/Proyecto_Bootcamp_Mintic2024](https://github.com/alexa272/Proyecto_Bootcamp_Mintic2024)

## Licencia

Este proyecto fue desarrollado como parte del Bootcamp MinTIC.

## Contacto

**Alexandra Santa M** **[Alexandra Santa Muñoz]([https://github.com/alexa272]**

---

*Desarrollado con ❤️ para impulsar el ecosistema emprendedor*
