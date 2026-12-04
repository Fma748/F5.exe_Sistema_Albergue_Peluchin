-- =====================================================
-- Albergue Peluchin - DATOS DE PRUEBA
-- Llena todas las tablas (menos Usuario) con datos variados para probar el sistema.
--
-- Cómo cargarlo (base recién creada con crear_base.py y con el administrador
-- creado con crear_admin.py):
--     py cargar_datos.py
-- o en phpMyAdmin: base albergue_peluchin > Importar > este archivo.
--
-- Las fechas se escriben respecto a hoy (CURDATE() - INTERVAL n DAY) para que
-- siempre cumplan las reglas de la base (ninguna fecha futura, ningún lote
-- ingresado ya vencido) y para que haya alertas de vencimiento y de stock bajo.
-- Los movimientos se registran a nombre del primer usuario (el administrador).
-- =====================================================
USE Albergue_Peluchin;

SET @usuario = (SELECT MIN(id_usuario) FROM Usuario);

-- Categorías de productos
INSERT INTO Categoria
(id_categoria, codigo, nombre, descripcion)
VALUES
(1, 'CAT-0001', 'Alimentación', 'Alimentos para las mascotas'),
(2, 'CAT-0002', 'Medicamentos', 'Medicamentos veterinarios'),
(3, 'CAT-0003', 'Higiene', 'Productos de higiene animal'),
(4, 'CAT-0004', 'Accesorios', 'Collares, correas y platos'),
(5, 'CAT-0005', 'Juguetes', 'Juguetes para entretenimiento'),
(6, 'CAT-0006', 'Material médico', 'Material para atención veterinaria'),
(7, 'CAT-0007', 'Abrigo', 'Ropa y mantas para mascotas'),
(8, 'CAT-0008', 'Limpieza', 'Materiales de limpieza del albergue');

-- Unidades de medida
INSERT INTO Unidad_Medida
(id_unidad, codigo, nombre, abreviatura)
VALUES
(1, 'UNI-0001', 'Kilogramo', 'kg'),
(2, 'UNI-0002', 'Gramo', 'g'),
(3, 'UNI-0003', 'Litro', 'L'),
(4, 'UNI-0004', 'Mililitro', 'ml'),
(5, 'UNI-0005', 'Unidad', 'und'),
(6, 'UNI-0006', 'Paquete', 'paq'),
(7, 'UNI-0007', 'Dosis', 'dosis');

-- Especies
INSERT INTO Especie
(id_especie, codigo, nombre)
VALUES
(1, 'ESP-0001', 'Perro'),
(2, 'ESP-0002', 'Gato'),
(3, 'ESP-0003', 'Conejo');

-- Razas (cada una de su especie)
INSERT INTO Raza
(id_raza, codigo, nombre, id_especie)
VALUES
(1, 'RAZ-0001', 'Mestizo', 1),
(2, 'RAZ-0002', 'Labrador', 1),
(3, 'RAZ-0003', 'Pastor Alemán', 1),
(4, 'RAZ-0004', 'Poodle', 1),
(5, 'RAZ-0005', 'Chihuahua', 1),
(6, 'RAZ-0006', 'Mestizo', 2),
(7, 'RAZ-0007', 'Siamés', 2),
(8, 'RAZ-0008', 'Persa', 2),
(9, 'RAZ-0009', 'Angora', 2),
(10, 'RAZ-0010', 'Rex', 3),
(11, 'RAZ-0011', 'Cabeza de León', 3);

-- Productos
INSERT INTO Producto
(id_producto, codigo, nombre, descripcion, id_categoria, id_especie, id_unidad)
VALUES
(1, 'PRD-0001', 'Croquetas para perro adulto', 'Alimento seco para perros', 1, 1, 1),
(2, 'PRD-0002', 'Croquetas para cachorro', 'Alimento seco para cachorros', 1, 1, 1),
(3, 'PRD-0003', 'Croquetas para gato', 'Alimento seco para gatos', 1, 2, 1),
(4, 'PRD-0004', 'Heno para conejo', 'Alimento natural para conejos', 1, 3, 1),
(5, 'PRD-0005', 'Vacuna antirrábica', 'Vacuna anual', 2, NULL, 7),
(6, 'PRD-0006', 'Antiparasitario', 'Desparasitante oral', 2, NULL, 7),
(7, 'PRD-0007', 'Shampoo veterinario', 'Shampoo para higiene animal', 3, NULL, 3),
(8, 'PRD-0008', 'Arena para gatos', 'Arena sanitaria', 3, 2, 1),
(9, 'PRD-0009', 'Collar para perro', 'Collar ajustable', 4, 1, 5),
(10, 'PRD-0010', 'Juguete de goma', 'Juguete resistente', 5, NULL, 5),
(11, 'PRD-0011', 'Gasas estériles', 'Material para curaciones', 6, NULL, 6),
(12, 'PRD-0012', 'Manta para mascotas', 'Manta de abrigo', 7, NULL, 5),
(13, 'PRD-0013', 'Desinfectante', 'Limpieza del albergue', 8, NULL, 3);

-- Instituciones
INSERT INTO Institucion
(id_institucion, codigo, nombre, tipo, telefono)
VALUES
(1, 'INS-0001', 'Fundación Amigos Peludos', 'Fundación', '70123456'),
(2, 'INS-0002', 'Veterinaria San Martín', 'Veterinaria', '71234567'),
(3, 'INS-0003', 'Asociación Animalista Esperanza', 'Asociación', '72345678'),
(4, 'INS-0004', 'Universidad del Valle', 'Universidad', '73456789'),
(5, 'INS-0005', 'Empresa Alimentos del Sur', 'Empresa', '74567890');

-- Donantes (INSTITUCION lleva su institución)
INSERT INTO Donante
(id_donante, codigo, nombre, tipo_donante, telefono, id_institucion)
VALUES
(1, 'DNT-0001', 'Roberto Mendoza', 'PERSONA', '70111222', NULL),
(2, 'DNT-0002', 'Laura Pérez', 'PERSONA', '70222333', NULL),
(3, 'DNT-0003', 'Fundación Amigos Peludos', 'INSTITUCION', '70123456', 1),
(4, 'DNT-0004', 'Veterinaria San Martín', 'INSTITUCION', '71234567', 2),
(5, 'DNT-0005', 'Miguel Rodríguez', 'PERSONA', '70333444', NULL),
(6, 'DNT-0006', 'Asociación Animalista Esperanza', 'INSTITUCION', '72345678', 3),
(7, 'DNT-0007', 'Sofía Castillo', 'PERSONA', '70444555', NULL),
(8, 'DNT-0008', 'Empresa Alimentos del Sur', 'INSTITUCION', '74567890', 5);

