# GRUPO 3
# SISTEMA DE INVENTARIO Y SUMINISTROS  

# DESCRIPCIÓN DEL PROYECTO 

Lo que nuestro equipo busca crear es un sistema de inventario y suministros que apoye a tener una mejor organización con los suministros y el inventario de un albergue. Para implementar esta idea, tras un breve estudio e investigación, tomamos en cuenta el "Albergue Peluchin".

El Albergue Peluchin no cuenta con un sistema de inventario, por lo que el registro de alimentos e insumos, las donaciones recibidas y su entrega a las mascotas se llevan sin un control organizado. Esto provoca desorden, pérdida de recursos y dificultades para dar seguimiento a las actividades de asistencia.

# OBJETIVO GENERAL

Nuestro objetivo como equipo es desarrollar un sistema de inventario y suministros para el Albergue Peluchin que permita controlar los alimentos e insumos, gestionar las donaciones, dar seguimiento a los cuidados especiales de las mascotas y facilitar el intercambio de información con otras instituciones, evitando la pérdida de recursos y mejorando su uso.

# INTEGRANTES

| N° | Nombre completo | Rol | GitHub |
|---|---|---|---|
| 1 | Medinaceli Andrade Fernando Yeray | Scrum Master | @Fma748 |
| 2 | Mamani Quispe Elvis | Lider de Documento| @BiscochoTK |
| 3 | Apaza Nistaza David Abraham | Developer | @DavidNistaza07-pixel |
| 4 | Magueño Cano Benjamin | Developer | @maguenobenjamin-maker |
| 5 | Nina Garcia Hugo Marcelo | Product Owner| @Cannzert |

# DESCRIPCIÓN

El proyecto **F5.exe – Sistema de Inventario y Suministros Albergue Peluchin** consiste en el desarrollo de un programa informático orientado a mejorar el registro, la organización y el control de los alimentos, insumos y donaciones del albergue.

El sistema facilita el manejo de la información mediante funcionalidades que permiten registrar productos, controlar sus cantidades disponibles, gestionar sus entradas y salidas, identificar productos próximos a vencer y realizar un seguimiento de las donaciones recibidas.

Asimismo, contempla el registro de las mascotas, de lo que consume cada una y de los cuidados especiales que reciben, permitiendo mantener una mejor organización de la información y una distribución más ordenada de los suministros.

También incluye una **parte contable básica**: calcula lo que se gastó en cada mascota desde que entró hasta que salió del albergue, registra las ventas de accesorios, los ingresos y los gastos, y muestra reportes con gráficas. Todos los reportes y listas se pueden descargar en **PDF** (para imprimir) y en **Excel / CSV**.


# 1. REQUISITOS

Para instalar y ejecutar el proyecto se necesitan las siguientes herramientas y tecnologías.

## 1.1. Herramientas y versiones

| Herramienta | Versión de referencia | Función |
|---|---|---|
| Visual Studio Code | Versión estable | Editor de código fuente |
| XAMPP | 8.5.12 | Entorno de servidor local |
| Apache | 2.4.65 | Permite acceder a phpMyAdmin |
| MariaDB | 10.11.16 | Sistema de gestión de base de datos |
| PHP | 8.5.12 | Componente incluido en XAMPP, utilizado por phpMyAdmin |
| phpMyAdmin | 5.2.3 | Administración de la base de datos |
| Python | 3.14.10 | Lenguaje de programación |
| Tkinter | Incluido con Python | Desarrollo de la interfaz gráfica |
| mysql-connector-python | 26.10.0 | Conexión entre Python y MariaDB |
| tkcalendar | 1.6 o superior | Calendario para elegir las fechas |
| reportlab | 4.0 o superior | Reportes en PDF |
| openpyxl | 3.1 o superior | Reportes en Excel (.xlsx) |

> **Nota:** Las versiones de XAMPP y sus componentes corresponden al paquete de referencia XAMPP 8.5.12. Si se utiliza otra versión, las versiones de PHP, MariaDB y phpMyAdmin pueden variar.

## 1.2. Requisitos de software

| Requisito | Descripción |
|---|---|
| Sistema operativo | Windows 10 o Windows 11 |
| Editor de código | Visual Studio Code |
| Servidor local | XAMPP instalado |
| Lenguaje de programación | Python instalado y agregado al PATH |
| Interfaz gráfica | Tkinter |
| Administrador de base de datos | phpMyAdmin |
| Base de datos | MariaDB proporcionada por XAMPP |
| Extensión de Python | Python de Microsoft para Visual Studio Code |
| Dependencia | mysql-connector-python |

