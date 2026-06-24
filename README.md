# PixelArte

PixelArte es un sitio web desarrollado con Django para un estudio gráfico ficticio. El proyecto incluye páginas institucionales, formulario de contacto, panel privado de administración, autenticación de usuarios, consumo de API externa, API propia y envío automático de correos.

## Funcionalidades implementadas

El sitio cuenta con páginas independientes accesibles desde la barra de navegación:

* Inicio
* Portafolio
* Servicios
* Sobre nosotros
* Inspiración
* Contacto

La sección de contacto incluye un formulario desarrollado con Django Forms y validaciones adicionales mediante JavaScript. Las consultas enviadas desde el sitio se almacenan en una base de datos PostgreSQL utilizando el ORM de Django.

## Clasificación de consultas

Cada solicitud recibida se clasifica automáticamente según el contenido del mensaje:

* Consulta Comercial: si el mensaje contiene precio, costo, tarifa o compra.
* Consulta Técnica: si el mensaje contiene soporte, error, problema o ayuda.
* Consulta de RRHH: si el mensaje contiene trabajo, CV, empleo o linkedin.
* Consulta General: si no contiene ninguna de las palabras anteriores.

La categoría asignada se muestra en el panel de administración y también se incluye en el asunto del correo automático enviado al cliente.

## Panel de administración

Se desarrolló un panel privado que permite visualizar, modificar y eliminar las solicitudes recibidas desde la web.

Antes del listado de solicitudes, el panel muestra un resumen estadístico con:

* Cantidad total de solicitudes recibidas.
* Cantidad de solicitudes comerciales.
* Cantidad de solicitudes técnicas.
* Cantidad de solicitudes de RRHH.
* Cantidad de solicitudes generales.

El acceso al panel está protegido mediante el sistema de autenticación de Django.

## Autenticación y usuarios permitidos

El sistema incluye registro, validación de cuenta, inicio de sesión, dashboard, cierre de sesión y recuperación de contraseña.

El registro está restringido a usuarios previamente cargados en la tabla de usuarios permitidos. Para la evaluación se incluye el siguiente correo en la migración inicial:

```txt
annavillegas@live.com.ar
```

Si el correo ingresado no se encuentra en la tabla de usuarios permitidos, el sistema muestra un mensaje de acceso restringido.

## API propia

El proyecto incluye una API interna desarrollada con Django REST Framework que permite consultar en formato JSON las solicitudes recibidas desde el formulario.

Ruta:

```txt
/api/consultas/
```

## API externa

Se consume una API externa gratuita relacionada con la temática visual del sitio. En este caso se utiliza The Color API para obtener información sobre un color asociado a la identidad visual de PixelArte.

URL utilizada:

```txt
https://www.thecolorapi.com/id?hex=A3FF12
```

La información se muestra en la sección:

```txt
/inspiracion/
```

También se expone desde una vista DRF en:

```txt
/api/color-destacado/
```

## Envío de correos

El proyecto está preparado para enviar correos mediante el servidor SMTP indicado en la consigna:

```txt
EMAIL_HOST=c2280296.ferozo.com
EMAIL_PORT=465
EMAIL_USE_SSL=True
EMAIL_USE_TLS=False
```

El correo configurado como destinatario de las solicitudes del formulario es:

```txt
annavillegas@live.com.ar
```

## Base de datos

El proyecto utiliza PostgreSQL como base de datos.

La configuración se realiza mediante variables de entorno, evitando dejar credenciales sensibles escritas directamente en el código fuente.

## Instalación local

Crear y activar el entorno virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Crear una base de datos PostgreSQL llamada:

```txt
pixelarte
```

Crear un archivo `.env` en la raíz del proyecto con las variables necesarias:

```env
DEBUG=True
SECRET_KEY=django-insecure-local-pixelarte

POSTGRES_DB=pixelarte
POSTGRES_USER=postgres
POSTGRES_PASSWORD=contraseña_de_postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

EMAIL_HOST=c2280296.ferozo.com
EMAIL_PORT=465
EMAIL_USE_SSL=True
EMAIL_USE_TLS=False
EMAIL_HOST_USER=correo_asignado
EMAIL_HOST_PASSWORD=contraseña_asignada
DEFAULT_FROM_EMAIL=correo_asignado
CLIENT_EMAIL=annavillegas@live.com.ar
```

Aplicar migraciones:

```bash
python manage.py migrate
```

Crear un superusuario:

```bash
python manage.py createsuperuser
```

Ejecutar el servidor local:

```bash
python manage.py runserver
```

## Rutas principales

```txt
/
/portafolio/
/servicios/
/nosotros/
/inspiracion/
/contacto/
/registro/
/validar-cuenta/
/login/
/dashboard/
/panel/consultas/
/api/consultas/
/api/color-destacado/
```

## Despliegue

El proyecto está preparado para ser desplegado en Render. Incluye los archivos necesarios para la instalación de dependencias, recolección de archivos estáticos, migraciones y ejecución mediante Gunicorn.

Archivos incluidos:

```txt
requirements.txt
build.sh
render.yaml
```

## Seguridad

El proyecto incluye un archivo `.gitignore` para excluir archivos locales y privados como:

```txt
.env
.venv/
__pycache__/
*.pyc
db.sqlite3
*.sqlite3
staticfiles/
```