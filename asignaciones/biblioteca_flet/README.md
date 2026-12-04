# Sistema de Control de Biblioteca con Flet

Proyecto final de Programación de Computadoras III.

**Estudiantes:** Marta Lorenzo y Walter Nuñez.

Aplicación de escritorio para registrar libros y clientes y gestionar préstamos. Los datos se conservan únicamente durante la sesión: al cerrar el proceso y abrir una nueva ejecución, las listas comienzan vacías.

## Revisión posterior a la entrega

El proyecto ya había sido entregado antes de realizar esta actualización, según lo informado por Walter. La implementación inicial se integró en `main` mediante el [PR #13](https://github.com/wnunezc/modulo3-repositorio-colaborativo-python/pull/13) el 29 de noviembre de 2026. Posteriormente, tras recibir la evaluación del profesor del diagrama de flujo inicial, se aplicaron ajustes en `ChallengeGrupoE`.

La revisión incorpora cancelación, mensajes detallados, formatos de registro y controles de devolución; conserva y prueba las validaciones que ya existían y corrige la representación del diagrama. La fecha de integración en Git no se presenta como fecha de entrega académica ni se atribuye al profesor una aprobación de estos cambios posteriores.

- [Once hallazgos, contraste y soluciones](REVISION_PROFESOR.md).
- [Siete capturas y evidencia de uso](docs/EVIDENCIAS_USO.md).
- [Diagrama revisado para diagrams.net](docs/diagrama-revision-profesor.drawio).
- [Diagrama inicial de referencia](docs/diagrama-entrega-inicial.drawio).

## Requisitos

- Windows y Python 3.10 o superior. Desarrollo y pruebas realizados con Python 3.13.
- Flet 1.1.4 con el componente de escritorio, declarado en `requirements.txt`.
- Acceso a Internet para instalar las dependencias y descargar el cliente de escritorio de Flet en el primer arranque. No hay autenticación ni servicios de base de datos en esta aplicación.

## Instalación y ejecución en PowerShell

Desde la raíz del repositorio:

```powershell
Set-Location .\asignaciones\biblioteca_flet
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Para ejecuciones posteriores, desde la misma carpeta:

```powershell
.\.venv\Scripts\python.exe main.py
```

No es necesario activar el entorno virtual ni cambiar la política de ejecución de PowerShell. El `main.py` de la raíz del repositorio corresponde a ejercicios anteriores y no inicia esta biblioteca.

## Uso

Al iniciar se muestra el menú principal. Desde la navegación se abren las tres secciones:

1. **Libros:** consultar el inventario y registrar un libro con Título, Autor e ISBN. Los tres campos son obligatorios; el ISBN debe ser único y contener exactamente 10 o 13 dígitos ASCII, sin espacios internos ni guiones. El libro se crea con estado **Disponible**.
2. **Clientes:** consultar los clientes registrados y agregar un cliente con Nombre, Apellido y Cédula/ID. Los tres campos son obligatorios; la identificación debe ser única y admitir únicamente letras, números y guiones, sin espacios internos. No se impone un patrón nacional.
3. **Préstamos:** seleccionar un libro disponible y un cliente existente y pulsar **Confirmar préstamo**. El modelo vuelve a comprobar la existencia de ambos y la disponibilidad del libro. La confirmación identifica el libro y el cliente; el inventario, los préstamos activos y los selectores se actualizan.
4. **Devolución, dentro de Préstamos:** seleccionar un préstamo activo y pulsar **Confirmar devolución**. El libro vuelve a **Disponible**, se elimina su asociación activa y se refrescan las listas. Se puede volver a prestar.
5. **Cancelar:** los formularios y las operaciones de préstamo y devolución permiten limpiar su borrador y regresar al menú principal, incluso después de un error. No se registra la operación cancelada ni se eliminan los datos existentes.
6. **Salir:** cerrar la ventana de la aplicación. También se puede usar el cierre habitual de Windows.

La navegación conserva los datos dentro de la misma ejecución. Las listas se muestran sin necesidad de registrar nuevos elementos. Los registros y préstamos refrescan los controles de Flet mediante `page.update()`.

Los campos vacíos, identificadores duplicados y selecciones inválidas producen mensajes de validación. Ante un registro rechazado se conserva el contenido del formulario para corregirlo. El préstamo se habilita cuando hay selecciones válidas y vuelve a comprobarse en el modelo al confirmar.

Los espacios exteriores se recortan; un campo compuesto solo por espacios se rechaza. El ISBN se verifica por longitud y caracteres, sin cálculo de dígito de control: esa comprobación adicional no fue solicitada. La Cédula/ID admite caracteres alfanuméricos Unicode y guiones; se conserva su escritura y no se comprueba autenticidad documental. Ejemplos ficticios para demostrar el formato: ISBN `1234567890` y `1234567890123`, ID `DEMO-CLIENTE-01`.

### Identificaciones y pasaportes

La regla de ID libre fue confirmada para esta revisión. No se usa una expresión de cédula nacional para rechazar automáticamente todos los demás documentos. El número de pasaporte lo asigna el Estado u organismo emisor; esto debe distinguirse de la zona de lectura mecánica (MRZ), que sí tiene especificaciones internacionales en [ICAO, Doc 9303, parte 4](https://www.icao.int/publications/documents/9303_p4_cons_en.pdf).

Imponer el patrón de un país a identificaciones de otros emisores puede producir rechazos y regresiones de compatibilidad. Se registra ese riesgo de diseño, sin afirmar ni haber auditado incidentes de bancos concretos. La regla de esta aplicación es un filtro de entrada acordado, no una validación universal de pasaportes ni un servicio de verificación de identidad.

## Organización y responsabilidades

| Archivo | Responsabilidad |
|---|---|
| `modelos.py` | Clases `Libro`, `Cliente`, `Prestamo` y `Biblioteca`; datos y validaciones de negocio aportados por Marta. |
| `interfaz.py` | Formularios, listas, selección de préstamos, navegación y coordinación con el modelo. |
| `main.py` | Configuración de la ventana e inicio de Flet. |
| `test_modelos.py` | Diez pruebas originales de la lógica. |
| `test_interfaz.py` | Pruebas de integración entre controles de Flet y modelos, con una página de prueba. |
| `test_observaciones.py` | Regresión de existencia, formatos, cancelación, confirmaciones y devolución. |
| `REVISION_PROFESOR.md` | Inventario de observaciones, contraste previo, cambios y evidencia de verificación. |
| `requirements.txt` | Versión de Flet utilizada y componente de escritorio. |

La interfaz compone tres vistas y recibe una única instancia de `Biblioteca`. `VistaRegistro` comparte el comportamiento de los dos formularios mediante operaciones inyectadas; `VistaPrestamos` concentra la selección y confirmación de préstamos. `AplicacionBiblioteca` coordina navegación, mensajes y refresco. El dominio no importa Flet y la interfaz utiliza sus métodos en vez de duplicar sus validaciones.

## Pruebas

Desde `asignaciones/biblioteca_flet/`:

```powershell
.\.venv\Scripts\python.exe -B -m unittest -v
.\.venv\Scripts\python.exe -m pip check
```

Las pruebas no abren ventanas. Cubren registros, campos obligatorios, duplicados, listas iniciales, selectores, préstamo, selecciones incompletas u obsoletas, actualización del inventario, navegación, aislamiento entre ejecuciones y solicitud de cierre. La salida se prueba con una ventana simulada; estas pruebas no sustituyen una revisión visual completa.

### Verificación disponible

- La suite actual contiene 39 pruebas aprobadas: las diez originales del modelo, doce de integración y diecisiete de la revisión del profesor. Los casos originales se conservaron y sus ISBN de prueba se adaptaron al nuevo formato.
- En Windows se verificó el arranque real, la presentación inicial y el mensaje de rechazo de un registro vacío.
- Walter aportó siete capturas de pruebas manuales posteriores a la evaluación del diagrama. Se observa registro de libros y clientes, rechazo de ID con un espacio interno, préstamos activos, devolución y nuevo préstamo del libro devuelto. [Evidencias de uso](docs/EVIDENCIAS_USO.md) detalla lo visible y sus límites; no se presume que las capturas demuestren todos los casos negativos o el cierre de ventana.

## Alcance

- Tres secciones principales, datos en memoria y comportamiento reactivo, conforme al challenge.
- No se utiliza MySQL, SQLite, JSON ni persistencia entre ejecuciones.
- La devolución es opcional en el enunciado original y se incorporó a la interfaz por autorización para aplicar las sugerencias del profesor. Se reutiliza `Biblioteca.devolver()`, aportado por Marta.
- El diseño se adapta en una o dos columnas al ancho disponible; la ventana tiene un mínimo de 760 × 600 y permite desplazamiento vertical.

## Referencias técnicas

- [Controles de Flet](https://flet.dev/docs/controls/).
- [Dropdown y selección de registros](https://flet.dev/docs/controls/dropdown/).
- [Column y organización vertical](https://flet.dev/docs/controls/column/).
- [Paquete oficial de Flet](https://pypi.org/project/flet/1.1.4/).