## 1.3. Tecnologías utilizadas

| Tecnología | Aplicación dentro del proyecto |
|---|---|
| Python | Desarrollo de la lógica y funcionalidades del sistema. |
| Tkinter | Creación de ventanas, formularios y tablas. |
| XAMPP | Ejecución local de los servicios de Apache y MariaDB. |
| MariaDB | Almacenamiento y gestión de la información. |
| phpMyAdmin | Creación, importación y administración de la base de datos. |
| PHP | Componente incluido en XAMPP para el funcionamiento de phpMyAdmin. |
| Visual Studio Code | Edición y ejecución del código fuente. |


# 2. BASE DE DATOS

## 2.1. Información general

| Característica | Descripción |
|---|---|
| Nombre de la base de datos | Albergue_Peluchin |
| Tipo de base de datos | Relacional |
| Motor de base de datos | MariaDB |
| Entorno de ejecución | XAMPP |
| Administrador | phpMyAdmin |
| Número de tablas | 22: 17 del inventario y 5 de la parte contable (más la vista V_Mascota) |
| Código en cada tabla | Todas las tablas tienen la columna `codigo` (por ejemplo PRD-0001, MAS-0001), que el sistema genera automáticamente |

## 2.2. Tablas del sistema

La base de datos está compuesta por las siguientes 22 tablas:

| N.º | Nombre de la tabla | Función general |
|---|---|---|
| 1 | Usuario | Almacena la información de los usuarios del sistema. |
| 2 | Categoria | Organiza los productos por categorías. |
| 3 | Unidad_Medida | Define las unidades utilizadas para los productos. |
| 4 | Especie | Registra las especies de animales (perro, gato...). |
| 5 | Raza | Registra las razas de cada especie. |
| 6 | Producto | Almacena la información de los productos e insumos. |
| 7 | Inventario | Guarda el stock actual y el stock mínimo de cada producto. |
| 8 | Institucion | Registra las instituciones relacionadas con el albergue. |
| 9 | Donante | Registra la información de los donantes. |
| 10 | Donacion | Almacena las donaciones recibidas. |
| 11 | Lote | Permite controlar cantidades y fechas de vencimiento. |
| 12 | Movimiento | Registra las entradas y salidas de inventario (incluidas las entregas). |
| 13 | Detalle_Movimiento | Almacena el detalle de cada movimiento: lote, cantidad, concepto y destinatario. |
| 14 | Mascota | Registra los animales del albergue. |
| 15 | Cuidados_Especiales | Registra los programas de atención especial. |
| 16 | Mascota_Cuidado | Relaciona las mascotas con los cuidados especiales en los que están inscritas. |
| 17 | Beneficiario | Registra lo que recibe cada mascota (categoría, fecha, unidad y cantidad). |
| 18 | Costo_Especie | Lo que cuesta cuidar un animal un día: alimento, veterinaria e higiene (perro Bs 7,62 y gato Bs 3,52 según el plan contable). |
| 19 | Accesorio | Accesorios que el albergue vende: costo, precio de venta y stock. |
| 20 | Venta | Ventas de accesorios. La base completa el precio y el costo, controla el stock y lo descuenta. |
| 21 | Ingreso | Dinero que recibe el albergue: donaciones en efectivo, eventos, cuotas de adopción y otros. |
| 22 | Gasto | Gastos del albergue: alquiler, luz, agua, internet, veterinario externo... |

## 2.3. Cambios respecto a la versión anterior

| Cambio | Descripción |
|---|---|
| Columna `codigo` | Se agregó a todas las tablas. |
| Tablas nuevas | Mascota, Inventario, Especie, Raza y Mascota_Cuidado. |
| Beneficiario | Ahora registra el consumo de cada mascota. Los datos de las mascotas pasaron a la tabla Mascota. |
| Programa | Cambió de nombre a Cuidados_Especiales. |
| Programa_Beneficiario | Cambió de nombre a Mascota_Cuidado. |
| Lote | Se eliminó la columna `id_donacion`. Donacion se mantiene como registro aparte. |
| Detalle_Movimiento | Se agregaron las columnas `concepto` (entradas y salidas) y `destinatario` (solo salidas). |
| Entrega | Se eliminó la tabla. Las entregas se registran como Movimiento de tipo SALIDA. |
| Producto | El stock mínimo pasó a la tabla Inventario. |

## 2.4. Datos de prueba