-- Mascotas: perros, gatos y conejos (fecha_salida = ya fueron adoptadas)
INSERT INTO Mascota
(id_mascota, codigo, nombre, id_especie, id_raza, sexo, fecha_nacimiento, fecha_ingreso, fecha_salida)
VALUES
(1, 'MAS-0001', 'Max', 1, 2, 'Macho', CURDATE() - INTERVAL 620 DAY, CURDATE() - INTERVAL 80 DAY, NULL),
(2, 'MAS-0002', 'Rocky', 1, 5, 'Macho', CURDATE() - INTERVAL 2169 DAY, CURDATE() - INTERVAL 327 DAY, NULL),
(3, 'MAS-0003', 'Toby', 1, 5, 'Macho', CURDATE() - INTERVAL 2430 DAY, CURDATE() - INTERVAL 300 DAY, NULL),
(4, 'MAS-0004', 'Bella', 1, 1, 'Hembra', CURDATE() - INTERVAL 695 DAY, CURDATE() - INTERVAL 245 DAY, CURDATE() - INTERVAL 158 DAY),
(5, 'MAS-0005', 'Daisy', 1, 1, 'Hembra', CURDATE() - INTERVAL 2128 DAY, CURDATE() - INTERVAL 167 DAY, NULL),
(6, 'MAS-0006', 'Bruno', 1, 2, 'Macho', CURDATE() - INTERVAL 1777 DAY, CURDATE() - INTERVAL 370 DAY, NULL),
(7, 'MAS-0007', 'Lola', 1, 5, 'Hembra', CURDATE() - INTERVAL 1884 DAY, CURDATE() - INTERVAL 223 DAY, CURDATE() - INTERVAL 92 DAY),
(8, 'MAS-0008', 'Firulais', 1, 5, 'Macho', CURDATE() - INTERVAL 833 DAY, CURDATE() - INTERVAL 346 DAY, CURDATE() - INTERVAL 175 DAY),
(9, 'MAS-0009', 'Nala', 1, 5, 'Hembra', CURDATE() - INTERVAL 992 DAY, CURDATE() - INTERVAL 295 DAY, CURDATE() - INTERVAL 235 DAY),
(10, 'MAS-0010', 'Bobby', 1, 4, 'Macho', CURDATE() - INTERVAL 1787 DAY, CURDATE() - INTERVAL 178 DAY, CURDATE() - INTERVAL 95 DAY),
(11, 'MAS-0011', 'Milo', 1, 1, 'Macho', CURDATE() - INTERVAL 2397 DAY, CURDATE() - INTERVAL 236 DAY, CURDATE() - INTERVAL 150 DAY),
(12, 'MAS-0012', 'Luna', 1, 4, 'Hembra', CURDATE() - INTERVAL 2368 DAY, CURDATE() - INTERVAL 237 DAY, NULL),
(13, 'MAS-0013', 'Simba', 1, 5, 'Macho', CURDATE() - INTERVAL 2370 DAY, CURDATE() - INTERVAL 288 DAY, CURDATE() - INTERVAL 216 DAY),
(14, 'MAS-0014', 'Coco', 1, 2, 'Hembra', CURDATE() - INTERVAL 1324 DAY, CURDATE() - INTERVAL 285 DAY, NULL),
(15, 'MAS-0015', 'Princesa', 1, 5, 'Hembra', CURDATE() - INTERVAL 585 DAY, CURDATE() - INTERVAL 45 DAY, NULL),
(16, 'MAS-0016', 'Zeus', 1, 2, 'Macho', CURDATE() - INTERVAL 2333 DAY, CURDATE() - INTERVAL 239 DAY, NULL),
(17, 'MAS-0017', 'Canelo', 1, 4, 'Macho', CURDATE() - INTERVAL 2073 DAY, CURDATE() - INTERVAL 82 DAY, NULL),
(18, 'MAS-0018', 'Michi', 2, 9, 'Macho', CURDATE() - INTERVAL 1533 DAY, CURDATE() - INTERVAL 385 DAY, NULL),
(19, 'MAS-0019', 'Mia', 2, 9, 'Hembra', CURDATE() - INTERVAL 2537 DAY, CURDATE() - INTERVAL 362 DAY, NULL),
(20, 'MAS-0020', 'Pelusa', 2, 8, 'Hembra', CURDATE() - INTERVAL 1550 DAY, CURDATE() - INTERVAL 225 DAY, NULL),
(21, 'MAS-0021', 'Nube', 2, 9, 'Hembra', CURDATE() - INTERVAL 2020 DAY, CURDATE() - INTERVAL 24 DAY, CURDATE() - INTERVAL 11 DAY),
(22, 'MAS-0022', 'Tom', 2, 9, 'Macho', CURDATE() - INTERVAL 1389 DAY, CURDATE() - INTERVAL 204 DAY, NULL),
(23, 'MAS-0023', 'Lily', 2, 9, 'Hembra', CURDATE() - INTERVAL 2414 DAY, CURDATE() - INTERVAL 258 DAY, NULL),
(24, 'MAS-0024', 'Garfield', 2, 8, 'Macho', CURDATE() - INTERVAL 562 DAY, CURDATE() - INTERVAL 305 DAY, NULL),
(25, 'MAS-0025', 'Kira', 2, 9, 'Hembra', CURDATE() - INTERVAL 704 DAY, CURDATE() - INTERVAL 182 DAY, NULL),
(26, 'MAS-0026', 'Peluchín', 2, 9, 'Macho', CURDATE() - INTERVAL 1552 DAY, CURDATE() - INTERVAL 372 DAY, NULL),
(27, 'MAS-0027', 'Canela', 2, 6, 'Hembra', CURDATE() - INTERVAL 2195 DAY, CURDATE() - INTERVAL 113 DAY, NULL),
(28, 'MAS-0028', 'Oliver', 2, 6, 'Macho', CURDATE() - INTERVAL 1988 DAY, CURDATE() - INTERVAL 352 DAY, CURDATE() - INTERVAL 256 DAY),
(29, 'MAS-0029', 'Chloe', 2, 7, 'Hembra', CURDATE() - INTERVAL 1923 DAY, CURDATE() - INTERVAL 119 DAY, NULL),
(30, 'MAS-0030', 'Félix', 2, 6, 'Macho', CURDATE() - INTERVAL 747 DAY, CURDATE() - INTERVAL 250 DAY, NULL),
(31, 'MAS-0031', 'Mora', 2, 7, 'Hembra', CURDATE() - INTERVAL 711 DAY, CURDATE() - INTERVAL 251 DAY, NULL),
(32, 'MAS-0032', 'Tigre', 2, 8, 'Macho', CURDATE() - INTERVAL 1365 DAY, CURDATE() - INTERVAL 146 DAY, CURDATE() - INTERVAL 12 DAY),
(33, 'MAS-0033', 'Blanca', 2, 7, 'Hembra', CURDATE() - INTERVAL 2234 DAY, CURDATE() - INTERVAL 99 DAY, CURDATE() - INTERVAL 86 DAY),
(34, 'MAS-0034', 'Manchas', 2, 8, 'Macho', CURDATE() - INTERVAL 2486 DAY, CURDATE() - INTERVAL 299 DAY, CURDATE() - INTERVAL 68 DAY),
(35, 'MAS-0035', 'Estrella', 2, 7, 'Hembra', CURDATE() - INTERVAL 838 DAY, CURDATE() - INTERVAL 63 DAY, NULL),
(36, 'MAS-0036', 'Copito', 3, 11, 'Macho', CURDATE() - INTERVAL 1793 DAY, CURDATE() - INTERVAL 420 DAY, NULL),
(37, 'MAS-0037', 'Tambor', 3, 11, 'Macho', CURDATE() - INTERVAL 1144 DAY, CURDATE() - INTERVAL 219 DAY, NULL),
(38, 'MAS-0038', 'Algodón', 3, 10, 'Macho', CURDATE() - INTERVAL 1741 DAY, CURDATE() - INTERVAL 27 DAY, NULL);

