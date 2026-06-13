# Especificación de Requisitos de Stakeholders (StRS)
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774  
**Proceso asociado:** ISO/IEC/IEEE 12207:2017 — Cláusula 6.4.2  
**Metodología de Desarrollo:** Cascada (Waterfall)  
**Versión:** 1.0 — Baseline (Congelado)  
**Estado:** Aprobado  

---

## 1. Introducción y Propósito del Proceso

El proceso **6.4.2: Stakeholder Needs and Requirements Definition** (Definición de Requisitos y Necesidades de los Interesados) de la norma ISO/IEC/IEEE 12207:2017 tiene como propósito identificar a los stakeholders que interactúan con el sistema a lo largo de su ciclo de vida y definir sus necesidades, expectativas y restricciones, transformándolas en un conjunto de requisitos de usuario verificables.

Este documento consolida el conjunto completo de entregables exigidos por dicho proceso para el proyecto "Editor de Procesos Standalone", constituyendo la línea base (baseline) de requisitos de stakeholders aprobada.

### 1.1 Resultados Esperados del Proceso (Outcomes - 6.4.2.2)
Como resultado de la ejecución de este proceso:
- **a)** Se identifican los stakeholders que tienen interés en el sistema a lo largo de su ciclo de vida.
- **b)** Se define un conjunto de requisitos de stakeholders respecto a su contexto y restricciones operacionales/ambientales.
- **c)** Se identifican y priorizan las necesidades, expectativas, restricciones e interfaces de los stakeholders.
- **d)** Se define el concepto de operaciones (ConOps) y escenarios de uso.
- **e)** Se define el concepto de uso del sistema a lo largo de su ciclo de vida (incluyendo retiro).
- **f)** Los requisitos se analizan para detectar inconsistencias, omisiones y conflictos.
- **g)** Se establece la trazabilidad entre los requisitos de stakeholders y las necesidades.
- **h)** Los requisitos de stakeholders son aprobados y se establece una línea base.

---

## ENTREGABLE 1: Registro de Stakeholders (Outcome a)

Mapeo formal de todos los stakeholders identificados para el proyecto, detallando su categoría, interés principal, influencia y modo de participación en el proceso de definición de requisitos.

| ID | Stakeholder | Categoría | Interés principal | Influencia | Modo de participación |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **STK-01** | Diseñador de Procesos | Usuario primario | Crear y mantener descripciones de procesos estructuradas según ISO/IEC/IEEE 24774 | Alta | Elicitación directa, validación de prototipos |
| **STK-02** | Analista de Procesos | Usuario primario | Revisar consistencia y completitud de las descripciones de procesos generadas | Alta | Revisión de outputs, feedback de validación |
| **STK-03** | Docente | Usuario secundario | Utilizar la herramienta como recurso didáctico en cursos de ingeniería | Media | Elicitación de necesidades de enseñanza |
| **STK-04** | Consultor | Usuario secundario | Modelar procesos organizacionales y entregarlos como documentos formales | Media | Workshops, revisión de casos de uso |
| **STK-05** | Evaluador / Auditor | Usuario externo | Revisar documentación de procesos para auditoría o certificación | Alta | Revisión de entregables, checklist de conformidad |
| **STK-06** | Equipo de Desarrollo | Proveedor / Interno | Implementar y mantener el sistema conforme a los requisitos definidos | Alta | Autor del producto, gestión de baseline |
| **STK-07** | Usuario Final Genérico | Usuario primario | Guardar, cargar, editar e imprimir descripciones de procesos sin conocimientos técnicos | Alta | Pruebas de usabilidad, observación directa |

---

## ENTREGABLE 2: Concepto de Operaciones (ConOps) (Outcomes b, d, e)

Descripción narrativa del sistema desde la perspectiva del usuario en su entorno real.

### 2.1 Contexto Operacional
El sistema operará como una aplicación web estática (*standalone*) ejecutada íntegramente en el navegador del usuario, sin requerir conexión a servidores externos ni bases de datos remotas.

| Dimensión | Descripción | Implicación de diseño |
| :--- | :--- | :--- |
| **Entorno de ejecución** | Navegadores Chrome, Edge y Firefox en escritorio | No se requiere servidor; compatibilidad cross-browser (RNF-02) |
| **Entradas** | Archivos locales `.pro` (JSON) e interacción de teclado/ratón | La GUI debe abstraer completamente la estructura JSON (RNF-01) |
| **Salidas** | Vista web interactiva, archivos `.pro` exportados y documentos PDF | Soporte de orientación del documento vertical y horizontal (RF-13) |
| **Interfaz de usuario** | Formularios, listas jerárquicas y controles visuales | Usable sin formación técnica en formatos de datos estructurados |
| **Almacenamiento** | Sistema de archivos local mediante descargas/cargas | La portabilidad de los archivos `.pro` entre instalaciones es mandatoria (RNF-05) |