El archivo `Base_de_Datos/datos_prueba.sql` llena todas las tablas, menos `Usuario`, con datos variados para probar el sistema: 38 mascotas (perros, gatos y conejos, algunas ya adoptadas), 13 productos con sus lotes, entradas y salidas, donantes, donaciones, cuidados especiales, consumo de cada mascota, accesorios, ventas, ingresos y gastos de los últimos 6 meses.

Las fechas se escriben respecto al día de hoy (`CURDATE() - INTERVAL n DAY`), así los datos siempre cumplen las reglas de la base (ninguna fecha futura, ningún lote ingresado ya vencido) y siempre hay alertas de stock bajo y de lotes por vencer para revisar.

Se carga en una base recién creada (y con el administrador ya creado) con `py cargar_datos.py`, o desde phpMyAdmin con **Importar**.

## 2.5. Administración de la base de datos

La base de datos se administra mediante phpMyAdmin, incluido en XAMPP.

| Componente | Función |
|---|---|
| Apache | Permite acceder a phpMyAdmin desde el navegador. |
| MySQL (XAMPP) | Inicia el servicio MariaDB. |
| MariaDB | Gestiona y almacena los datos del sistema. |
| phpMyAdmin | Permite visualizar, importar y administrar las tablas. |

> **Importante:** No es necesario instalar MySQL Server por separado ni utilizar DBeaver. El servicio de base de datos se inicia directamente desde el módulo MySQL del panel de control de XAMPP.

---

# 3. INSTALACIÓN PASO A PASO (PARA REVISAR Y PROBAR EL SISTEMA)

Esta guía es para una persona externa al equipo (docente, evaluador o revisor) que quiere instalar el programa en su computadora y probarlo. La base de datos del albergue ya está creada y funcionando en el servidor del proyecto, así que **no hace falta instalar XAMPP, MySQL ni phpMyAdmin**: el programa se conecta a esa base por internet.

| Paso | Qué se hace | Tiempo aproximado |
|---|---|---|
| 3.1 | Instalar Python | 5 minutos |
| 3.2 | Descargar el proyecto | 2 minutos |
| 3.3 | Instalar las dependencias | 2 minutos |
| 3.4 | Pedir los datos de acceso | Según la respuesta del equipo |
| 3.5 | Configurar la conexión | 2 minutos |
| 3.6 | Ejecutar el sistema e iniciar sesión | 1 minuto |
| 3.7 | Probar el sistema | Libre |
| 3.8 | Ver la base de datos en phpMyAdmin (opcional) | 2 minutos |

## 3.1. Instalar Python

1. Descargar Python para Windows desde https://www.python.org/downloads/
2. Ejecutar el instalador y **marcar la casilla «Add Python to PATH»** antes de presionar **Install Now**.
3. Abrir una terminal (tecla Windows, escribir `cmd` y presionar Enter) y comprobar:

```
py --version
```

Debe mostrar la versión de Python (por ejemplo `Python 3.14.10`).

```
py -m tkinter
```

Debe abrirse una ventana pequeña de prueba. Si aparece, la parte gráfica (Tkinter) funciona; se puede cerrar.

> **Opcional:** Visual Studio Code sirve para ver el código, pero no es necesario para usar el programa.

## 3.2. Descargar el proyecto

**Forma 1 (sin Git):**

1. Abrir https://github.com/Fma748/F5.exe_Sistema_Albergue_Peluchin
2. Presionar el botón verde **Code** y luego **Download ZIP**.
3. Clic derecho sobre el archivo descargado, **Extraer todo...** y **Extraer**.

**Forma 2 (con Git):**

```
git clone https://github.com/Fma748/F5.exe_Sistema_Albergue_Peluchin
```

Dentro de la carpeta del proyecto deben estar `app.py`, `conexion.py`, `requirements.txt` y la carpeta `imagenes`.

## 3.3. Instalar las dependencias

1. Abrir la carpeta del proyecto en el Explorador de archivos.
2. Escribir `cmd` en la barra de direcciones de la carpeta y presionar Enter: se abre una terminal ya ubicada en el proyecto.
3. Ejecutar:

```
py -m pip install -r requirements.txt
```

| Dependencia | Para qué sirve |
|---|---|
| mysql-connector-python | Conectar el programa con la base de datos. |
| tkcalendar | El calendario para elegir las fechas. |
| reportlab | Crear los reportes en PDF. |
| openpyxl | Crear los reportes en Excel. |

