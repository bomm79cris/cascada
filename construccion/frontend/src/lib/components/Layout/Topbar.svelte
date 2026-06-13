<script>
  import { isValid, processStore } from '../../stores/processStore.js';
  import jsPDF from 'jspdf';
  import autoTable from 'jspdf-autotable';

  let fileInput;

  async function handleSave() {
    if (!$isValid) {
      alert("El proceso está incompleto. Por favor llena todos los campos obligatorios (Nombre, Propósito y Resultados).");
      return;
    }

    const payload = {
      nombre_proceso: $processStore.nombre,
      cliente: 1, // Hardcoded for this demo
      estructura_iso24774: $processStore
    };

    try {
      const response = await fetch('http://localhost:8000/api/v1/procesos/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      if (response.ok) {
        alert("¡Proceso guardado exitosamente en Django!");
        processStore.reset(); // LIMPIAR FORMULARIO AL GUARDAR
      } else {
        const errorData = await response.json();
        alert("Error de validación del servidor:\n" + JSON.stringify(errorData));
      }
    } catch (e) {
      alert("Error de conexión. Guardado en modo offline-first (simulado).");
      console.error(e);
      // En modo offline real, guardaríamos en IndexedDB aquí.
      processStore.reset(); // Limpiar también para el flujo simulado
    }
  }

  // Leer archivo .proc/.json
  function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const jsonData = JSON.parse(e.target.result);
        processStore.set(jsonData);
        alert("¡Archivo importado con éxito!");
      } catch (err) {
        alert("El archivo no es un JSON válido.");
      }
      // Limpiar input
      event.target.value = null;
    };
    reader.readAsText(file);
  }

  // Generar PDF usando jsPDF
  function generatePDF() {
    const doc = new jsPDF();
    const store = $processStore;

    // Título
    doc.setFontSize(18);
    doc.setTextColor(59, 130, 246); // primary color
    doc.text("Documento de Proceso: ISO/IEC/IEEE 24774", 14, 20);

    // Metadatos
    doc.setFontSize(12);
    doc.setTextColor(0, 0, 0);
    doc.text(`Nombre del Proceso: ${store.nombre || 'N/A'}`, 14, 30);
    doc.text(`Autor: ${store.autor || 'N/A'}`, 14, 38);
    
    doc.setFontSize(11);
    doc.text("Propósito:", 14, 48);
    doc.setFontSize(10);
    doc.setTextColor(80, 80, 80);
    const splitProps = doc.splitTextToSize(store.proposito || 'N/A', 180);
    doc.text(splitProps, 14, 54);

    let currentY = 54 + (splitProps.length * 5) + 10;

    // Resultados Esperados
    doc.setFontSize(11);
    doc.setTextColor(0, 0, 0);
    doc.text("Resultados Esperados:", 14, currentY);
    currentY += 6;

    const resData = store.resultados_esperados
      .filter(r => r.trim() !== '')
      .map((r, i) => [`${i + 1}`, r]);

    autoTable(doc, {
      startY: currentY,
      head: [['#', 'Resultado']],
      body: resData,
      theme: 'grid',
      headStyles: { fillColor: [51, 65, 85] }
    });

    currentY = doc.lastAutoTable.finalY + 15;

    // Actividades y Tareas
    doc.setFontSize(11);
    doc.setTextColor(0, 0, 0);
    doc.text("Desglose de Actividades y Tareas:", 14, currentY);
    currentY += 6;

    const actData = [];
    store.actividades.forEach(act => {
      actData.push([{ content: act.nombre_actividad, colSpan: 2, styles: { fontStyle: 'bold', fillColor: [240, 240, 240] } }]);
      act.tareas.forEach((tarea, i) => {
        if(tarea.trim() !== '') {
          actData.push([`  ${i + 1}.`, tarea]);
        }
      });
    });

    if (actData.length > 0) {
      autoTable(doc, {
        startY: currentY,
        body: actData,
        theme: 'grid',
      });
    }

    doc.save(`${store.nombre ? store.nombre.replace(/\s+/g, '_') : 'Proceso_ISO24774'}.pdf`);
  }

  // Generar archivo .proc con el JSON
  function generateProcFile() {
    const store = $processStore;
    const jsonStr = JSON.stringify(store, null, 2);
    const blob = new Blob([jsonStr], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    
    const a = document.createElement('a');
    a.href = url;
    a.download = `${store.nombre ? store.nombre.replace(/\s+/g, '_') : 'Proceso_ISO24774'}.proc`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }
</script>

<header class="topbar glass">
  <div class="logo">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M12 2L2 7l10 5 10-5-10-5z"></path>
      <path d="M2 17l10 5 10-5"></path>
      <path d="M2 12l10 5 10-5"></path>
    </svg>
    <h2>Editor ISO 24774</h2>
  </div>
  <div class="actions">
    <div class="status">
      {#if $isValid}
        <span class="badge success">Válido</span>
      {:else}
        <span class="badge error">Incompleto</span>
      {/if}
    </div>
    
    <input 
      type="file" 
      accept=".proc,.pro,.json" 
      bind:this={fileInput} 
      on:change={handleFileUpload} 
      style="display: none;" 
    />
    
    <button class="btn btn-outline" on:click={() => fileInput.click()}>Importar .proc</button>
    <button class="btn btn-outline" on:click={generateProcFile}>Exportar .proc</button>
    <button class="btn btn-outline" on:click={generatePDF}>Exportar PDF</button>
    
    <div class="divider"></div>
    
    <button class="btn btn-outline" on:click={() => processStore.reset()}>Limpiar</button>
    <button class="btn btn-primary" on:click={handleSave} disabled={!$isValid}>Guardar</button>
  </div>
</header>

<style>
  .topbar {
    position: sticky;
    top: 0;
    z-index: 100;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 2rem;
    margin-bottom: 2rem;
    border-radius: 0 0 var(--radius) var(--radius);
  }

  .logo {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    color: var(--primary-color);
  }

  h2 {
    font-size: 1.25rem;
    font-weight: 700;
    letter-spacing: -0.025em;
    color: var(--text-primary);
    margin: 0;
  }

  .actions {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }

  .status {
    margin-right: 0.5rem;
  }

  .badge {
    padding: 0.25rem 0.75rem;
    border-radius: 9999px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
  }

  .badge.success {
    background-color: rgba(16, 185, 129, 0.2);
    color: var(--success-color);
    border: 1px solid rgba(16, 185, 129, 0.5);
  }

  .badge.error {
    background-color: rgba(239, 68, 68, 0.2);
    color: var(--danger-color);
    border: 1px solid rgba(239, 68, 68, 0.5);
  }

  .divider {
    width: 1px;
    height: 24px;
    background-color: var(--border-color);
    margin: 0 0.25rem;
  }
</style>
