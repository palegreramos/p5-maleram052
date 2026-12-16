import sqlite3


def main():
    with sqlite3.connect("tienda.db") as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS pedidos (
                codigo INTEGER PRIMARY KEY,
                cliente TEXT NOT NULL,
                importe REAL NOT NULL,
                estado INTEGER NOT NULL
            )
        """)

        pedidos = [
            (1, "Pilar Alegre", 125.50, 0),
            (2, "Francisco Jiménez", 45.90, 1),
            (3, "Santiago Ramírez", 230.00, 2),
            (4, "Gonzalo Fernández", 89.95, 0),
            (5, "Almudena Ruiz", 150.00, 1),
            (6, "Dolores Mendoza", 65.50, 2),
            (7, "Elena Torres", 310.75, 0),
            (8, "Pablo Romero", 29.90, 1),
            (9, "Carmen Gil", 180.25, 2),
            (10, "Sonia López", 95.00, 0)
        ]

        conexion.executemany("""
            INSERT OR IGNORE INTO pedidos
            VALUES (?, ?, ?, ?)
        """, pedidos)


if __name__ == "__main__":
    main()