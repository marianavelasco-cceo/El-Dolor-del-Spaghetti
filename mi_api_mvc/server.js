const express = require('express');
const tareasRoutes = require('./routes/tarea.routes');

const app = express();

// Middleware global
app.use(express.json());

// Ruta de prueba
app.get('/', (req, res) => {
  res.send('¡Servidor MVC funcionando! 🚀');
});

// Montar rutas modulares
app.use('/api/tareas', tareasRoutes);

// Middleware 404 global (rutas no existentes)
app.use((req, res) => {
  res.status(404).json({ error: 'Ruta no encontrada' });
});

// Middleware de errores básico (Semana 5)
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Error interno del servidor' });
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`✅ Servidor MVC activo en http://localhost:${PORT}`);
  console.log(`💾 Base de datos: db.json`);
});