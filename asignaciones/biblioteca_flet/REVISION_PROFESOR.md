# Revisión de observaciones del profesor

Fecha de inicio: 4 de diciembre de 2026. Rama: `ChallengeGrupoE`.

## Ajustes posteriores a la entrega

El proyecto ya había sido entregado cuando se realizaron estos ajustes, según lo informado por Walter. La versión inicial se integró mediante el PR #13 el 29 de noviembre de 2026; la fecha de integración no sustituye la fecha de entrega académica, que no se especifica aquí.

Después de recibir la evaluación del profesor sobre el diagrama inicial se contrastaron sus observaciones con el proyecto ya implementado. Por eso este informe distingue validaciones que ya existían, correcciones del diagrama y nuevas funciones incorporadas en la revisión. No se presenta esta actualización como parte de la entrega inicial ni como una aprobación posterior del profesor.

## Objetivo y alcance

Contrastar las observaciones recibidas con el código y el diagrama de flujo, conservar lo que ya funciona e implementar los puntos pendientes. Los datos siguen en memoria durante la sesión. No se agrega base de datos.

## Inventario previo y cambio previsto

| ID | Observación del profesor | Diagrama antes de la revisión | Código antes de la revisión | Acción prevista |
|---|---|---|---|---|
| H01 | Validar que el cliente seleccionado exista. | Solo comprueba selección no vacía. | Resuelto en `Biblioteca.prestar()`: busca el cliente y rechaza si no existe. El selector ofrece clientes registrados. | Conservar la lógica, agregar pruebas explícitas y representar la decisión y el error en el diagrama. |
| H02 | Aplicar validación de existencia al libro si se escribe por ISBN. | No hay decisión explícita de existencia. | Resuelto en `Biblioteca.prestar()`: busca el libro y rechaza si no existe. La interfaz usa un selector. | Conservar el control defensivo, probarlo y representar la decisión en el diagrama. No agregar entrada libre de ISBN al préstamo. |
| H03 | Poder cancelar y volver al menú sin registrar. | Los errores obligan a volver al formulario. | Es posible navegar, pero no hay cancelación explícita ni limpieza de la operación. | Botón Cancelar en registros, préstamo y devolución: limpiar la operación en curso y regresar al menú sin mutar el modelo. Representar cancelación antes de confirmar y después de errores. |
| H04 | Mostrar confirmación después de registros y préstamo. | Faltan salidas explícitas de confirmación. | Ya hay mensajes de éxito en los registros y el préstamo; este último es genérico. | Conservar confirmaciones existentes y detallar libro y cliente en el préstamo. Agregar salidas de confirmación al diagrama. |
| H05 | Unificar el nombre del lector. | Mezcla Ingreso de usuarios con clientes. | La aplicación usa Clientes. | Utilizar Cliente para el lector y operador para quien maneja el sistema. Corregir rótulos del diagrama y documentación afectada. |
| H06 | ISBN de 10 o 13 dígitos, sugerencia opcional. | Solo valida campos obligatorios y unicidad. | Acepta cualquier texto no vacío. | Exigir exactamente 10 o 13 dígitos ASCII tras quitar espacios exteriores. No se agrega validación del dígito de control, no solicitada por el profesor. |
| H07 | Cédula/ID con formato válido, sugerencia opcional. | No define reglas de formato. | Acepta cualquier texto no vacío. | Regla confirmada por el usuario: ID libre, letras, números y guiones, sin espacios internos. No imponer un patrón nacional a todos los documentos. |
| H08 | Rechazar campos con solo espacios. | No lo expresa de forma inequívoca. | Resuelto: `_limpiar()` aplica `strip()` y los registros rechazan campos vacíos. | Conservarlo, ampliar pruebas y explicitarlo en el diagrama. |
| H09 | Fin al final o claramente identificado como cierre. | Fin aparece arriba, junto al menú. | Existe botón Salir y solicitud de cierre. | Mover el cierre y Fin a la parte inferior del diagrama; conservar el cierre de ventana. |
| H10 | Separar salidas y etiquetas del rombo principal. | Las tres secciones salen del mismo punto. | No aplica a los controles de navegación. | Enrutar cada alternativa con puertos y corredores separados, sin etiquetas amontonadas. |
| H11 | Contemplar devolución para volver a Disponible. | No está representada. | `Biblioteca.devolver()` existe y tiene una prueba; falta interfaz. | Integrar selección de préstamo activo, devolución, confirmación y refresco, dentro de Préstamos; conservar tres secciones principales. |

## Criterios de aceptación

