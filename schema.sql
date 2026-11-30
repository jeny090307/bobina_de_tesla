-- Base de datos: Bobina de Tesla (SQLite)
-- Archivo: database/schema.sql
-- Se crea con: python backend/init_db.py

CREATE TABLE IF NOT EXISTS leyes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT NOT NULL,
  autor TEXT,
  anio INTEGER,
  formula TEXT,
  donde_se_aplica TEXT
);

CREATE TABLE IF NOT EXISTS materiales (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT NOT NULL,
  especificacion TEXT,
  cantidad TEXT
);

CREATE TABLE IF NOT EXISTS pruebas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  fecha TEXT NOT NULL DEFAULT (date('now')),
  np INTEGER NOT NULL,              -- vueltas del primario (3, 4 o 5)
  voltaje REAL NOT NULL,            -- V de alimentación (9 a 24)
  distancia_cm REAL,                -- distancia máxima de encendido del foco
  resultado TEXT NOT NULL,          -- El foco prendió / no prendió / se calentó, etc.
  observacion TEXT
);

-- Datos semilla: leyes de la sección 5 del documento
INSERT INTO leyes (nombre, autor, anio, formula, donde_se_aplica) VALUES
('Ley de Ohm', 'Georg Simon Ohm', 1827, 'V = I * R', 'Resistencia de base de 22 kΩ y calentamiento del transistor'),
('Leyes de Kirchhoff', 'Gustav Kirchhoff', 1845, 'KCL y KVL', 'Mallas y nodos del circuito, para encontrar fallas'),
('Ley de Faraday', 'Michael Faraday', 1831, 'ε = -N * ΔΦ / Δt', 'Voltaje inducido en el secundario'),
('Ley de Lenz', 'Heinrich Lenz', 1834, 'Signo menos de Faraday', 'Sentido del primario y retroalimentación'),
('Leyes de Maxwell', 'James Clerk Maxwell', 1865, '4 ecuaciones de Maxwell', 'Ondas electromagnéticas y campo en la terminal'),
('Ley de Ampère / Biot-Savart', 'Ampère, Biot y Savart', 1820, 'B ∝ I * N', 'Campo magnético del primario'),
('Ley de Coulomb', 'Charles-Augustin de Coulomb', 1785, 'F = k * q1 * q2 / r²', 'Carga en la terminal, arcos y foco'),
('Conservación de la energía', NULL, NULL, 'Vp * Ip = Vs * Is', 'Voltaje alto, corriente baja');

-- Datos semilla: materiales del proyecto
INSERT INTO materiales (nombre, especificacion, cantidad) VALUES
('Tubo de PVC', '2 a 3 cm de diámetro, 15 a 20 cm de largo (kit: 10 cm)', '1'),
('Alambre magneto', 'Calibre 30 a 38, para el secundario', '300 a 500 vueltas'),
('Cable grueso', 'Calibre 14 a 18 (kit: cable #16), para el primario', '3 a 5 vueltas'),
('Transistor', 'BD139 (en el diagrama original: 2N2222)', '1'),
('Resistencia de base', '22 kΩ', '1'),
('Batería', '9 V con broche, o eliminador de 9 a 24 V', '1'),
('Interruptor', 'SW', '1'),
('Terminal superior', 'Esfera de unicel cubierta con papel aluminio, o tapita de metal', '1'),
('Foco', 'Fluorescente o ahorrador, para la prueba', '1');
