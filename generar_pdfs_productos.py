from fpdf import FPDF
import os
import random

# Carpeta destino para los PDFs
PDF_DIR = "productos_pdfs"
os.makedirs(PDF_DIR, exist_ok=True)

def stock():
    return random.randint(0, 50)

pdfs = [
    {
        "filename": "productos_cuadernos_folders_hojas.pdf",
        "title": "Cuadernos, Folders y Hojas",
        "productos": [
            {"nombre": "Cuaderno A4 Liso", "marca": "Stanford", "descripcion": "Cuaderno tamaño A4 de 100 hojas, papel bond, tapa dura.", "precio": "12.50", "stock": stock(), "categoria": "Cuadernos"},
            {"nombre": "Cuaderno A4 Liso", "marca": "Artesco", "descripcion": "Cuaderno A4 liso, 80 hojas, tapa flexible.", "precio": "10.90", "stock": stock(), "categoria": "Cuadernos"},
            {"nombre": "Cuaderno A4 Cuadriculado", "marca": "Stanford", "descripcion": "Cuaderno tamaño A4 de 80 hojas, cuadriculado.", "precio": "13.00", "stock": stock(), "categoria": "Cuadernos"},
            {"nombre": "Cuaderno A4 Cuadriculado", "marca": "Norma", "descripcion": "Cuaderno A4 cuadriculado, 100 hojas, tapa dura.", "precio": "14.50", "stock": stock(), "categoria": "Cuadernos"},
            {"nombre": "Folder Manila", "marca": "Artesco", "descripcion": "Folder tamaño carta, color manila.", "precio": "1.00", "stock": stock(), "categoria": "Folders"},
            {"nombre": "Folder Plástico", "marca": "Stanford", "descripcion": "Folder plástico con broche, varios colores.", "precio": "2.50", "stock": stock(), "categoria": "Folders"},
            {"nombre": "Hojas Bond A4 (100)", "marca": "Double A", "descripcion": "Paquete de 100 hojas bond blancas A4.", "precio": "7.00", "stock": stock(), "categoria": "Hojas"},
            {"nombre": "Hojas Bond A4 (100)", "marca": "Chamex", "descripcion": "Paquete de 100 hojas bond A4, alta blancura.", "precio": "7.50", "stock": stock(), "categoria": "Hojas"},
            {"nombre": "Hojas de Color A4 (50)", "marca": "Artesco", "descripcion": "Paquete de 50 hojas de color surtido.", "precio": "8.50", "stock": stock(), "categoria": "Hojas"},
        ]
    },
    {
        "filename": "productos_lapiceros_lapices_colores.pdf",
        "title": "Lapiceros, Lápices, Plumones y Colores",
        "productos": [
            {"nombre": "Lapicero Azul", "marca": "Bic", "descripcion": "Lapicero de tinta azul, punta fina.", "precio": "1.20", "stock": stock(), "categoria": "Lapiceros"},
            {"nombre": "Lapicero Azul", "marca": "Faber-Castell", "descripcion": "Lapicero azul, cuerpo transparente.", "precio": "1.50", "stock": stock(), "categoria": "Lapiceros"},
            {"nombre": "Lapicero Negro", "marca": "Pilot", "descripcion": "Lapicero de tinta negra, punta media.", "precio": "2.00", "stock": stock(), "categoria": "Lapiceros"},
            {"nombre": "Lápiz 2B", "marca": "Faber-Castell", "descripcion": "Lápiz de grafito 2B, madera natural.", "precio": "0.80", "stock": stock(), "categoria": "Lápices"},
            {"nombre": "Lápiz HB", "marca": "Artesco", "descripcion": "Lápiz HB, cuerpo amarillo.", "precio": "0.70", "stock": stock(), "categoria": "Lápices"},
            {"nombre": "Plumones x12", "marca": "Faber-Castell", "descripcion": "Set de 12 plumones de colores, lavables.", "precio": "18.00", "stock": stock(), "categoria": "Plumones"},
            {"nombre": "Plumones x12", "marca": "Artesco", "descripcion": "Set de 12 plumones, colores intensos.", "precio": "16.50", "stock": stock(), "categoria": "Plumones"},
            {"nombre": "Colores x24", "marca": "Prismacolor", "descripcion": "Caja de 24 colores de madera, alta calidad.", "precio": "25.00", "stock": stock(), "categoria": "Colores"},
            {"nombre": "Colores x12", "marca": "Faber-Castell", "descripcion": "Caja de 12 colores de madera.", "precio": "12.00", "stock": stock(), "categoria": "Colores"},
        ]
    },
    {
        "filename": "productos_papeleria.pdf",
        "title": "Papelería Variada",
        "productos": [
            {"nombre": "Papelote Blanco", "marca": "Artesco", "descripcion": "Papelote tamaño grande, color blanco.", "precio": "2.50", "stock": stock(), "categoria": "Papelote"},
            {"nombre": "Cartulina Blanca", "marca": "Stanford", "descripcion": "Cartulina tamaño A4, color blanco, 180g.", "precio": "0.60", "stock": stock(), "categoria": "Cartulinas"},
            {"nombre": "Cartulina de Color", "marca": "Stanford", "descripcion": "Cartulina tamaño A4, colores surtidos.", "precio": "0.80", "stock": stock(), "categoria": "Cartulinas"},
            {"nombre": "Cartulina de Color", "marca": "Artesco", "descripcion": "Cartulina de colores vivos, tamaño A4.", "precio": "0.90", "stock": stock(), "categoria": "Cartulinas"},
            {"nombre": "Papel Crepé", "marca": "Artesco", "descripcion": "Papel crepé de colores, rollo de 2m.", "precio": "1.50", "stock": stock(), "categoria": "Papel Crepé"},
            {"nombre": "Microporoso", "marca": "Artesco", "descripcion": "Lámina de microporoso, varios colores.", "precio": "2.00", "stock": stock(), "categoria": "Microporoso"},
            {"nombre": "Microporoso", "marca": "Stanford", "descripcion": "Microporoso escolar, colores surtidos.", "precio": "2.20", "stock": stock(), "categoria": "Microporoso"},
        ]
    },
    {
        "filename": "productos_cintas.pdf",
        "title": "Cintas y Adhesivos",
        "productos": [
            {"nombre": "Cinta Masking Tape", "marca": "Artesco", "descripcion": "Cinta masking tape de 1 pulgada, 40m.", "precio": "3.00", "stock": stock(), "categoria": "Cintas"},
            {"nombre": "Cinta Masking Tape", "marca": "3M", "descripcion": "Cinta masking tape profesional, 40m.", "precio": "4.00", "stock": stock(), "categoria": "Cintas"},
            {"nombre": "Cinta de Embalaje", "marca": "Artesco", "descripcion": "Cinta adhesiva para embalaje, 50m.", "precio": "4.50", "stock": stock(), "categoria": "Cintas"},
            {"nombre": "Cinta de Embalaje", "marca": "3M", "descripcion": "Cinta de embalaje extra fuerte, 50m.", "precio": "5.20", "stock": stock(), "categoria": "Cintas"},
            {"nombre": "Cinta Doble Faz", "marca": "Artesco", "descripcion": "Cinta adhesiva doble faz, 10m.", "precio": "5.00", "stock": stock(), "categoria": "Cintas"},
        ]
    },
    {
        "filename": "productos_gomas_siliconas.pdf",
        "title": "Gomas y Siliconas",
        "productos": [
            {"nombre": "Goma en Barra", "marca": "UHU", "descripcion": "Pegamento en barra de 21g, no tóxico.", "precio": "4.00", "stock": stock(), "categoria": "Gomas"},
            {"nombre": "Goma en Barra", "marca": "Artesco", "descripcion": "Goma en barra escolar, 21g.", "precio": "3.50", "stock": stock(), "categoria": "Gomas"},
            {"nombre": "Goma Líquida", "marca": "Pelikan", "descripcion": "Goma líquida de 40ml.", "precio": "2.50", "stock": stock(), "categoria": "Gomas"},
            {"nombre": "Silicona Líquida", "marca": "Artesco", "descripcion": "Silicona líquida de 60ml.", "precio": "6.00", "stock": stock(), "categoria": "Siliconas"},
            {"nombre": "Silicona en Barra", "marca": "Stanford", "descripcion": "Barra de silicona para pistola, 10cm.", "precio": "1.00", "stock": stock(), "categoria": "Siliconas"},
        ]
    }
]

def crear_pdf(filename, title, productos):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, title, ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "", 12)
    for prod in productos:
        pdf.cell(0, 10, f"Nombre: {prod['nombre']}", ln=True)
        pdf.cell(0, 8, f"Marca: {prod['marca']}", ln=True)
        pdf.cell(0, 8, f"Descripción: {prod['descripcion']}", ln=True)
        pdf.cell(0, 8, f"Precio: S/ {prod['precio']}", ln=True)
        pdf.cell(0, 8, f"Stock: {prod['stock']}", ln=True)
        pdf.cell(0, 8, f"Categoría: {prod['categoria']}", ln=True)
        pdf.ln(5)
    pdf.output(filename)

if __name__ == "__main__":
    for pdfinfo in pdfs:
        path = os.path.join(PDF_DIR, pdfinfo["filename"])
        crear_pdf(path, pdfinfo["title"], pdfinfo["productos"])
    print("PDFs de productos generados correctamente en la carpeta productos_pdfs/.")