## 3.4. Pedir los datos de acceso

Los datos de conexión a la base de datos no se publican en GitHub por seguridad. Hay que pedirlos al administrador del proyecto (Scrum Master, @Fma748):

| Dato | Para qué sirve |
|---|---|
| Host y puerto | Dirección del servidor donde está la base de datos. |
| Usuario y contraseña de la base de datos | Permiten que el programa se conecte a la base (y entrar a phpMyAdmin). |
| Enlace de phpMyAdmin (opcional) | Permite ver las tablas de la base desde el navegador (paso 3.8). |

Para **iniciar sesión en el programa** ya existe una cuenta de prueba (no hace falta pedirla):

| Usuario del sistema | Contraseña |
|---|---|
| `Prueba` | `Prueba2026*` |

> **Importante:** el servidor está en la computadora del administrador y se comparte por un túnel (Pinggy). Solo funciona mientras ese equipo está encendido y el túnel abierto, y la dirección y el puerto cambian cada vez que el túnel se vuelve a abrir. Conviene coordinar con el equipo la hora de la revisión.

## 3.5. Configurar la conexión

1. Abrir el archivo `conexion.py` de la carpeta del proyecto con el Bloc de notas (clic derecho, **Abrir con**, **Bloc de notas**).
2. Reemplazar todo su contenido por lo siguiente, escribiendo los datos recibidos en el paso 3.4:

```python
import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="DIRECCION-DEL-TUNEL.run.pinggy-free.link",   # dato del administrador
        port=00000,                                       # dato del administrador (solo números)
        user="USUARIO",                                   # dato del administrador
        password="CONTRASEÑA",                            # dato del administrador
        database="albergue_peluchin"
    )
```

3. Guardar el archivo (**Ctrl + S**).

> Las comillas se mantienen alrededor del host, el usuario y la contraseña; el puerto va **sin** comillas.

## 3.6. Ejecutar el sistema e iniciar sesión

En la terminal abierta en la carpeta del proyecto, ejecutar:

```
py app.py
```

Se abre la ventana de inicio de sesión del albergue. Escribir la cuenta de prueba y presionar **INGRESAR AL SISTEMA**:

| Campo | Valor |
|---|---|
| Usuario | `Prueba` |
| Contraseña | `Prueba2026*` |

La contraseña distingue mayúsculas y minúsculas y termina en asterisco (`*`).

Si aparece «No se pudo conectar a MySQL», revisar la sección 6 (Solución de problemas).

## 3.7. Probar el sistema

La base del servidor ya tiene datos del albergue, así que se puede probar directamente. Recorrido sugerido:

| Orden | Pantalla | Qué probar |
|---|---|---|
| 1 | Inicio | Ver la franja de alertas (stock bajo y lotes por vencer) y los botones de cada sección. |
| 2 | Existencias | Ver cuánto hay de cada producto; las filas en color necesitan atención. |
| 3 | Registrar entrada o salida | Registrar una ENTRADA de un producto y luego una SALIDA para una mascota. |
| 4 | Historial de movimientos | Comprobar que aparecen los dos movimientos registrados. |
| 5 | Lotes y vencimientos | Ver que la salida descontó primero el lote que vence antes. |
| 6 | Mascotas y Consumo por mascota | Ver que el consumo de la mascota quedó anotado solo. |
| 7 | Alertas y Cálculo de las alertas | Ver las alertas y resolver el modelo matemático paso a paso. |
| 8 | Resumen general | Ver los números generales del albergue. |
| 9 | Cualquier formulario | Probar las validaciones: un nombre con solo números, una fecha futura o un teléfono de 9 dígitos deben ser rechazados. |
| 10 | Parte contable › Gasto por mascota | Ver lo gastado en cada mascota y abrir la ficha de una con doble clic. |
| 11 | Parte contable › Ventas de accesorios | Registrar una venta y comprobar en «Accesorios» que el stock bajó. |
| 12 | Parte contable › Ventas, ingresos y gastos | Elegir un período y revisar lo vendido, lo ganado y lo gastado. |
| 13 | Cualquier reporte o lista | Presionar **PDF** y **EXCEL** y abrir los archivos descargados. |

> Los datos que se registren durante la prueba quedan guardados en la base real del proyecto. Para no mezclarlos, se recomienda usar nombres que indiquen que son de prueba (por ejemplo «Prueba revisor»).

## 3.8. Ver la base de datos en phpMyAdmin (opcional)