-- Cuidados especiales
INSERT INTO Cuidados_Especiales
(id_cuidado, codigo, nombre, objetivos, fecha_inicio, fecha_fin)
VALUES
(1, 'CUI-0001', 'Control veterinario', 'Revisiones médicas periódicas', CURDATE() - INTERVAL 400 DAY, NULL),
(2, 'CUI-0002', 'Recuperación nutricional', 'Mejorar el estado nutricional', CURDATE() - INTERVAL 300 DAY, NULL),
(3, 'CUI-0003', 'Vacunación', 'Mantener al día el esquema de vacunas', CURDATE() - INTERVAL 380 DAY, NULL),
(4, 'CUI-0004', 'Rehabilitación física', 'Apoyar la recuperación física', CURDATE() - INTERVAL 250 DAY, CURDATE() - INTERVAL 20 DAY),
(5, 'CUI-0005', 'Higiene y cuidado', 'Mantener buenas condiciones de higiene', CURDATE() - INTERVAL 200 DAY, NULL);

-- Mascotas inscritas en cuidados (dentro de su estadía)
INSERT INTO Mascota_Cuidado
(id_mascota_cuidado, codigo, id_cuidado, id_mascota, fecha_registro)
VALUES
(1, 'MCU-0001', 4, 4, CURDATE() - INTERVAL 231 DAY),
(2, 'MCU-0002', 5, 23, CURDATE() - INTERVAL 87 DAY),
(3, 'MCU-0003', 2, 37, CURDATE() - INTERVAL 151 DAY),
(4, 'MCU-0004', 5, 2, CURDATE() - INTERVAL 105 DAY),
(5, 'MCU-0005', 4, 35, CURDATE() - INTERVAL 43 DAY),
(6, 'MCU-0006', 4, 33, CURDATE() - INTERVAL 95 DAY),
(7, 'MCU-0007', 2, 31, CURDATE() - INTERVAL 173 DAY),
(8, 'MCU-0008', 1, 11, CURDATE() - INTERVAL 220 DAY),
(9, 'MCU-0009', 4, 22, CURDATE() - INTERVAL 8 DAY),
(10, 'MCU-0010', 2, 10, CURDATE() - INTERVAL 177 DAY),
(11, 'MCU-0011', 2, 15, CURDATE() - INTERVAL 2 DAY),
(12, 'MCU-0012', 5, 32, CURDATE() - INTERVAL 24 DAY),
(13, 'MCU-0013', 4, 38, CURDATE() - INTERVAL 27 DAY),
(14, 'MCU-0014', 2, 16, CURDATE() - INTERVAL 123 DAY);

-- Lotes (algunos vencen pronto para ver las alertas)
INSERT INTO Lote
(id_lote, codigo, id_producto, cantidad_inicial, cantidad_actual, fecha_ingreso, fecha_vencimiento)
VALUES
(1, 'LOT-0001', 1, 120.00, 120.00, CURDATE() - INTERVAL 160 DAY, CURDATE() + INTERVAL 260 DAY),
(2, 'LOT-0002', 1, 80.00, 67.00, CURDATE() - INTERVAL 40 DAY, CURDATE() + INTERVAL 330 DAY),
(3, 'LOT-0003', 2, 40.00, 30.00, CURDATE() - INTERVAL 90 DAY, CURDATE() + INTERVAL 200 DAY),
(4, 'LOT-0004', 3, 90.00, 67.00, CURDATE() - INTERVAL 150 DAY, CURDATE() + INTERVAL 240 DAY),
(5, 'LOT-0005', 3, 50.00, 35.00, CURDATE() - INTERVAL 30 DAY, CURDATE() + INTERVAL 18 DAY),
(6, 'LOT-0006', 4, 30.00, 30.00, CURDATE() - INTERVAL 70 DAY, CURDATE() + INTERVAL 12 DAY),
(7, 'LOT-0007', 5, 25.00, 20.00, CURDATE() - INTERVAL 200 DAY, CURDATE() + INTERVAL 150 DAY),
(8, 'LOT-0008', 6, 40.00, 30.00, CURDATE() - INTERVAL 120 DAY, CURDATE() + INTERVAL 25 DAY),
(9, 'LOT-0009', 7, 12.00, 2.00, CURDATE() - INTERVAL 100 DAY, CURDATE() + INTERVAL 400 DAY),
(10, 'LOT-0010', 8, 100.00, 98.00, CURDATE() - INTERVAL 140 DAY, NULL),
(11, 'LOT-0011', 9, 20.00, 7.00, CURDATE() - INTERVAL 180 DAY, NULL),
(12, 'LOT-0012', 10, 30.00, 17.00, CURDATE() - INTERVAL 160 DAY, NULL),
(13, 'LOT-0013', 11, 60.00, 42.00, CURDATE() - INTERVAL 110 DAY, CURDATE() + INTERVAL 700 DAY),
(14, 'LOT-0014', 12, 15.00, 1.00, CURDATE() - INTERVAL 95 DAY, NULL),
(15, 'LOT-0015', 13, 24.00, 16.00, CURDATE() - INTERVAL 130 DAY, CURDATE() + INTERVAL 500 DAY),
(16, 'LOT-0016', 8, 60.00, 45.00, CURDATE() - INTERVAL 25 DAY, NULL),
(17, 'LOT-0017', 6, 15.00, 13.00, CURDATE() - INTERVAL 10 DAY, CURDATE() + INTERVAL 300 DAY);

