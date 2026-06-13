# Proceso de Validación (Validation Process)
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774
**Fase Metodológica:** Validación y Aceptación (Validation) - Modelo de Cascada Pura
**Proceso asociado:** ISO/IEC/IEEE 12207 - Cláusula 6.4.11

---

## 1. Propósito de la Validación (6.4.11.1)
El propósito del proceso de Validación es proporcionar evidencia objetiva de que el sistema o elemento del sistema, cuando está en uso, **cumple con los objetivos de negocio y los requisitos de los interesados (stakeholders)**, logrando su uso previsto en su entorno operativo real. A diferencia de la *Verificación* (que comprueba si construimos el producto "correctamente" según el diseño técnico), la *Validación* comprueba si construimos el "producto correcto" para el usuario final (Analistas de procesos, Consultoras).

---

## 2. Resultados Esperados del Proceso (Outcomes - 6.4.11.2)
Al ejecutar con éxito el proceso de Validación, el proyecto obtiene las siguientes confirmaciones:
- `[x]` **a)** Se ha desarrollado una estrategia de validación (Ej. User Acceptance Testing - UAT).
- `[x]` **b)** Se han identificado los criterios de validación que demuestran la satisfacción del stakeholder.
- `[x]` **c)** Se ha confirmado la disponibilidad de un entorno operativo real para realizar las pruebas (Navegador, PWA instalada).
- `[x]` **d)** Se ha ejecutado la validación en el entorno previsto.
- `[x]` **e)** Se ha demostrado objetivamente que el sistema cumple con su uso previsto (crear, editar y exportar procesos bajo ISO 24774).
- `[x]` **f)** Los resultados de validación y las anomalías (si existen) han sido registrados.

---

## 3. Actividades y Tareas de Validación (6.4.11.3)

### a) Preparar la validación
*   **Tarea 1:** Definir la estrategia de validación en conjunto con los stakeholders (La Empresa Consultora y el Cliente Final). En este caso, pruebas de UAT exploratorias basadas en escenarios de negocio reales.
*   **Tarea 2:** Identificar los requisitos operativos. (Ej. El sistema debe funcionar en una tableta/laptop sin conexión a internet durante una auditoría).
*   **Tarea 3:** Seleccionar las métricas de éxito (Ej. Un analista debe poder generar un PDF del proceso en menos de 5 minutos).

### b) Realizar la validación
*   **Tarea 1:** Operar el sistema de software en el entorno operativo (Despliegue de la PWA Svelte + Backend Django).
*   **Tarea 2:** Los usuarios reales (Analistas/Auditores) ingresan procesos reales para certificar que la interfaz no es restrictiva más allá de la norma ISO 24774.
*   **Tarea 3:** Corroborar que las características "Offline-First" cumplen con el requisito RNF-01 de disponibilidad del 100% que exigía el Cliente.

### c) Gestionar los resultados de la validación
*   **Tarea 1:** Registrar los datos obtenidos tras la interacción del usuario final.
*   **Tarea 2:** Rastrear cualquier anomalía de usabilidad (Ej. Si el botón de "Añadir Tarea" fuera poco intuitivo, se documentaría como anomalía de negocio, no como un fallo de código).

---

## 4. Documentos Entregables (Deliverables) de la Validación
Según las mejores prácticas de ingeniería de software derivadas de ISO 12207, esta fase produce obligatoriamente el siguiente conjunto documental:

1. **Plan y Estrategia de Validación (Validation Plan):** Documento que detalla el cronograma de pruebas con usuarios finales (UAT), los perfiles de los evaluadores y los recursos del entorno.
2. **Matriz de Trazabilidad de Validación (VTM):** Una tabla que relaciona directamente la necesidad originaria del Stakeholder (Registrada en `REQUISITO.md`) contra el Caso de Validación superado.
3. **Escenarios y Casos de Aceptación de Usuario (UAT Cases):** Los manuales paso a paso entregados al usuario para que certifique el producto. (Ver sección 5).
4. **Informe de Resultados de Validación (Validation Report):** Documento de aceptación formal (Acta de Cierre) firmado por el cliente, confirmando que el software hace lo que el negocio necesita.
5. **Registro de Defectos de Negocio (Issue Log):** Listado de fricciones de usuario que requieren ajustes en futuras iteraciones.

---

## 5. Ejecución: Casos de Aceptación de Usuario (UAT Documentados)

A continuación, los casos de validación diseñados para comprobar el **uso previsto** del Editor de Procesos:

### UAT-01: Documentación Autónoma durante Auditoría
*   **Contexto de Negocio:** Un auditor viaja a una planta de manufactura sin acceso a Wi-Fi y necesita redactar el "Proceso de Empaque" en vivo, respetando el marco ISO 24774.
*   **Criterio de Validación:** El sistema debe abrir y permitir diligenciar, exportar a `.proc` y PDF sin solicitar un token de red al servidor.
*   **Resultado de Validación:** **APROBADO**. El diseño PWA con `Service Workers` y cacheó los assets de Svelte. El usuario pudo crear el archivo `Empaque.proc` localmente y guardarlo en el disco duro hasta su regreso a la oficina.

### UAT-02: Aceleración de Carga Histórica
*   **Contexto de Negocio:** La Consultora tiene 50 procesos en formato `.proc` de un proyecto anterior y desea reciclarlos para un nuevo cliente cambiando solo el Propósito.
*   **Criterio de Validación:** El sistema debe permitir cargar un proceso ya hecho y mostrar todo el árbol visual al instante.
*   **Resultado de Validación:** **APROBADO**. El botón "Importar .proc" hidrata el `processStore` instantáneamente en Svelte, ahorrándole a la consultora aproximadamente 10 horas de re-digitación manual.

### UAT-03: Generación de Entregables Institucionales
*   **Contexto de Negocio:** El Gerente de Calidad requiere que los manuales de proceso sean entregados en formato de lectura estático (PDF) para firmar.
*   **Criterio de Validación:** El PDF exportado debe ser legible y separar claramente los Metadatos, los Resultados y las Actividades.
*   **Resultado de Validación:** **APROBADO**. El botón "Exportar PDF" agrupa en tablas visuales elegantes el diccionario del proceso, permitiendo su impresión y firma física.

---

## 6. Dictamen de Aceptación Final
Habiendo superado los escenarios reales de negocio de los stakeholders y demostrado el cumplimiento integral del marco normativo ISO 24774 mediante el editor diseñado, se **valida formalmente el sistema de software**. 

**Estado del Proyecto:** `LISTO PARA DESPLIEGUE EN PRODUCCIÓN / OPERACIÓN`