Para revisar las tablas y los datos directamente, la base también se comparte con phpMyAdmin por un túnel de Pinggy. No hace falta instalar nada: solo un navegador.

1. Abrir en el navegador el enlace de phpMyAdmin que dio el administrador. Tiene esta forma:

```
https://DIRECCION-DEL-TUNEL.a.free.pinggy.link/phpmyadmin
```

2. En la pantalla de inicio de phpMyAdmin escribir el **usuario y la contraseña de la base de datos** (los mismos del archivo `conexion.py`, paso 3.5) y presionar **Continuar**.
3. A la izquierda, elegir la base **albergue_peluchin** para ver sus 22 tablas (sección 2.2).

| Qué revisar | Dónde |
|---|---|
| Datos de una tabla | Clic en el nombre de la tabla, pestaña **Examinar**. |
| Estructura y reglas (CHECK) | Pestaña **Estructura**. |
| Triggers de validación | Base `albergue_peluchin`, pestaña **Disparadores**. |
| Ver que un movimiento hecho en el programa quedó guardado | Tablas `Movimiento`, `Detalle_Movimiento`, `Lote` e `Inventario`. |

> **Recomendación:** usar phpMyAdmin solo para consultar. Los datos se registran desde el programa, que aplica todas las validaciones y genera los códigos automáticos (PRD-0001, MAS-0001...).

> El enlace de phpMyAdmin también dura como máximo 60 minutos y cambia cada vez que el administrador abre el túnel de nuevo.

# 4. FUNCIONALIDADES DEL SISTEMA

El sistema contempla los siguientes módulos y operaciones:

| Módulo | Funcionalidades |
|---|---|
| Gestión de usuarios | Inicio de sesión, registro, consulta y modificación de usuarios (solo el rol ADMIN). |
| Gestión de productos | Registro, consulta y modificación de productos y de su stock mínimo. |
| Listas de apoyo | Categorías de productos, unidades de medida, especies y razas. |
| Gestión de donaciones | Registro de donantes, instituciones y donaciones. |
| Control de inventario | Registro de entradas y salidas en una sola pantalla. |
| Control de lotes | Seguimiento de cantidades y fechas de vencimiento. |
| Gestión de mascotas | Registro de mascotas, de su ingreso y salida, y de lo que consume cada una. |
| Cuidados especiales | Registro de cuidados especiales e inscripción de mascotas. |
| Reportes y consultas | Existencias, historial de movimientos, alertas, cálculo de las alertas paso a paso y resumen general con gráficas. |
| Parte contable | Gasto por mascota, ventas de accesorios, ingresos, gastos y sus reportes con gráficas. |
| Descarga de reportes | Botones **PDF** y **EXCEL** en las listas y los reportes. |

## 4.1. Control de inventario

| Operación | Descripción |
|---|---|
| Entradas | Cada producto que ingresa crea un lote con su cantidad y fecha de vencimiento (opcional). |
| Salidas | Descuentan primero el lote que vence antes. Los lotes vencidos no se entregan. |
| Concepto | Se registra en entradas y salidas (compra, donación, alimentación, atención veterinaria...). |
| Destinatario | Se registra solo en las salidas (una persona, institución o mascota). |
| Mascota beneficiaria | Si una salida es para una mascota, el consumo queda anotado automáticamente en Beneficiario. |
| Existencias | El Inventario se actualiza solo con cada movimiento. |
| Validación | Comprobación de cantidades disponibles antes de registrar una salida. |
| Stock mínimo | Identificación de productos con existencias bajas. |
| Vencimientos | Consulta de lotes vencidos y de los que vencen en los próximos 30 días. |

## 4.2. Pantallas del sistema

| Sección | Pantallas |
|---|---|
| Inventario | Registrar entrada o salida, Existencias, Lotes y vencimientos, Historial de movimientos, Productos. |
| Mascotas | Mascotas, Consumo por mascota, Cuidados especiales, Inscribir en un cuidado. |
| Donaciones | Donaciones recibidas, Donantes, Instituciones. |
| Listas y usuarios | Categorías de productos, Unidades de medida, Especies, Razas, Usuarios. |
| Reportes | Alertas (stock bajo y vencimientos), Cálculo de las alertas y Resumen general. |
| Parte contable (botón al pie del inicio) | Reportes: Gasto por mascota, Ventas, ingresos y gastos, Reporte del inventario. Registros: Ventas de accesorios, Ingresos, Gastos, Accesorios, Costo diario por especie. |

## 4.3. Características de la interfaz