-- Movimientos de entrada y salida (a nombre del administrador)
INSERT INTO Movimiento
(id_movimiento, codigo, tipo_movimiento, fecha, id_usuario, observacion)
VALUES
(1, 'MOV-0001', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 200 DAY, '09:55:00'), @usuario, 'Ingreso de vacuna antirrábica'),
(2, 'MOV-0002', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 180 DAY, '09:29:00'), @usuario, 'Ingreso de collar para perro'),
(3, 'MOV-0003', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 160 DAY, '09:45:00'), @usuario, 'Ingreso de croquetas para perro adulto'),
(4, 'MOV-0004', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 160 DAY, '09:49:00'), @usuario, 'Ingreso de juguete de goma'),
(5, 'MOV-0005', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 150 DAY, '09:10:00'), @usuario, 'Ingreso de croquetas para gato'),
(6, 'MOV-0006', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 140 DAY, '09:11:00'), @usuario, 'Ingreso de arena para gatos'),
(7, 'MOV-0007', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 130 DAY, '09:33:00'), @usuario, 'Ingreso de desinfectante'),
(8, 'MOV-0008', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 130 DAY, '11:18:00'), @usuario, 'Salida de croquetas para gato'),
(9, 'MOV-0009', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 120 DAY, '09:24:00'), @usuario, 'Ingreso de antiparasitario'),
(10, 'MOV-0010', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 110 DAY, '09:18:00'), @usuario, 'Ingreso de gasas estériles'),
(11, 'MOV-0011', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 100 DAY, '09:11:00'), @usuario, 'Ingreso de shampoo veterinario'),
(12, 'MOV-0012', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 100 DAY, '10:42:00'), @usuario, 'Salida de antiparasitario'),
(13, 'MOV-0013', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 96 DAY, '14:24:00'), @usuario, 'Salida de croquetas para gato'),
(14, 'MOV-0014', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 96 DAY, '17:35:00'), @usuario, 'Salida de vacuna antirrábica'),
(15, 'MOV-0015', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 95 DAY, '09:11:00'), @usuario, 'Ingreso de manta para mascotas'),
(16, 'MOV-0016', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 92 DAY, '10:18:00'), @usuario, 'Salida de arena para gatos'),
(17, 'MOV-0017', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 91 DAY, '14:21:00'), @usuario, 'Salida de gasas estériles'),
(18, 'MOV-0018', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 90 DAY, '09:50:00'), @usuario, 'Ingreso de croquetas para cachorro'),
(19, 'MOV-0019', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 85 DAY, '12:01:00'), @usuario, 'Salida de desinfectante'),
(20, 'MOV-0020', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 81 DAY, '10:59:00'), @usuario, 'Salida de juguete de goma'),
(21, 'MOV-0021', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 75 DAY, '14:49:00'), @usuario, 'Salida de collar para perro'),
(22, 'MOV-0022', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 72 DAY, '14:36:00'), @usuario, 'Salida de shampoo veterinario'),
(23, 'MOV-0023', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 70 DAY, '09:27:00'), @usuario, 'Ingreso de heno para conejo'),
(24, 'MOV-0024', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 61 DAY, '12:59:00'), @usuario, 'Salida de antiparasitario'),
(25, 'MOV-0025', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 55 DAY, '11:56:00'), @usuario, 'Salida de croquetas para gato'),
(26, 'MOV-0026', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 42 DAY, '11:00:00'), @usuario, 'Salida de collar para perro'),
(27, 'MOV-0027', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 41 DAY, '13:07:00'), @usuario, 'Salida de juguete de goma'),
(28, 'MOV-0028', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 41 DAY, '15:12:00'), @usuario, 'Salida de manta para mascotas'),
(29, 'MOV-0029', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 41 DAY, '17:27:00'), @usuario, 'Salida de gasas estériles'),
(30, 'MOV-0030', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 40 DAY, '09:08:00'), @usuario, 'Ingreso de croquetas para perro adulto'),
(31, 'MOV-0031', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 33 DAY, '10:01:00'), @usuario, 'Salida de gasas estériles'),
(32, 'MOV-0032', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 33 DAY, '10:06:00'), @usuario, 'Salida de manta para mascotas'),
(33, 'MOV-0033', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 30 DAY, '09:24:00'), @usuario, 'Ingreso de croquetas para gato'),
(34, 'MOV-0034', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 25 DAY, '09:28:00'), @usuario, 'Ingreso de arena para gatos'),
(35, 'MOV-0035', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 23 DAY, '14:21:00'), @usuario, 'Salida de croquetas para cachorro'),
(36, 'MOV-0036', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 22 DAY, '13:10:00'), @usuario, 'Salida de arena para gatos'),
(37, 'MOV-0037', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 16 DAY, '12:41:00'), @usuario, 'Salida de croquetas para gato'),
(38, 'MOV-0038', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 16 DAY, '16:50:00'), @usuario, 'Salida de croquetas para gato'),
(39, 'MOV-0039', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 14 DAY, '12:40:00'), @usuario, 'Salida de arena para gatos'),
(40, 'MOV-0040', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 12 DAY, '16:15:00'), @usuario, 'Salida de croquetas para gato'),
(41, 'MOV-0041', 'ENTRADA', TIMESTAMP(CURDATE() - INTERVAL 10 DAY, '09:33:00'), @usuario, 'Ingreso de antiparasitario'),
(42, 'MOV-0042', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 9 DAY, '14:01:00'), @usuario, 'Salida de croquetas para perro adulto'),
(43, 'MOV-0043', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 8 DAY, '11:07:00'), @usuario, 'Salida de croquetas para perro adulto'),
(44, 'MOV-0044', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 6 DAY, '10:40:00'), @usuario, 'Salida de antiparasitario'),
(45, 'MOV-0045', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 4 DAY, '16:10:00'), @usuario, 'Salida de croquetas para gato'),
(46, 'MOV-0046', 'SALIDA', TIMESTAMP(CURDATE() - INTERVAL 3 DAY, '11:43:00'), @usuario, 'Salida de antiparasitario');