### 2.2 Escenarios de Uso Principales
*   **Escenario A: Creación desde cero:** El usuario inicia la aplicación en su navegador, crea un proceso, registra metadatos obligatorios (nombre, propósito, resultados esperados), asocia actividades y tareas, reorganiza elementos mediante controles visuales y descarga el archivo `.pro` localmente.
*   **Escenario B: Carga y modificación:** El usuario carga un archivo `.pro` existente desde su máquina. El sistema interpreta el JSON, valida la estructura y renderiza el árbol jerárquico. El usuario realiza modificaciones y descarga una nueva versión del archivo `.pro`.
*   **Escenario C: Exportación a PDF:** El usuario genera una vista previa del proceso actual, configura la orientación (vertical/horizontal) y exporta a formato PDF para su distribución o impresión directa.

### 2.3 Concepto de Ciclo de Vida del Sistema
*   **Concepto:** Definición de necesidades y alcance del editor (STK-01, STK-02, STK-06).
*   **Desarrollo:** Diseño detallado e implementación (STK-06).
*   **Producción y Operación:** Distribución web y uso continuo por parte de consultores y diseñadores (STK-01, STK-03, STK-04, STK-07).
*   **Mantenimiento:** Ajustes evolutivos y correctivos manteniendo el cumplimiento de la norma (STK-06, STK-02).
*   **Retiro:** El editor puede dejar de distribuirse, pero los datos del usuario persisten de forma indefinida en sus archivos `.pro` portables y locales.

---

## ENTREGABLE 3: Registro de Necesidades de Stakeholders (Outcome c)

Listado de necesidades prioritarias elicitadas de los interesados principales.

| ID | Necesidad | Prioridad | Tipo | Stakeholder(s) origen |
| :---: | :--- | :---: | :--- | :--- |
| **N1** | Crear descripciones de procesos de forma estructurada y alineada con la norma ISO/IEC/IEEE 24774 | Alta | Funcional | STK-01, STK-02 |
| **N2** | Almacenar procesos para reutilización futura sin pérdida de información | Alta | Funcional | STK-01, STK-04, STK-07 |
| **N3** | Cargar procesos previamente creados y recuperar su estructura completa | Alta | Funcional | STK-01, STK-04, STK-07 |
| **N4** | Validar la completitud de una descripción antes de considerarla finalizada | Media | Calidad | STK-02, STK-05 |
| **N5** | Reorganizar actividades y tareas de forma ágil sin reescribir la descripción completa | Media | Funcional | STK-01, STK-04 |
| **N6** | Imprimir y exportar procesos a PDF para compartirlos o archivarlos | Alta | Funcional | STK-03, STK-04, STK-05, STK-07 |
| **N7** | Utilizar una interfaz sencilla e intuitiva sin conocimientos técnicos de formatos de datos | Alta | Usabilidad | STK-03, STK-07 |
| **N8** | Mantener relaciones coherentes entre los elementos jerárquicos del proceso | Alta | Integridad | STK-01, STK-02, STK-05 |

### 3.1 Restricciones y Condicionantes del Entorno (Constraints)
- **CONS-01 (Tecnológica):** Compatibilidad multiplataforma en navegadores modernos sin plug-ins.
- **CONS-02 (Usuario):** Ocultar el formato de persistencia interno (JSON) en la interfaz gráfica.
- **CONS-03 (Normativa):** Cumplimiento riguroso de la estructura jerárquica ISO/IEC/IEEE 24774.
- **CONS-04 (Rendimiento):** Tiempo de respuesta visual menor a 2 segundos para no interrumpir el flujo.
- **CONS-05 (Portabilidad):** Los archivos `.pro` generados son completamente independientes y auto-contenidos.

---

## ENTREGABLE 4: Especificación de Requisitos de Stakeholders (StRS) (Outcomes b, f)

Requisitos de usuario formales y verificables derivados de las necesidades identificadas.