| Característica | Descripción |
|---|---|
| Logo del albergue | Se muestra en el inicio de sesión y en todas las pantallas. |
| Botones explicados | Cada botón del inicio indica para qué sirve. |
| Ayuda en pantalla | Cada pantalla tiene un recuadro amarillo que explica qué se hace ahí. |
| Códigos automáticos | El sistema genera el código de cada registro (PRD-0001, MAS-0001...). |
| Campos numéricos | Cantidad, stock mínimo y teléfono solo aceptan números. |
| Buscador | Las listas de registros tienen un cuadro para buscar. |
| Colores de alerta | Las filas en rojo o naranja indican poco stock, lotes por vencer o vencidos. |


## 4.4. Parte contable

Se abre con el botón **PARTE CONTABLE** al pie de la pantalla de inicio.

| Reporte | Qué muestra | Gráficas |
|---|---|---|
| Gasto por mascota | Lo gastado en cada mascota desde que entró hasta que salió (o hasta hoy): días, costo de un día, alimento, veterinaria, higiene y total. Filtros por estado, especie y nombre. Con doble clic se abre la ficha de la mascota, con el cálculo y lo que el inventario le entregó. | Mascotas en las que más se gastó · gasto por especie |
| Ventas, ingresos y gastos | Lo vendido, la ganancia por ventas, los otros ingresos, los gastos y el resultado del período elegido; lo vendido por accesorio, lo gastado por concepto y el detalle de cada operación. | Ingresos y gastos de los últimos 6 meses · de dónde vino el dinero |
| Reporte del inventario | Existencias de cada producto, productos con stock bajo y lotes vencidos o por vencer. | Estado de los productos · productos cerca del stock mínimo · movimientos por mes · productos por categoría |

Cálculos:

```
Días en el albergue = (fecha de salida u hoy) − fecha de ingreso + 1
Gasto de la mascota = días × (alimento + veterinaria + higiene de un día de su especie)
Ganancia por ventas = lo vendido − costo de lo vendido
Resultado           = ingresos (ventas + donaciones + eventos + adopciones)
                      − costo de lo vendido − cuidado de los animales − gastos
```

Ejemplo: un perro que estuvo 30 días cuesta 30 × Bs 7,62 = **Bs 228,60**.

Cada venta descuenta el stock del accesorio (la base no deja vender más de lo que hay) y, si se borra, las unidades vuelven al stock. Las donaciones de alimento no son ingresos en dinero: entran al inventario.

## 4.5. Reportes en PDF y Excel

Las listas de registro, Existencias, Lotes, Historial, Alertas, los reportes de la parte contable y el Resumen general tienen los botones:

| Botón | Qué descarga |
|---|---|
| **PDF** | Reporte listo para imprimir: logo, título, fecha, usuario, número de página, tablas con totales y las mismas gráficas de la pantalla. |
| **EXCEL** | Libro de Excel (.xlsx) con una hoja por tabla, números y fechas reales (se pueden sumar y ordenar). En la ventana para guardar también se puede elegir **CSV**. |

Las listas se descargan con la búsqueda que esté aplicada. Los archivos se guardan por defecto en la carpeta `Reportes/` y el sistema ofrece abrirlos. «Cálculo de las alertas» también se descarga en PDF con todos sus pasos.

## 4.6. Reglas de validación

El programa y la base de datos controlan los datos que se ingresan:

| Regla | Dónde se controla |
|---|---|
| Nombres de producto, categoría, unidad, donante, institución, cuidado especial, destino, concepto y destinatario: con letras, no solo números (mínimo 2 caracteres) | Programa y base (CHECK) |
| Nombres de mascota, especie, raza y nombre completo del usuario: solo letras (el campo no deja escribir números) | Programa y base (CHECK) |
| Nombre de usuario: 3 a 50 caracteres, letras, números, punto o guion bajo, sin espacios | Programa y base (CHECK) |
| Teléfonos: solo números, 7 u 8 dígitos (el campo nunca pasa de 8, ni al pegar) | Programa y base (CHECK, VARCHAR(8)) |
| Largo máximo de cada texto igual al de su columna | Programa (el campo no deja escribir más) y base |
| Cantidades: mayores que 0, hasta 999999.99 y máximo 2 decimales | Programa y base |
| Todas las fechas entre 1990 y 2099, y que existan (no 2026-02-30) | Programa y base (CHECK) |
| No pueden ser futuras: nacimiento, ingreso de mascota y de lote, recepción de donación, consumo e inscripción | Programa y base (triggers) |
| Mascota: nacimiento ≤ ingreso ≤ salida; la raza debe ser de su especie | Programa y base (CHECK y trigger) |
| Consumo e inscripción: dentro de la estadía de la mascota (entre su ingreso y su salida) | Programa y base (triggers) |
| Donante: INSTITUCION lleva institución; PERSONA no | Programa y base (CHECK) |
| No se ingresan productos ya vencidos; el vencimiento no puede ser anterior al ingreso | Programa y base (trigger y CHECK) |
| SALIDA lleva destinatario; ENTRADA no (antes era opcional) | Programa y base (trigger) |