-- Detalle de cada movimiento (SALIDA lleva destinatario)
INSERT INTO Detalle_Movimiento
(id_detalle, codigo, id_movimiento, id_lote, cantidad, concepto, destinatario)
VALUES
(1, 'DET-0001', 1, 7, 25.00, 'Donación', NULL),
(2, 'DET-0002', 2, 11, 20.00, 'Compra mensual', NULL),
(3, 'DET-0003', 3, 1, 120.00, 'Donación', NULL),
(4, 'DET-0004', 4, 12, 30.00, 'Compra mensual', NULL),
(5, 'DET-0005', 5, 4, 90.00, 'Compra', NULL),
(6, 'DET-0006', 6, 10, 100.00, 'Donación de empresa', NULL),
(7, 'DET-0007', 7, 15, 24.00, 'Compra mensual', NULL),
(8, 'DET-0008', 8, 4, 5.00, 'Alimentación de mascotas', 'Mascota: Lily'),
(9, 'DET-0009', 9, 8, 40.00, 'Donación de empresa', NULL),
(10, 'DET-0010', 10, 13, 60.00, 'Compra mensual', NULL),
(11, 'DET-0011', 11, 9, 12.00, 'Donación de empresa', NULL),
(12, 'DET-0012', 12, 8, 3.00, 'Atención veterinaria', 'Mascota: Bobby'),
(13, 'DET-0013', 13, 4, 10.00, 'Alimentación de mascotas', 'Mascota: Félix'),
(14, 'DET-0014', 14, 7, 5.00, 'Atención veterinaria', 'Mascota: Garfield'),
(15, 'DET-0015', 15, 14, 15.00, 'Donación de empresa', NULL),
(16, 'DET-0016', 16, 10, 2.00, 'Higiene de mascotas', 'Área de limpieza'),
(17, 'DET-0017', 17, 13, 5.00, 'Entrega al área', 'Área de gatos'),
(18, 'DET-0018', 18, 3, 40.00, 'Compra', NULL),
(19, 'DET-0019', 19, 15, 8.00, 'Limpieza del albergue', 'Área de descanso'),
(20, 'DET-0020', 20, 12, 8.00, 'Entrega al área', 'Área de descanso'),
(21, 'DET-0021', 21, 11, 8.00, 'Entrega al área', 'Área de perros'),
(22, 'DET-0022', 22, 9, 10.00, 'Higiene de mascotas', 'Área de gatos'),
(23, 'DET-0023', 23, 6, 30.00, 'Compra mensual', NULL),
(24, 'DET-0024', 24, 8, 2.00, 'Atención veterinaria', 'Mascota: Zeus'),
(25, 'DET-0025', 25, 4, 3.00, 'Alimentación de mascotas', 'Mascota: Michi'),
(26, 'DET-0026', 26, 11, 5.00, 'Entrega al área', 'Área veterinaria'),
(27, 'DET-0027', 27, 12, 5.00, 'Entrega al área', 'Área de descanso'),
(28, 'DET-0028', 28, 14, 6.00, 'Entrega al área', 'Área de perros'),
(29, 'DET-0029', 29, 13, 10.00, 'Entrega al área', 'Área de gatos'),
(30, 'DET-0030', 30, 2, 80.00, 'Compra', NULL),
(31, 'DET-0031', 31, 13, 3.00, 'Entrega al área', 'Área de gatos'),
(32, 'DET-0032', 32, 14, 8.00, 'Entrega al área', 'Área de perros'),
(33, 'DET-0033', 33, 5, 50.00, 'Donación de empresa', NULL),
(34, 'DET-0034', 34, 16, 60.00, 'Donación', NULL),
(35, 'DET-0035', 35, 3, 10.00, 'Alimentación de mascotas', 'Mascota: Max'),
(36, 'DET-0036', 36, 16, 10.00, 'Higiene de mascotas', 'Área veterinaria'),
(37, 'DET-0037', 37, 4, 5.00, 'Alimentación de mascotas', 'Mascota: Félix'),
(38, 'DET-0038', 38, 5, 2.00, 'Alimentación de mascotas', 'Mascota: Lily'),
(39, 'DET-0039', 39, 16, 5.00, 'Higiene de mascotas', 'Área veterinaria'),
(40, 'DET-0040', 40, 5, 8.00, 'Alimentación de mascotas', 'Mascota: Garfield'),
(41, 'DET-0041', 41, 17, 15.00, 'Donación de empresa', NULL),
(42, 'DET-0042', 42, 2, 10.00, 'Alimentación de mascotas', 'Mascota: Luna'),
(43, 'DET-0043', 43, 2, 3.00, 'Alimentación de mascotas', 'Mascota: Canelo'),
(44, 'DET-0044', 44, 17, 2.00, 'Atención veterinaria', 'Mascota: Mora'),
(45, 'DET-0045', 45, 5, 5.00, 'Alimentación de mascotas', 'Mascota: Mia'),
(46, 'DET-0046', 46, 8, 5.00, 'Atención veterinaria', 'Mascota: Daisy');

-- Inventario: stock actual = suma de sus lotes
INSERT INTO Inventario
(id_inventario, codigo, id_producto, stock_actual, stock_minimo)
VALUES
(1, 'INV-0001', 1, 187.00, 40.00),
(2, 'INV-0002', 2, 30.00, 15.00),
(3, 'INV-0003', 3, 102.00, 20.00),
(4, 'INV-0004', 4, 30.00, 8.00),
(5, 'INV-0005', 5, 20.00, 10.00),
(6, 'INV-0006', 6, 43.00, 12.00),
(7, 'INV-0007', 7, 2.00, 4.00),
(8, 'INV-0008', 8, 143.00, 25.00),
(9, 'INV-0009', 9, 7.00, 5.00),
(10, 'INV-0010', 10, 17.00, 6.00),
(11, 'INV-0011', 11, 42.00, 10.00),
(12, 'INV-0012', 12, 1.00, 6.00),
(13, 'INV-0013', 13, 16.00, 8.00);