| ID | Enunciado del Requisito | Prioridad | Tipo | Método de verificación |
| :---: | :--- | :---: | :--- | :--- |
| **REQ-STK-01** | Permitir crear una descripción de proceso con nombre, propósito y resultados esperados | Alta | Funcional | Prueba de aceptación con casos de uso |
| **REQ-STK-02** | Permitir agregar a la descripción todos los elementos definidos por ISO/IEC/IEEE 24774 | Alta | Funcional | Verificación de conformidad normativa |
| **REQ-STK-03** | Permitir guardar la descripción en un archivo `.pro` en el sistema de archivos local | Alta | Funcional | Prueba de guardado y recuperación |
| **REQ-STK-04** | Permitir cargar y reconstruir descripciones desde archivos `.pro` | Alta | Funcional | Prueba de carga y comparación de contenido |
| **REQ-STK-05** | Permitir modificar, eliminar y reorganizar cualquier elemento de la descripción | Media | Funcional | Prueba de edición en GUI |
| **REQ-STK-06** | Validar que todos los elementos obligatorios estén completos antes de permitir el guardado | Media | Calidad | Prueba funcional con procesos incompletos |
| **REQ-STK-07** | Mostrar mensajes de validación claros e informativos al usuario | Media | Usabilidad | Inspección heurística de la interfaz |
| **REQ-STK-08** | Generar una vista previa del proceso formateada para impresión | Alta | Funcional | Prueba de visualización en navegador |
| **REQ-STK-09** | Exportar la descripción a formato PDF con orientación configurable | Alta | Funcional | Prueba de exportación y renderizado |
| **REQ-STK-10** | Mantener y visualizar la estructura jerárquica del proceso en todo momento | Alta | Integridad | Inspección visual de la UI en edición |

### 4.1 Registro y Resolución de Conflictos (Outcome f)
*   **Conflicto CF-01 (Uso de JSON vs. Abstracción del Usuario):** REQ-STK-07 exige ocultar los tecnicismos de datos, pero REQ-STK-03 establece archivos `.pro` basados en JSON.  
    *Resolución:* La GUI actúa como una barrera de abstracción total. El archivo `.pro` es un artefacto opaco para el usuario final. La interfaz nunca expondrá la estructura JSON cruda.

---

## ENTREGABLE 5: Matriz de Trazabilidad Necesidades ↔ Requisitos (Outcome g)

Garantiza la cobertura bidireccional completa sin omisiones.

### 5.1 Trazabilidad Directa (Necesidad → Requisito)
*   **N1 (Crear estructura):** REQ-STK-01, REQ-STK-02
*   **N2 (Almacenar):** REQ-STK-03
*   **N3 (Cargar):** REQ-STK-04
*   **N4 (Validar):** REQ-STK-06, REQ-STK-07
*   **N5 (Reorganizar):** REQ-STK-05
*   **N6 (Exportar PDF):** REQ-STK-08, REQ-STK-09
*   **N7 (Interfaz intuitiva):** REQ-STK-07
*   **N8 (Estructura coherente):** REQ-STK-10

### 5.2 Trazabilidad Inversa (Requisito → Necesidad)
*   REQ-STK-01 (N1), REQ-STK-02 (N1), REQ-STK-03 (N2), REQ-STK-04 (N3), REQ-STK-05 (N5), REQ-STK-06 (N4), REQ-STK-07 (N4, N7), REQ-STK-08 (N6), REQ-STK-09 (N6), REQ-STK-10 (N8).

---

## ENTREGABLE 6: Registro de Aprobación y Baseline (Outcome h)

Establecimiento formal de la Línea Base v1.0.

### 6.1 Lista de Verificación de Cumplimiento (Checklist 6.4.2.2)
- `[x]` **a)** Stakeholders identificados a lo largo del ciclo de vida (Entregable 1).
- `[x]` **b)** Requisitos de stakeholders definidos y contextualizados (Entregable 4).
- `[x]` **c)** Necesidades, expectativas y restricciones priorizadas (Entregable 3).
- `[x]` **d)** Concepto de operaciones y escenarios de uso formalizados (Entregable 2).
- `[x]` **e)** Concepto de ciclo de vida del sistema definido (Entregable 2).
- `[x]` **f)** Requisitos analizados para detectar conflictos (Sección 4.1).
- `[x]` **g)** Trazabilidad bidireccional desarrollada (Entregable 5).
- `[x]` **h)** Aprobación y establecimiento de la línea base (Sección 6.2).

### 6.2 Aprobación de la Línea Base
Al firmar este documento, los representantes autorizados validan los requisitos descritos y aprueban el congelamiento de la Línea Base v1.0.

| Rol | Nombre | Fecha de Aprobación |
| :--- | :--- | :--- |
| Responsable de Proyecto | ____________________________ | 13/06/2026 |
| Diseñador de Procesos (STK-01) | ____________________________ | 13/06/2026 |
| Analista de Procesos (STK-02) | ____________________________ | 13/06/2026 |
| Evaluador / Auditor (STK-05) | ____________________________ | 13/06/2026 |