# 5. ESTRUCTURA DEL PROYECTO

La estructura principal del proyecto es la siguiente:

```text
Albergue_Peluchin_Sistema/
│
├── app.py
├── conexion.py
├── seguridad.py
├── crear_admin.py
├── crear_base.py
├── completar_base.py
├── aplicar_restricciones.py
├── validaciones.py
├── calculo_alertas.py
├── lector_sql.py
├── cargar_datos.py
├── contabilidad.py
├── pantallas_contables.py
├── graficas.py
├── reporte_pdf.py
├── pdf_canvas.py
├── exportar.py
├── formato.py
├── ui_comun.py
├── utilidades.py
├── requirements.txt
├── README.md
├── BITACORA.md
├── Base_de_Datos/
│   ├── albergue_peluchin_inicial_corregida.sql
│   └── datos_prueba.sql
├── fuentes/            (letra de los PDF)
├── Reportes/           (se crea sola: reportes descargados)
└── imagenes/
    ├── logo_grande.png
    ├── logo_pequeno.png
    └── logo_mini.png
```

## 5.1. Descripción de los archivos

| Archivo | Descripción |
|---|---|
| app.py | Contiene la interfaz gráfica y las funcionalidades del sistema. |
| conexion.py | Establece la conexión con MariaDB. |
| seguridad.py | Gestiona la protección y verificación de contraseñas. |
| crear_admin.py | Permite crear el primer usuario administrador. |
| crear_base.py | Crea la base de datos desde cero (borra la anterior si existe). |
| completar_base.py | Agrega las tablas que falten sin borrar datos (solo con la estructura nueva). |
| aplicar_restricciones.py | Agrega las validaciones nuevas (nombres, teléfonos y fechas) a una base existente sin borrar datos. |
| calculo_alertas.py | Pantalla «Cálculo de las alertas»: resuelve paso a paso el modelo matemático (F = I + E − D, stock mínimo y vencimiento) con los datos de la base, con gráficas con escala y zonas de alerta. |
| cargar_datos.py | Carga los datos de prueba (`datos_prueba.sql`) en una base vacía. |
| contabilidad.py | Cálculos de la parte contable: gasto de cada mascota, ventas, ingresos, gastos y resultado. |
| pantallas_contables.py | Pantallas de la parte contable, del reporte del inventario y del resumen general. |
| graficas.py | Gráficas de barras, dona y líneas (las mismas en la pantalla y en el PDF). |
| reporte_pdf.py · pdf_canvas.py | Arman los reportes en PDF. |
| exportar.py | Crea los reportes en Excel (.xlsx) y CSV. |
| formato.py · ui_comun.py · utilidades.py | Formato de montos (Bs 1.234,56), botones y colores comunes, códigos automáticos y mensajes de error. |
| validaciones.py | Reglas de validación compartidas por el programa y los scripts (las mismas que tiene la base). |
| lector_sql.py | Lee el archivo .sql y lo separa en sentencias (entiende DELIMITER, necesario para los triggers). |
| requirements.txt | Contiene las dependencias necesarias para ejecutar el proyecto. |
| Base_de_Datos/ | Script de la base de datos y datos de prueba. |
| fuentes/ | Letra DejaVu Sans que usan los PDF. |
| imagenes/ | Contiene el logo del albergue que se muestra en la interfaz. |
| BITACORA.md | Registro del trabajo colaborativo del equipo. |

# 6. SOLUCIÓN DE PROBLEMAS

