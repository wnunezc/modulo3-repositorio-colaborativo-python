# Evidencias de uso posteriores a la evaluación del diagrama

**Proyecto:** Sistema de Control de Biblioteca con Flet.

**Integrantes:** Marta Lorenzo y Walter Nuñez.

**Revisión documentada:** 4 de diciembre de 2026.

## Contexto de esta actualización

El proyecto ya había sido entregado antes de realizar estos ajustes, según lo informado por Walter. La implementación inicial se integró en `main` mediante el [PR #13](https://github.com/wnunezc/modulo3-repositorio-colaborativo-python/pull/13) el 29 de noviembre de 2026. Esa fecha corresponde a la integración en Git y no se presenta como fecha de entrega académica.

Posteriormente se recibieron las observaciones del profesor sobre el diagrama de flujo inicial. Esta revisión incorpora correcciones y ampliaciones derivadas de esa evaluación; no se presenta como parte de la entrega inicial ni como una nueva aprobación del profesor.

El [informe de revisión](../REVISION_PROFESOR.md) enumera los once hallazgos, distingue qué ya estaba resuelto en el código y describe los cambios y pruebas de cada punto.

## Procedencia y alcance

Las siete capturas fueron proporcionadas por Walter después de sus pruebas manuales. Se conservan sus archivos PNG sin edición, con nombres descriptivos. [SHA256SUMS.txt](SHA256SUMS.txt) permite verificar la integridad de las capturas y los dos diagramas conservados en esta carpeta.

Los diagramas XML se conservan con finales de línea LF para que sus sumas de comprobación sean reproducibles al descargar el repositorio. Esta normalización no altera las formas, textos ni conexiones.

Los nombres e identificadores corresponden a los datos de demostración utilizados en las pruebas. Los ISBN comprueban el formato de 10 o 13 dígitos; no se presentan como números bibliográficos auténticos.

Las capturas evidencian estados visibles de la aplicación. No registran cada clic, el estado interno completo ni todos los casos negativos. Se complementan con las 39 pruebas automatizadas de modelos e integración de controles.

## E01. Registro e inventario de libros

Se observa la confirmación de registro y un inventario con tres libros, sus autores e ISBN y estado **Disponible**. El formulario está limpio y el botón Cancelar es visible.

Demuestra la presentación del inventario y del mensaje de éxito. La mera presencia del botón Cancelar no demuestra su ejecución; ese comportamiento tiene pruebas automatizadas.

![Registro e inventario de tres libros disponibles](evidencias/01-libros-registrados.png)

## E02. Rechazo de una identificación con espacio interno

El formulario contiene `PAS-ABC 123` y muestra el mensaje que admite únicamente letras, números y guiones, sin espacios internos. La lista presenta dos clientes, mientras el formulario conserva los datos para corregirlos.

Esta captura respalda visualmente la validación de formato y la conservación del borrador rechazado.

![Identificación con espacio interno rechazada](evidencias/02-id-con-espacio-rechazado.png)

## E03. Registro del cliente después de corregir el formato

Se observa **Cliente registrado correctamente**, el formulario limpio y tres clientes en la lista. La identificación del tercer registro aparece como `PAS-ABC123`, sin el espacio de la captura anterior.

La secuencia proporcionada muestra el rechazo del formato anterior y la aceptación del identificador corregido, sin imponer una estructura nacional de cédula.

![Tres clientes registrados y confirmación de éxito](evidencias/03-clientes-registrados.png)

## E04. Préstamos activos y agotamiento de disponibles

Se muestra la confirmación **Préstamo realizado: Libro de prueba C → Marta Ensayo**, junto con los tres préstamos activos y sus asociaciones libro–cliente. La aplicación informa que no hay libros disponibles; el selector de libros y la confirmación del préstamo aparecen deshabilitados.

Esto respalda la confirmación detallada, la visualización de asociaciones y el estado de los controles cuando los tres libros ya están prestados.

![Tres préstamos activos y ausencia de libros disponibles](evidencias/04-prestamos-activos.png)

## E05. Selección para devolución

El panel **Devolver libro** muestra un préstamo seleccionado y los controles **Confirmar devolución** y **Cancelar**. El texto de la opción aparece parcialmente truncado por el ancho del selector; la asociación completa del libro C se observa en E04.

La imagen documenta la disponibilidad de los controles y la selección previa a confirmar. Por sí sola no demuestra que se haya efectuado la devolución.

![Préstamo seleccionado en el panel de devolución](evidencias/05-seleccion-devolucion.png)

## E06. Confirmación de devolución

Se observa el mensaje **Devolución realizada: Libro de prueba C. El libro está Disponible**.

Es evidencia del mensaje de éxito presentado. La captura es un recorte del aviso; no contiene el inventario ni permite por sí sola comprobar todos los cambios de estado. La siguiente captura y las pruebas automatizadas complementan esa comprobación.

![Confirmación visible de la devolución del libro C](evidencias/06-devolucion-confirmada.png)

## E07. Nuevo préstamo del libro devuelto

Se observa **Préstamo realizado: Libro de prueba C → Ana Ejemplo**. La lista conserva los préstamos A y B y muestra el libro C asociado ahora con Ana Ejemplo, en lugar de Marta Ensayo, como aparecía en E04.

Dentro de la secuencia suministrada, esto respalda la reutilización del libro tras devolverlo y la actualización de su asociación activa. Los tres libros vuelven a estar prestados y no quedan disponibles.

![Nuevo préstamo del libro C a Ana Ejemplo](evidencias/07-nuevo-prestamo-tras-devolucion.png)

## Relación con los hallazgos del profesor

| Hallazgos | Evidencia visual disponible | Comprobación complementaria |
|---|---|---|
| H01 y H02: existencia del cliente y del libro | E04 y E07 muestran asociaciones con registros existentes; no hay captura de una selección inexistente. | Pruebas negativas de modelo y controles con identificadores inexistentes, sin mutaciones. |
| H03: cancelación | E01, E02, E03, E04, E05 y E07 muestran Cancelar; no hay captura del menú después de cancelar. | Pruebas de limpieza, retorno al menú y conservación de registros. |
| H04: confirmaciones | E01, E03, E04, E06 y E07 muestran mensajes de éxito. | Pruebas de confirmación de registros, préstamo y devolución. |
| H05: terminología | Las capturas utilizan Clientes y Préstamos, sin denominar usuario al lector. | Rótulos del código y del diagrama revisado. |
| H06: formato de ISBN | E01 contiene ejemplos de 10 y 13 dígitos; no hay captura de rechazo de ISBN inválido. | Pruebas parametrizadas de longitudes y caracteres inválidos. |
| H07: formato de Cédula/ID | E02 y E03 muestran rechazo y posterior aceptación al quitar un espacio interno. | Pruebas de formatos libres y caracteres no admitidos. |
| H08: campos con solo espacios | No hay captura específica de este caso. | Prueba parametrizada de los seis campos obligatorios. |
| H09 y H10: Fin y salidas del rombo | Corresponden al diagrama, no a estas capturas de la aplicación. | Diagrama revisado y comprobaciones estructurales y de geometría. |
| H11: devolución | E05, E06 y E07 muestran selección, confirmación y nuevo préstamo del libro. | Pruebas de estado Disponible, eliminación de asociación activa, selectores y nuevo préstamo. |

## Diagramas conservados

- [Diagrama de la entrega inicial](diagrama-entrega-inicial.drawio): referencia anterior a los ajustes del profesor.
- [Diagrama revisado](diagrama-revision-profesor.drawio): una página conectada con existencia, cancelación, confirmaciones, formatos, devolución, salidas separadas y Fin inferior.

## Límites pendientes

Las capturas no demuestran por sí solas todos los escenarios de cancelación, entradas inexistentes, duplicados, campos vacíos, cierre de ventana o adaptación a otros tamaños. Tampoco constituyen una importación manual del diagrama en diagrams.net. No se afirma que esos recorridos hayan sido capturados; su estado de verificación se distingue del de las pruebas automatizadas.