-- Consumo de cada mascota (de las salidas de alimento y medicamentos)
INSERT INTO Beneficiario
(cod_beneficiario, id_mascota, id_categoria, fecha, id_unidad, cantidad)
VALUES
('BEN-0001', 23, 1, CURDATE() - INTERVAL 130 DAY, 1, 5.00),
('BEN-0002', 10, 2, CURDATE() - INTERVAL 100 DAY, 7, 3.00),
('BEN-0003', 30, 1, CURDATE() - INTERVAL 96 DAY, 1, 10.00),
('BEN-0004', 24, 2, CURDATE() - INTERVAL 96 DAY, 7, 5.00),
('BEN-0005', 16, 2, CURDATE() - INTERVAL 61 DAY, 7, 2.00),
('BEN-0006', 18, 1, CURDATE() - INTERVAL 55 DAY, 1, 3.00),
('BEN-0007', 1, 1, CURDATE() - INTERVAL 23 DAY, 1, 10.00),
('BEN-0008', 30, 1, CURDATE() - INTERVAL 16 DAY, 1, 5.00),
('BEN-0009', 23, 1, CURDATE() - INTERVAL 16 DAY, 1, 2.00),
('BEN-0010', 24, 1, CURDATE() - INTERVAL 12 DAY, 1, 8.00),
('BEN-0011', 12, 1, CURDATE() - INTERVAL 9 DAY, 1, 10.00),
('BEN-0012', 17, 1, CURDATE() - INTERVAL 8 DAY, 1, 3.00),
('BEN-0013', 31, 2, CURDATE() - INTERVAL 6 DAY, 7, 2.00),
('BEN-0014', 19, 1, CURDATE() - INTERVAL 4 DAY, 1, 5.00),
('BEN-0015', 5, 2, CURDATE() - INTERVAL 3 DAY, 7, 5.00);

-- Donaciones recibidas
INSERT INTO Donacion
(id_donacion, codigo, id_donante, fecha_recepcion, destino)
VALUES
(4, 'DON-0004', 2, CURDATE() - INTERVAL 12 DAY, 'Alimentos para gatos'),
(5, 'DON-0005', 4, CURDATE() - INTERVAL 160 DAY, 'Alimentos para gatos'),
(10, 'DON-0010', 5, CURDATE() - INTERVAL 161 DAY, 'Alimentación de mascotas'),
(9, 'DON-0009', 7, CURDATE() - INTERVAL 173 DAY, 'Alimentos para gatos'),
(2, 'DON-0002', 5, CURDATE() - INTERVAL 193 DAY, 'Alimentos para gatos'),
(6, 'DON-0006', 1, CURDATE() - INTERVAL 204 DAY, 'Accesorios para mascotas'),
(7, 'DON-0007', 3, CURDATE() - INTERVAL 263 DAY, 'Alimentación de mascotas'),
(12, 'DON-0012', 5, CURDATE() - INTERVAL 280 DAY, 'Productos de higiene'),
(3, 'DON-0003', 5, CURDATE() - INTERVAL 73 DAY, 'Mantas de abrigo'),
(8, 'DON-0008', 2, CURDATE() - INTERVAL 75 DAY, 'Mantas de abrigo'),
(11, 'DON-0011', 4, CURDATE() - INTERVAL 86 DAY, 'Productos de higiene'),
(1, 'DON-0001', 1, CURDATE() - INTERVAL 91 DAY, 'Alimentación de mascotas');

-- =====================================================
-- PARTE CONTABLE
-- =====================================================
-- Costo de cuidar un animal un día (Bs): perro 7,62 y gato 3,52 según el plan contable
INSERT INTO Costo_Especie
(id_costo, codigo, id_especie, alimento_dia, veterinaria_dia, higiene_dia, detalle)
VALUES
(1, 'CES-0001', 1, 6.12, 1.00, 0.50, 'Alimento 340 g x Bs 18/kg; desinfectante y bolsas'),
(2, 'CES-0002', 2, 1.92, 0.80, 0.80, 'Alimento 80 g x Bs 24/kg; arena y desinfectante'),
(3, 'CES-0003', 3, 1.20, 0.40, 0.30, 'Heno y verduras; viruta para la jaula');

-- Accesorios para la venta (el stock baja solo con cada venta)
INSERT INTO Accesorio
(id_accesorio, codigo, nombre, costo_unitario, precio_venta, stock)
VALUES
(1, 'ACC-0001', 'Collar regulable', 12.00, 20.00, 39),
(2, 'ACC-0002', 'Correa de paseo', 18.00, 30.00, 67),
(3, 'ACC-0003', 'Juguete (pelota o mordedor)', 6.00, 12.00, 65),
(4, 'ACC-0004', 'Plato de acero inoxidable', 10.00, 18.00, 43),
(5, 'ACC-0005', 'Chompa para mascota', 25.00, 40.00, 45);