1. Identificadores inexistentes no crean préstamos ni cambian estados o asociaciones.
2. Cancelar, incluso tras un error, no ejecuta la operación: limpia sus campos y retorna al menú. Los datos registrados previamente permanecen intactos.
3. Los éxitos muestran una confirmación; el préstamo identifica libro y cliente.
4. El lector se denomina Cliente en las tres secciones y en el diagrama.
5. El registro rechaza ISBN que no contengan 10 o 13 dígitos ASCII y Cédula/ID con caracteres distintos de letras, números o guiones, o con espacios internos. Los rechazos no mutan los datos. Se recortan espacios exteriores y se permiten letras y números Unicode en el ID, sin imponer una longitud nacional.
6. La devolución permite seleccionar únicamente préstamos activos, devuelve el libro a Disponible, elimina su asociación activa y refresca inventario, préstamos y selectores.
7. El diagrama sigue siendo una sola página conectada: existencia, cancelación, confirmaciones, devolución, salidas legibles y Fin inferior.
8. Las pruebas se ejecutan en segundo plano. No se controlará el escritorio ni se abrirán ventanas.

## Plan y evidencia

- [x] Inspeccionar la rama y contrastar observaciones con código y diagrama.
- [x] Implementar cancelación, menú, confirmación detallada y devolución.
- [x] Incorporar validación de ISBN y adaptar datos de prueba y demostración.
- [x] Confirmar e implementar el formato de Cédula/ID.
- [x] Actualizar el diagrama y verificar estructura, recorridos y vista previa local sin controlar el escritorio.
- [x] Ejecutar pruebas de regresión y casos nuevos: 39 aprobadas.

## Resultado y trazabilidad

| Hallazgos | Resultado implementado | Prueba o evidencia |
|---|---|---|
| H01, H02 | Se conservan las validaciones de existencia. La interfaz mantiene desplegables y el modelo rechaza identificadores inexistentes. El diagrama explicita las dos decisiones y sus errores. | `test_cliente_inexistente_no_presta_ni_cambia_estado`, `test_libro_inexistente_no_crea_asociacion` y prueba de controles con selecciones inexistentes. |
| H03 | Botones Cancelar en ambos registros, préstamo y devolución; limpieza de borradores, menú principal y conservación de datos. Las ramas de error ofrecen corregir o cancelar. | Pruebas de cancelación con registros, selección válida, errores y devolución activa. |
| H04 | Registros con confirmación explícita; préstamo con título y nombre del cliente; devolución con título y estado. | `test_registros_tienen_confirmacion_explicita`, `test_prestamo_confirma_libro_y_cliente` y prueba de devolución. |
| H05 | Cliente designa al lector; operador designa a quien maneja la aplicación. | Encabezado Ingreso de clientes y rombo principal del diagrama; tres secciones del código. |
| H06, H07, H08 | Formatos acordados y rechazo de espacios; sin validación inventada de autenticidad ni dígito de control. | Cinco pruebas parametrizadas de formatos y campos obligatorios, además de las pruebas originales de duplicados. |
| H09, H10 | Cerrar aplicación y Fin al pie; los accesos a Libros, Clientes y Préstamos salen de puertos distintos, con Salir por un corredor separado. | XML de una sola página, geometría y vista previa local inspeccionadas. |
| H11 | Devolución integrada dentro de Préstamos; elimina asociación activa, vuelve a Disponible y permite prestar nuevamente. | Casos de devolución exitosa, cancelada, inválida y sin préstamos activos. |

El modelo de Marta permanece como base. La revisión agrega las dos validaciones de formato al registro; las validaciones de existencia y la lógica de devolución ya estaban implementadas y se reutilizan.

## Criterio sobre identificaciones

El usuario eligió expresamente ID libre, no una validación exclusiva de cédulas panameñas. Se documenta el riesgo de regresiones al aplicar un patrón nacional a números de pasaporte de distintos emisores. La asignación del número de documento depende del emisor; la MRZ sí está normalizada. Fuente: [ICAO, Doc 9303, parte 4](https://www.icao.int/publications/documents/9303_p4_cons_en.pdf), apartado 4.2.2.2, campo Passport number. No se verificaron ni se atribuyen fallos a entidades bancarias.

## Diagrama revisado y límites de verificación

- [Original conservado como referencia](docs/diagrama-entrega-inicial.drawio).
- [Versión corregida](docs/diagrama-revision-profesor.drawio).
- Se mantiene un único diagrama conectado en una página; la devolución es una operación de la tercera sección.
- Se verifican identificadores, conectores, alcance de nodos, ramas, terminal, posiciones y rutas que no atraviesen formas ajenas. La vista previa se genera desde su geometría y textos, y se inspecciona por secciones sin abrir el escritorio.
- No se realizó una importación manual en diagrams.net. Las pruebas automatizadas utilizan controles Flet y una página simulada. Walter aportó posteriormente siete capturas de su uso real de la aplicación: se describen y conservan, sin edición, en [Evidencias de uso](docs/EVIDENCIAS_USO.md). Las capturas respaldan los recorridos visibles de registro, formato de ID, préstamo, devolución y nuevo préstamo; no se generalizan a los escenarios que no muestran.

## Publicación de la revisión

Walter autorizó crear el commit local y publicar el mismo commit en la rama remota `ChallengeGrupoE`, incluyendo código, pruebas, documentación, diagramas y capturas. La actualización es posterior a la entrega y a la recepción de observaciones del profesor. Publicar esta rama no integra automáticamente la revisión en `main`; no se incluye un nuevo merge en esta acción.
