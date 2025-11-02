# LibroLince – E‑Commerce de Libros

## Requisitos
- Python 3.10+
- MySQL (Workbench opcional)
- Crear base y poblar con `db/schema_and_seed.sql`

## Configuración
```bash
cd LibroLince_Ecommerce
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # setear DB_USER, DB_PASSWORD
```

En MySQL:
```sql
SOURCE ../db/schema_and_seed.sql;
```

## Ejecutar
```bash
python app.py
```
Abrir http://127.0.0.1:5000

## Flujo
- Home con categorías y grid de productos.
- Filtrado por categoría (chips) con `/api/products?category=slug`.
- Agregar al carrito, ver cantidades x2, x3.
- Checkout con resumen de compra.

## Paleta de colores
- Azul confianza (#0B3C5D), Rojo CTA (#E63946), Gris (#6C757D), Verde éxito (#2A9D8F), Blanco (#FFFFFF).