-- Ventas de los últimos 6 meses (el precio y el costo los completa la base)
INSERT INTO Venta
(id_venta, codigo, fecha, id_accesorio, cantidad)
VALUES
(1, 'VEN-0001', CURDATE() - INTERVAL 177 DAY, 4, 6),
(2, 'VEN-0002', CURDATE() - INTERVAL 176 DAY, 4, 6),
(3, 'VEN-0003', CURDATE() - INTERVAL 171 DAY, 3, 3),
(4, 'VEN-0004', CURDATE() - INTERVAL 171 DAY, 3, 1),
(5, 'VEN-0005', CURDATE() - INTERVAL 170 DAY, 2, 4),
(6, 'VEN-0006', CURDATE() - INTERVAL 170 DAY, 5, 3),
(7, 'VEN-0007', CURDATE() - INTERVAL 167 DAY, 2, 1),
(8, 'VEN-0008', CURDATE() - INTERVAL 166 DAY, 5, 5),
(9, 'VEN-0009', CURDATE() - INTERVAL 163 DAY, 5, 2),
(10, 'VEN-0010', CURDATE() - INTERVAL 162 DAY, 2, 4),
(11, 'VEN-0011', CURDATE() - INTERVAL 160 DAY, 3, 4),
(12, 'VEN-0012', CURDATE() - INTERVAL 159 DAY, 1, 3),
(13, 'VEN-0013', CURDATE() - INTERVAL 146 DAY, 3, 3),
(14, 'VEN-0014', CURDATE() - INTERVAL 141 DAY, 2, 5),
(15, 'VEN-0015', CURDATE() - INTERVAL 140 DAY, 4, 5),
(16, 'VEN-0016', CURDATE() - INTERVAL 137 DAY, 5, 2),
(17, 'VEN-0017', CURDATE() - INTERVAL 134 DAY, 1, 2),
(18, 'VEN-0018', CURDATE() - INTERVAL 130 DAY, 3, 1),
(19, 'VEN-0019', CURDATE() - INTERVAL 130 DAY, 5, 2),
(20, 'VEN-0020', CURDATE() - INTERVAL 128 DAY, 2, 4),
(21, 'VEN-0021', CURDATE() - INTERVAL 124 DAY, 2, 6),
(22, 'VEN-0022', CURDATE() - INTERVAL 124 DAY, 4, 3),
(23, 'VEN-0023', CURDATE() - INTERVAL 119 DAY, 2, 3),
(24, 'VEN-0024', CURDATE() - INTERVAL 119 DAY, 4, 6),
(25, 'VEN-0025', CURDATE() - INTERVAL 117 DAY, 4, 2),
(26, 'VEN-0026', CURDATE() - INTERVAL 111 DAY, 2, 6),
(27, 'VEN-0027', CURDATE() - INTERVAL 103 DAY, 1, 3),
(28, 'VEN-0028', CURDATE() - INTERVAL 103 DAY, 5, 3),
(29, 'VEN-0029', CURDATE() - INTERVAL 102 DAY, 5, 5),
(30, 'VEN-0030', CURDATE() - INTERVAL 100 DAY, 2, 5),
(31, 'VEN-0031', CURDATE() - INTERVAL 100 DAY, 3, 4),
(32, 'VEN-0032', CURDATE() - INTERVAL 96 DAY, 3, 2),
(33, 'VEN-0033', CURDATE() - INTERVAL 89 DAY, 3, 4),
(34, 'VEN-0034', CURDATE() - INTERVAL 86 DAY, 3, 6),
(35, 'VEN-0035', CURDATE() - INTERVAL 85 DAY, 4, 1),
(36, 'VEN-0036', CURDATE() - INTERVAL 84 DAY, 4, 1),
(37, 'VEN-0037', CURDATE() - INTERVAL 77 DAY, 2, 1),
(38, 'VEN-0038', CURDATE() - INTERVAL 75 DAY, 1, 3),
(39, 'VEN-0039', CURDATE() - INTERVAL 68 DAY, 5, 3),
(40, 'VEN-0040', CURDATE() - INTERVAL 67 DAY, 2, 5),
(41, 'VEN-0041', CURDATE() - INTERVAL 67 DAY, 5, 6),
(42, 'VEN-0042', CURDATE() - INTERVAL 62 DAY, 4, 3),
(43, 'VEN-0043', CURDATE() - INTERVAL 56 DAY, 1, 1),
(44, 'VEN-0044', CURDATE() - INTERVAL 50 DAY, 1, 6),
(45, 'VEN-0045', CURDATE() - INTERVAL 50 DAY, 5, 3),
(46, 'VEN-0046', CURDATE() - INTERVAL 49 DAY, 5, 3),
(47, 'VEN-0047', CURDATE() - INTERVAL 45 DAY, 3, 3),
(48, 'VEN-0048', CURDATE() - INTERVAL 37 DAY, 3, 5),
(49, 'VEN-0049', CURDATE() - INTERVAL 36 DAY, 2, 3),
(50, 'VEN-0050', CURDATE() - INTERVAL 34 DAY, 2, 5),
(51, 'VEN-0051', CURDATE() - INTERVAL 33 DAY, 3, 2),
(52, 'VEN-0052', CURDATE() - INTERVAL 32 DAY, 1, 3),
(53, 'VEN-0053', CURDATE() - INTERVAL 32 DAY, 4, 6),
(54, 'VEN-0054', CURDATE() - INTERVAL 28 DAY, 5, 1),
(55, 'VEN-0055', CURDATE() - INTERVAL 27 DAY, 2, 1),
(56, 'VEN-0056', CURDATE() - INTERVAL 23 DAY, 1, 2),
(57, 'VEN-0057', CURDATE() - INTERVAL 20 DAY, 2, 5),
(58, 'VEN-0058', CURDATE() - INTERVAL 16 DAY, 3, 6),
(59, 'VEN-0059', CURDATE() - INTERVAL 16 DAY, 5, 1),
(60, 'VEN-0060', CURDATE() - INTERVAL 13 DAY, 2, 4),
(61, 'VEN-0061', CURDATE() - INTERVAL 12 DAY, 1, 2),
(62, 'VEN-0062', CURDATE() - INTERVAL 10 DAY, 4, 2),
(63, 'VEN-0063', CURDATE() - INTERVAL 5 DAY, 3, 5),
(64, 'VEN-0064', CURDATE() - INTERVAL 5 DAY, 5, 2);

