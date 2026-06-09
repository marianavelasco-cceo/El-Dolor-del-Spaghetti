const TareaModel = require('../models/tarea.model');

// Constantes centralizadas (evitan duplicación)
const MENSAJES = {
  NO_ENCONTRADO: 'Tarea no encontrada',
  ERROR_SERVIDOR: 'Error interno del servidor',
  TITULO_INVALIDO: 'Título requerido (mín 3 caracteres)'
};

const TareaController = {
  // GET /api/tareas
  async listar(req, res) {
    try {
      const tareas = await TareaModel.getAll();
      res.json(tareas);
    } catch (error) {
      res.status(500).json({ error: MENSAJES.ERROR_SERVIDOR });
    }
  },

  // GET /api/tareas/:id
  async obtenerUna(req, res) {
    try {
      const id = parseInt(req.params.id);
      const tarea = await TareaModel.getById(id);
      
      if (!tarea) {
        return res.status(404).json({ error: MENSAJES.NO_ENCONTRADO });
      }
      res.json(tarea);
    } catch (error) {
      res.status(500).json({ error: MENSAJES.ERROR_SERVIDOR });
    }
  },

  // POST /api/tareas
  async crear(req, res) {
    try {
      const { titulo, completada } = req.body;
      
      // Validación básica (opcional, puedes quitarla si no estaba en el original)
      if (!titulo || titulo.trim().length < 3) {
        return res.status(400).json({ error: MENSAJES.TITULO_INVALIDO });
      }

      const nueva = await TareaModel.create({ titulo, completada });
      res.status(201).json(nueva);
    } catch (error) {
      res.status(500).json({ error: MENSAJES.ERROR_SERVIDOR });
    }
  },

  // PUT /api/tareas/:id
  async actualizar(req, res) {
    try {
      const id = parseInt(req.params.id);
      const tarea = await TareaModel.update(id, req.body);
      
      if (!tarea) {
        return res.status(404).json({ error: MENSAJES.NO_ENCONTRADO });
      }
      res.json(tarea);
    } catch (error) {
      res.status(500).json({ error: MENSAJES.ERROR_SERVIDOR });
    }
  },

  // DELETE /api/tareas/:id
  async eliminar(req, res) {
    try {
      const id = parseInt(req.params.id);
      const eliminada = await TareaModel.delete(id);
      
      if (!eliminada) {
        return res.status(404).json({ error: MENSAJES.NO_ENCONTRADO });
      }
      res.json({ mensaje: 'Tarea eliminada', tarea: eliminada });
    } catch (error) {
      res.status(500).json({ error: MENSAJES.ERROR_SERVIDOR });
    }
  }
};

module.exports = TareaController;