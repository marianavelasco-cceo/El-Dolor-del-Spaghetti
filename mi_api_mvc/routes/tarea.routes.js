const express = require('express');
const router = express.Router();
const TareaController = require('../controllers/tarea.controller');

// Definición de endpoints
router.get('/', TareaController.listar);
router.get('/:id', TareaController.obtenerUna);
router.post('/', TareaController.crear);
router.put('/:id', TareaController.actualizar);
router.delete('/:id', TareaController.eliminar);

module.exports = router;