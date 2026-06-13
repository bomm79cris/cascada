<script>
  import { processStore } from '../../stores/processStore.js';
</script>

<section class="activities-section glass">
  <div class="header">
    <h3>Actividades y Tareas</h3>
    <button class="btn btn-primary btn-sm" on:click={() => processStore.addActivity()}>
      + Nueva Actividad
    </button>
  </div>

  {#if $processStore.actividades.length === 0}
    <div class="empty-state">
      <p>No hay actividades definidas. Un proceso típicamente contiene varias actividades.</p>
    </div>
  {:else}
    <div class="activities-list">
      {#each $processStore.actividades as actividad, actIndex}
        <div class="activity-card">
          <div class="activity-header">
            <input 
              type="text" 
              class="activity-title-input"
              bind:value={actividad.nombre_actividad}
              placeholder="Nombre de la Actividad..."
            />
            <button class="btn btn-danger btn-sm" on:click={() => processStore.removeActivity(actIndex)}>
              Eliminar Actividad
            </button>
          </div>

          <div class="tasks-container">
            <h4>Tareas</h4>
            <div class="tasks-list">
              {#each actividad.tareas as tarea, taskIndex}
                <div class="task-item">
                  <div class="task-bullet"></div>
                  <input 
                    type="text" 
                    bind:value={actividad.tareas[taskIndex]}
                    placeholder="Descripción de la tarea..."
                  />
                  <button 
                    class="btn btn-danger btn-icon" 
                    on:click={() => processStore.removeTask(actIndex, taskIndex)}
                    disabled={actividad.tareas.length === 1}
                    title="Eliminar tarea"
                  >
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <line x1="18" y1="6" x2="6" y2="18"></line>
                      <line x1="6" y1="6" x2="18" y2="18"></line>
                    </svg>
                  </button>
                </div>
              {/each}
            </div>
            <button class="btn btn-outline btn-sm add-task-btn" on:click={() => processStore.addTask(actIndex)}>
              + Añadir Tarea
            </button>
          </div>
        </div>
      {/each}
    </div>
  {/if}
</section>

<style>
  .activities-section {
    padding: 2rem;
    border-radius: var(--radius);
    margin-bottom: 2rem;
  }

  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
  }

  h3 {
    margin: 0;
    font-size: 1.2rem;
    color: var(--primary-color);
  }

  .btn-sm {
    padding: 0.4rem 0.8rem;
    font-size: 0.8rem;
  }

  .empty-state {
    padding: 3rem;
    text-align: center;
    border: 1px dashed var(--border-color);
    border-radius: var(--radius-sm);
    color: var(--text-secondary);
  }

  .activities-list {
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
  }

  .activity-card {
    background: rgba(0, 0, 0, 0.2);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-sm);
    padding: 1.5rem;
  }

  .activity-header {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.5rem;
  }

  .activity-title-input {
    flex: 1;
    font-size: 1.1rem;
    font-weight: 600;
    border-bottom: 2px solid transparent !important;
  }

  .activity-title-input:focus {
    border-color: var(--primary-color) !important;
    box-shadow: none !important;
  }

  .tasks-container {
    padding-left: 1rem;
    border-left: 2px solid var(--surface-color-light);
  }

  h4 {
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-secondary);
    margin-bottom: 1rem;
  }

  .tasks-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    margin-bottom: 1rem;
  }

  .task-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }

  .task-bullet {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background-color: var(--primary-color);
  }

  .btn-icon {
    padding: 0.4rem;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  button:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }

  .add-task-btn {
    font-size: 0.75rem;
  }
</style>
