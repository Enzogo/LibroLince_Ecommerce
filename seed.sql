CREATE DATABASE IF NOT EXISTS librerolince_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE librerolince_db;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL,
  slug VARCHAR(80) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  category_id INT NOT NULL,
  title VARCHAR(200) NOT NULL,
  author VARCHAR(150),
  price DECIMAL(10,2) NOT NULL,
  stock INT NOT NULL DEFAULT 100,
  image_url VARCHAR(255),
  description TEXT,
  FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE IF NOT EXISTS orders (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  total DECIMAL(10,2) NOT NULL,
  customer_name VARCHAR(150),
  customer_email VARCHAR(150),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS order_items (
  id INT AUTO_INCREMENT PRIMARY KEY,
  order_id INT NOT NULL,
  product_id INT NOT NULL,
  quantity INT NOT NULL,
  unit_price DECIMAL(10,2) NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO categories (name, slug) VALUES
('Ficción','ficcion'),('No Ficción','no-ficcion'),('Tecnología','tecnologia'),('Educación','educacion')
ON DUPLICATE KEY UPDATE name=VALUES(name);

INSERT INTO products (category_id, title, author, price, stock, image_url, description) VALUES
(1,'La Sombra del Viento','Carlos Ruiz Zafón',10990,50,'/static/img/lsv.jpg','Best-seller de ficción contemporánea.'),
(1,'Cien Años de Soledad','G. García Márquez',12990,50,'/static/img/cien.jpg','Realismo mágico clásico.'),
(2,'Hábitos Atómicos','James Clear',14990,50,'/static/img/habitos.jpg','Mejora personal basada en hábitos.'),
(3,'Fluent Python','Luciano Ramalho',45990,20,'/static/img/fluent.jpg','Python avanzado para profesionales.'),
(3,'Clean Code','Robert C. Martin',37990,20,'/static/img/clean.jpg','Buenas prácticas de desarrollo.'),
(4,'Cálculo I','Stewart',29990,30,'/static/img/calculo1.jpg','Texto universitario de cálculo.');

INSERT INTO users (name, email, password_hash)
VALUES ('Nombre', 'correo@ejemplo.com', '<hash_werkzeug>');

-- Verificar (la validación real la hace check_password_hash en Python)
SELECT id, name, email, password_hash
FROM users
WHERE email = 'correo@ejemplo.com'
LIMIT 1;

SELECT * FROM order_items;
-- Ejemplo de una orden y sus items
-- INSERT INTO orders (user_id, total, customer_name, customer_email) VALUES (NULL, 25980, 'Cliente Demo', 'demo@example.com');
-- INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (LAST_INSERT_ID(), 1, 1, 10990), (LAST_INSERT_ID(), 2, 1, 14990);