-- Ingresos: donaciones en efectivo, eventos y cuotas de adopción
INSERT INTO Ingreso
(id_ingreso, codigo, fecha, fuente, detalle, monto, id_donante, id_mascota)
VALUES
(1, 'ING-0001', CURDATE() - INTERVAL 256 DAY, 'ADOPCION', 'Cuota de adopción de Oliver', 150.00, NULL, 28),
(2, 'ING-0002', CURDATE() - INTERVAL 235 DAY, 'ADOPCION', 'Cuota de adopción de Nala', 150.00, NULL, 9),
(3, 'ING-0003', CURDATE() - INTERVAL 216 DAY, 'ADOPCION', 'Cuota de adopción de Simba', 150.00, NULL, 13),
(4, 'ING-0004', CURDATE() - INTERVAL 175 DAY, 'ADOPCION', 'Cuota de adopción de Firulais', 150.00, NULL, 8),
(5, 'ING-0005', CURDATE() - INTERVAL 163 DAY, 'DONACION', 'Aporte de institución', 1000.00, 3, NULL),
(6, 'ING-0006', CURDATE() - INTERVAL 158 DAY, 'ADOPCION', 'Cuota de adopción de Bella', 150.00, NULL, 4),
(7, 'ING-0007', CURDATE() - INTERVAL 156 DAY, 'DONACION', 'Donaciones en efectivo y QR', 5200.00, 5, NULL),
(8, 'ING-0008', CURDATE() - INTERVAL 150 DAY, 'ADOPCION', 'Cuota de adopción de Milo', 150.00, NULL, 11),
(9, 'ING-0009', CURDATE() - INTERVAL 126 DAY, 'DONACION', 'Donaciones en efectivo y QR', 4800.00, 1, NULL),
(10, 'ING-0010', CURDATE() - INTERVAL 124 DAY, 'EVENTO', 'Rifa solidaria', 1500.00, NULL, NULL),
(11, 'ING-0011', CURDATE() - INTERVAL 109 DAY, 'DONACION', 'Donaciones en efectivo y QR', 5500.00, 1, NULL),
(12, 'ING-0012', CURDATE() - INTERVAL 95 DAY, 'ADOPCION', 'Cuota de adopción de Bobby', 150.00, NULL, 10),
(13, 'ING-0013', CURDATE() - INTERVAL 92 DAY, 'ADOPCION', 'Cuota de adopción de Lola', 150.00, NULL, 7),
(14, 'ING-0014', CURDATE() - INTERVAL 86 DAY, 'ADOPCION', 'Cuota de adopción de Blanca', 150.00, NULL, 33),
(15, 'ING-0015', CURDATE() - INTERVAL 84 DAY, 'EVENTO', 'Feria de adopción', 2000.00, NULL, NULL),
(16, 'ING-0016', CURDATE() - INTERVAL 68 DAY, 'DONACION', 'Donaciones en efectivo y QR', 5500.00, 1, NULL),
(17, 'ING-0017', CURDATE() - INTERVAL 68 DAY, 'ADOPCION', 'Cuota de adopción de Manchas', 150.00, NULL, 34),
(18, 'ING-0018', CURDATE() - INTERVAL 45 DAY, 'DONACION', 'Donaciones en efectivo y QR', 5500.00, 1, NULL),
(19, 'ING-0019', CURDATE() - INTERVAL 37 DAY, 'DONACION', 'Aporte de institución', 1000.00, 8, NULL),
(20, 'ING-0020', CURDATE() - INTERVAL 12 DAY, 'ADOPCION', 'Cuota de adopción de Tigre', 150.00, NULL, 32),
(21, 'ING-0021', CURDATE() - INTERVAL 11 DAY, 'ADOPCION', 'Cuota de adopción de Nube', 150.00, NULL, 21),
(22, 'ING-0022', CURDATE() - INTERVAL 10 DAY, 'EVENTO', 'Rifa solidaria', 2000.00, NULL, NULL),
(23, 'ING-0023', CURDATE() - INTERVAL 8 DAY, 'DONACION', 'Donaciones en efectivo y QR', 5500.00, 2, NULL);

-- Gastos fijos de los últimos 6 meses
INSERT INTO Gasto
(id_gasto, codigo, fecha, concepto, monto, observacion)
VALUES
(1, 'GAS-0001', CURDATE() - INTERVAL 155 DAY, 'Luz, agua y gas', 700.00, 'Gasto fijo del mes'),
(2, 'GAS-0002', CURDATE() - INTERVAL 154 DAY, 'Internet', 150.00, 'Gasto fijo del mes'),
(3, 'GAS-0003', CURDATE() - INTERVAL 154 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(4, 'GAS-0004', CURDATE() - INTERVAL 154 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(5, 'GAS-0005', CURDATE() - INTERVAL 153 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(6, 'GAS-0006', CURDATE() - INTERVAL 152 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(7, 'GAS-0007', CURDATE() - INTERVAL 125 DAY, 'Internet', 150.00, 'Gasto fijo del mes'),
(8, 'GAS-0008', CURDATE() - INTERVAL 125 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(9, 'GAS-0009', CURDATE() - INTERVAL 124 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(10, 'GAS-0010', CURDATE() - INTERVAL 124 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(11, 'GAS-0011', CURDATE() - INTERVAL 122 DAY, 'Luz, agua y gas', 660.00, 'Gasto fijo del mes'),
(12, 'GAS-0012', CURDATE() - INTERVAL 122 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(13, 'GAS-0013', CURDATE() - INTERVAL 95 DAY, 'Luz, agua y gas', 700.00, 'Gasto fijo del mes'),
(14, 'GAS-0014', CURDATE() - INTERVAL 95 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(15, 'GAS-0015', CURDATE() - INTERVAL 94 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(16, 'GAS-0016', CURDATE() - INTERVAL 94 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(17, 'GAS-0017', CURDATE() - INTERVAL 94 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(18, 'GAS-0018', CURDATE() - INTERVAL 93 DAY, 'Internet', 150.00, 'Gasto fijo del mes'),
(19, 'GAS-0019', CURDATE() - INTERVAL 65 DAY, 'Internet', 150.00, 'Gasto fijo del mes'),
(20, 'GAS-0020', CURDATE() - INTERVAL 65 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(21, 'GAS-0021', CURDATE() - INTERVAL 64 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(22, 'GAS-0022', CURDATE() - INTERVAL 63 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(23, 'GAS-0023', CURDATE() - INTERVAL 62 DAY, 'Luz, agua y gas', 700.00, 'Gasto fijo del mes'),
(24, 'GAS-0024', CURDATE() - INTERVAL 62 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(25, 'GAS-0025', CURDATE() - INTERVAL 35 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(26, 'GAS-0026', CURDATE() - INTERVAL 35 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(27, 'GAS-0027', CURDATE() - INTERVAL 34 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(28, 'GAS-0028', CURDATE() - INTERVAL 34 DAY, 'Luz, agua y gas', 700.00, 'Gasto fijo del mes'),
(29, 'GAS-0029', CURDATE() - INTERVAL 34 DAY, 'Internet', 150.00, 'Gasto fijo del mes'),
(30, 'GAS-0030', CURDATE() - INTERVAL 34 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(31, 'GAS-0031', CURDATE() - INTERVAL 5 DAY, 'Luz, agua y gas', 700.00, 'Gasto fijo del mes'),
(32, 'GAS-0032', CURDATE() - INTERVAL 5 DAY, 'Material de escritorio', 50.00, 'Gasto fijo del mes'),
(33, 'GAS-0033', CURDATE() - INTERVAL 3 DAY, 'Publicidad (afiches y redes de adopción)', 80.00, 'Gasto fijo del mes'),
(34, 'GAS-0034', CURDATE() - INTERVAL 3 DAY, 'Honorarios de veterinario externo', 400.00, 'Gasto fijo del mes'),
(35, 'GAS-0035', CURDATE() - INTERVAL 2 DAY, 'Alquiler del local', 2500.00, 'Gasto fijo del mes'),
(36, 'GAS-0036', CURDATE() - INTERVAL 2 DAY, 'Internet', 150.00, 'Gasto fijo del mes');
