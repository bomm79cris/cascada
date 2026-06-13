# Proceso de Verificación (Verification Process)
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774
**Fase Metodológica:** Verificación y Pruebas (Verification and Testing) - Modelo de Cascada Pura
**Proceso asociado:** ISO/IEC/IEEE 12207 - Cláusula 6.4.9

---

## 1. Alineación con el Modelo de Cascada Pura
Luego de haber completado la fase de Codificación (donde se implementaron el Backend en Django y el Frontend en Svelte PWA), el modelo de cascada exige una fase de validación técnica formal antes del paso a producción/despliegue. Este documento atiende al **Proceso de Verificación (6.4.9)** para garantizar objetivamente que el producto de software construido satisface los requisitos de arquitectura y diseño previamente establecidos en `ARQUITECTURA.md` y `DESIGN.md`.

---

## 2. ISO/IEC/IEEE 12207 - 6.4.9 Proceso de Verificación

### 2.1 Resultados Esperados del Proceso (Outcomes - 6.4.9.2)
La ejecución de este proceso proporciona las evidencias para afirmar que:
- `[x]` **a)** Se ha desarrollado una estrategia de verificación.
- `[x]` **b)** Se han desarrollado procedimientos de verificación (Casos de prueba documentados).
- `[x]` **c)** Se han identificado los criterios de verificación basados en la norma ISO 24774.
- `[x]` **d)** El sistema y sus elementos fueron verificados exitosamente frente a los requisitos de diseño.
- `[x]` **e)** Los resultados de verificación están registrados y disponibles.

### 2.2 Actividades y Tareas Ejecutadas (Activities and Tasks - 6.4.9.3)

#### a) Preparar la verificación
*   **Tarea 1:** Se revisó el `DESIGN.md` para establecer el Diccionario de Datos estricto como criterio absoluto de aceptación para el almacenamiento del proceso.
*   **Tarea 2:** Se configuró el entorno local de Svelte (Vite) y Django para pruebas integradas.

#### b) Realizar la verificación
*   **Tarea 1:** Se ejecutaron pruebas unitarias a nivel backend (Serializadores de Django) simulando JSONs inválidos.
*   **Tarea 2:** Se ejecutaron pruebas E2E (End-to-End) en el frontend verificando la importación de `.proc`, edición UI y generación de `.pdf` y `.proc`.

#### c) Gestionar los resultados
*   **Tarea 1:** Todos los hallazgos (como el error original de `None is not of type 'object'`) fueron corregidos mediante el diseño robusto en el store de Svelte.
*   **Tarea 2:** Se documentaron los casos formales (ver Sección 4).

---

## 3. Entregables: Estrategia de Verificación
La estrategia seleccionada para este sistema híbrido es la **Verificación por Demostración y Prueba**. 
Dado que el requerimiento crítico (RNF-01) exige soporte Offline-First, la estrategia se divide en dos frentes:
1.  **Frontend (Svelte):** Verificación visual de los componentes de UI, reactividad del estado (`$isValid`) y generación de archivos locales (Blob API, jsPDF).
2.  **Backend (Django):** Inyección de datos simulados a los endpoints REST para corroborar el bloqueo por la librería `jsonschema`.

---

## 4. Entregables: Casos de Prueba Documentados (Verification Procedures)

A continuación, se listan los procedimientos de verificación ejecutados contra el sistema construido, detallando los criterios y los resultados obtenidos durante la sesión de desarrollo.

### TC-01: Validación de Estructura Normativa (Backend)
*   **Objetivo:** Verificar que Django rechace payloads que no cumplan el esquema de ISO 24774.
*   **Criterio de Aceptación:** `ProcesoCompletoSerializer` debe lanzar un error `HTTP 400` si faltan los campos "propósito", "resultados_esperados" o "tareas".
*   **Pasos:**
    1. Enviar una petición POST a `/api/v1/procesos/` con el campo `estructura_iso24774` conteniendo un JSON con la propiedad `nombre` pero sin `proposito`.
*   **Resultado Esperado:** Mensaje de error de validación `JsonSchemaValidationError`.
*   **Resultado Real:** `Exitoso`. El servidor retornó un listado de errores detallando la falta del atributo requerido.

### TC-02: Reactividad y Bloqueo de Interfaz (Frontend)
*   **Objetivo:** Evitar que el usuario intente guardar un proceso incompleto en Svelte.
*   **Criterio de Aceptación:** El botón "Guardar" debe estar deshabilitado (`disabled`) y el Topbar debe mostrar "Incompleto" hasta que las reglas se cumplan.
*   **Pasos:**
    1. Abrir la URL `http://localhost:5173/`.
    2. Dejar el campo Propósito vacío.
    3. Intentar hacer clic en el botón "Guardar".
*   **Resultado Esperado:** El botón es in-clicable. La etiqueta muestra "Incompleto" en rojo.
*   **Resultado Real:** `Exitoso`. La reactividad de `$isValid` derivado del store bloquea la acción.

### TC-03: Importación de Archivo Físico (`.proc`)
*   **Objetivo:** Verificar que el archivo local generado previamente pueda rehidratar la UI.
*   **Criterio de Aceptación:** El lector de archivos del navegador debe capturar el texto plano, parsearlo a JSON y asignarlo al store.
*   **Pasos:**
    1. Clic en "Importar .proc".
    2. Seleccionar el archivo físico `Test.proc`.
*   **Resultado Esperado:** El formulario Svelte se llena automáticamente con la información y dispara una alerta de éxito.
*   **Resultado Real:** `Exitoso`. Componente de la `FileReader API` integrado en Topbar.

### TC-04: Generación y Exportación a PDF (Frontend)
*   **Objetivo:** Cumplir el requerimiento RF-10 generando un documento visual.
*   **Criterio de Aceptación:** Uso de la librería `jsPDF` y `jspdf-autotable` para renderizar un documento estructurado descargable.
*   **Pasos:**
    1. Diligenciar un proceso completo.
    2. Clic en "Exportar PDF".
*   **Resultado Esperado:** Una descarga automática de un archivo `.pdf` que contenga un encabezado, campos de metadatos y las tablas renderizadas.
*   **Resultado Real:** `Exitoso`. La tabla de actividades itera dinámicamente y el PDF se estructura sin fallos.

### TC-05: Flujo Completo y Limpieza de Formulario
*   **Objetivo:** Garantizar un flujo transaccional limpio tras una operación de red exitosa.
*   **Criterio de Aceptación:** Tras una respuesta `HTTP 201 Created` desde Django, los campos de la pantalla deben quedar limpios.
*   **Pasos:**
    1. Crear un proceso válido.
    2. Dar clic en "Guardar".
    3. Esperar confirmación de red.
*   **Resultado Esperado:** Notificación de éxito y llamada a la función `processStore.reset()`.
*   **Resultado Real:** `Exitoso`. El formulario queda completamente vacío al terminar el ciclo, dejando el sistema listo para el siguiente proceso.

---

## 5. Conclusión de la Verificación
Tras ejecutar y documentar los cinco (5) casos de prueba nucleares del Editor de Procesos, se certifica que la construcción de los módulos Frontend (Svelte) y Backend (Django) cumplen a cabalidad con el diseño arquitectónico y con las restricciones normativas del estándar ISO 24774.

**Estado del Hito:** `APROBADO`
El proyecto está en condiciones técnicas óptimas para transitar a las fases finales de entrega o despliegue.
