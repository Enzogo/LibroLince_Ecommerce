LOGIN Y REGISTER – Detalles rápidos
===================================
- La tabla `users` ya existe (id, name, email UNIQUE, password_hash, created_at).
- Hash de contraseñas: se usa `werkzeug.security.generate_password_hash` / `check_password_hash`.
- Usuario demo incluido en seed.sql:
    email: demo@example.com
    password: demo123

Consultas MySQL útiles
----------------------
-- Registrar (si lo haces directo en SQL; normalmente se hace desde Flask para hashear)
INSERT INTO users (name, email, password_hash) VALUES ('Nombre', 'correo@ejemplo.com', '<hash_werkzeug>');

-- Verificar login (solo como referencia; la verificación real se hace con check_password_hash en Python):
SELECT id, name, email, password_hash FROM users WHERE email = 'correo@ejemplo.com' LIMIT 1;

-- Crear índices/garantías si hiciera falta (ya están en el seed):
ALTER TABLE users ADD UNIQUE KEY uq_users_email (email);