| Problema | Posible causa | Solución |
|---|---|---|
| `py` no se reconoce como comando | Python no se agregó al PATH al instalarlo. | Volver a ejecutar el instalador de Python, elegir **Modify** y marcar **Add Python to environment variables**. |
| `No module named 'mysql'` | Falta instalar las dependencias. | Ejecutar `py -m pip install -r requirements.txt`. |
| `No module named 'tkcalendar'`, `'reportlab'` u `'openpyxl'` | Faltan dependencias. | Ejecutar `py -m pip install -r requirements.txt`. |
| «Falta instalar una librería» al descargar un PDF o Excel | Faltan dependencias. | Ejecutar `py -m pip install -r requirements.txt`. |
| «No se pudo guardar: el archivo está abierto» | El PDF o Excel con ese nombre está abierto. | Cerrarlo o guardar con otro nombre. |
| El gasto de una mascota sale en 0 | Su especie no tiene costo diario. | Registrarlo en Parte contable › Costo diario por especie. |
| «No hay stock suficiente de ese accesorio» | Se quiere vender más de lo que hay. | Vender menos o actualizar el stock en Accesorios. |
| «No se pudo conectar a MySQL» o «Can't connect to MySQL server» | El túnel del servidor está cerrado, o cambiaron la dirección o el puerto. | Avisar al administrador del proyecto para que abra el túnel y pase los datos nuevos; actualizarlos en `conexion.py`. |
| «Access denied for user» | Usuario o contraseña de la base mal escritos en `conexion.py`. | Revisarlos con los datos que dio el administrador (mayúsculas y minúsculas cuentan). |
| «Usuario o contraseña incorrectos» al iniciar sesión | Datos mal escritos. | Usar `Prueba` y `Prueba2026*` (con P mayúscula y el asterisco al final). Si sigue fallando, avisar al administrador. |
| Error de sintaxis al ejecutar `py app.py` | Faltan comillas o una coma en `conexion.py`. | Comparar el archivo con el ejemplo del paso 3.5. |
| El enlace de phpMyAdmin no abre o muestra un error de Pinggy | El túnel de phpMyAdmin se cerró (dura 60 minutos). | Pedir al administrador el enlace nuevo. |
| phpMyAdmin dice «Acceso denegado» o «No se puede iniciar sesión en el servidor MySQL» | Usuario o contraseña de la base mal escritos. | Usar los mismos datos de `conexion.py`. |
| No aparece el logo | Falta la carpeta `imagenes`. | Verificar que `imagenes/` esté junto a `app.py` (descargar de nuevo el proyecto si falta). |
| Error al ejecutar la aplicación | La terminal está en otra carpeta. | Abrir la terminal dentro de la carpeta del proyecto (paso 3.3) y ejecutar `py app.py`. |

## 6.1. Comandos útiles

| Comando | Función |
|---|---|
| `py --version` | Consultar la versión de Python. |
| `py -m tkinter` | Comprobar Tkinter. |
| `py -m pip install -r requirements.txt` | Instalar las dependencias. |
| `py app.py` | Ejecutar el sistema. |

# 7. CONSIDERACIONES IMPORTANTES

| Elemento | Consideración |
|---|---|
| XAMPP | Debe estar iniciado antes de utilizar el sistema. |
| Apache | Se utiliza para acceder a phpMyAdmin. |
| MariaDB | Se inicia desde el módulo MySQL de XAMPP. |
| Python | Ejecuta la aplicación de escritorio. |
| Tkinter | Permite mostrar la interfaz gráfica. |
| phpMyAdmin | Permite administrar la base de datos. |
| crear_base.py | Borra los datos si la base ya existe. Usarlo con cuidado. |
| DBeaver | No se utiliza en este proyecto. |
| MySQL Server | No es necesario instalarlo por separado. |
| Base de datos local | Cada instalación local utiliza su propia base de datos, salvo que se configure un servidor compartido. |
| Servidor del proyecto | La base compartida está en el equipo del administrador; los datos de acceso (host, puerto, usuario y contraseña) se piden a él. |
| Credenciales | No se deben publicar contraseñas reales ni datos privados en GitHub. No subir `conexion.py` con los datos del servidor. |

# 8. CRÉDITOS

| Información | Detalle |
|---|---|
| Nombre del proyecto | Sistema de Inventario y Suministros del Albergue de Mascotas Peluchin |
| Identificación | F5.exe |
| Grupo | Grupo 3 |
| Lenguaje de programación | Python |
| Interfaz gráfica | Tkinter |
| Base de datos | MariaDB |
| Entorno local | XAMPP |
| Administración de base de datos | phpMyAdmin |
| Editor de código | Visual Studio Code |
| Control de versiones | Git y GitHub |

**Objetivo del proyecto:** Facilitar la administración y el control de los productos, donaciones y suministros destinados al cuidado de las mascotas del Albergue Peluchin.
