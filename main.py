from sqlalchemy import create_engine, select 
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import os

from pedido import Pedido


def main():
    try:
        motor = create_engine("sqlite:///tienda.db")
        
        with Session(motor) as sesion:
            pedidos = sesion.scalars(select(Pedido)).all()
    
    except SQLAlchemyError as e:
        print(f"Error al conectar con la base de datos: {e}")
        return

    pdf = canvas.Canvas("pedidos.pdf", pagesize=A4)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 780, "Listado de pedidos")

    pdf.setFont("Helvetica", 12)
    y = 740

    for pedido in pedidos:
        pdf.drawString(
            50, y,
            f"{pedido.codigo} - {pedido.cliente} - {pedido.importe:.2f} €"
        )
        y -= 25

    pdf.save()
    os.startfile("pedidos.pdf")


if __name__ == "__main__":
    main()