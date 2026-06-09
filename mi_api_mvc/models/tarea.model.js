const { Low } = require('lowdb');
const { JSONFile } = require('lowdb/node');

const defaultData = { tareas: [] };
const adapter = new JSONFile('db.json');
const db = new Low(adapter, defaultData);

async function initDb() {
  await db.read();
  if (!db.data) {
    db.data = defaultData;
    await db.write();
  }
}

const TareaModel = {
  async getAll() {
    await db.read();
    return db.data.tareas;
  },

  async getById(id) {
    await db.read();
    return db.data.tareas.find(t => t.id === id);
  },

  async create(datos) {
    await db.read();
    const nuevaTarea = {
      id: Date.now(),
      titulo: datos.titulo,
      completada: datos.completada || false
    };
    db.data.tareas.push(nuevaTarea);
    await db.write();
    return nuevaTarea;
  },

  async update(id, datos) {
    await db.read();
    const index = db.data.tareas.findIndex(t => t.id === id);
    if (index === -1) return null;
    
    db.data.tareas[index] = {
      ...db.data.tareas[index],
      ...datos,
      id: id
    };
    await db.write();
    return db.data.tareas[index];
  },

  async delete(id) {
    await db.read();
    const index = db.data.tareas.findIndex(t => t.id === id);
    if (index === -1) return null;
    
    const eliminada = db.data.tareas.splice(index, 1);
    await db.write();
    return eliminada[0];
  }
};

initDb();
module.exports = TareaModel;