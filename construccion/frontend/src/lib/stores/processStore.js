import { writable, derived } from 'svelte/store';

// Default initial state
const initialState = {
  nombre: '',
  proposito: '',
  autor: '',
  resultados_esperados: [''],
  actividades: []
};

function createProcessStore() {
  const { subscribe, set, update } = writable(JSON.parse(JSON.stringify(initialState)));

  return {
    subscribe,
    set,
    update,
    reset: () => set(JSON.parse(JSON.stringify(initialState))),
    
    // Helper to add an expected result
    addResultado: () => update(s => {
      s.resultados_esperados = [...s.resultados_esperados, ''];
      return s;
    }),
    
    // Helper to update a specific expected result
    updateResultado: (index, value) => update(s => {
      s.resultados_esperados[index] = value;
      return s;
    }),

    // Helper to remove an expected result
    removeResultado: (index) => update(s => {
      s.resultados_esperados = s.resultados_esperados.filter((_, i) => i !== index);
      return s;
    }),

    // Helper to add an activity
    addActivity: () => update(s => {
      s.actividades = [...s.actividades, { nombre_actividad: '', tareas: [''] }];
      return s;
    }),

    // Helper to remove an activity
    removeActivity: (index) => update(s => {
      s.actividades = s.actividades.filter((_, i) => i !== index);
      return s;
    }),

    // Helper to add a task to an activity
    addTask: (activityIndex) => update(s => {
      s.actividades[activityIndex].tareas = [...s.actividades[activityIndex].tareas, ''];
      return s;
    }),

    // Helper to remove a task
    removeTask: (activityIndex, taskIndex) => update(s => {
      s.actividades[activityIndex].tareas = s.actividades[activityIndex].tareas.filter((_, i) => i !== taskIndex);
      return s;
    })
  };
}

export const processStore = createProcessStore();

// Derived store to check if the structure is valid against ISO 24774
export const isValid = derived(processStore, $store => {
  if (!$store.nombre.trim() || !$store.proposito.trim()) return false;
  
  // Must have at least 1 expected result, and it cannot be empty
  if ($store.resultados_esperados.length === 0 || !$store.resultados_esperados[0].trim()) return false;
  
  // If activities exist, they must have a name and at least 1 task
  for (const act of $store.actividades) {
    if (!act.nombre_actividad.trim()) return false;
    if (act.tareas.length === 0 || !act.tareas[0].trim()) return false;
  }
  
  return true;
});
