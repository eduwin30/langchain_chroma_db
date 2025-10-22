import os
from typing import List, Dict
from PyPDF2 import PdfReader

PDF_DIR = "productos_pdfs"
PDF_FILES = [
    os.path.join(PDF_DIR, "productos_cuadernos_folders_hojas.pdf"),
    os.path.join(PDF_DIR, "productos_lapiceros_lapices_colores.pdf"),
    os.path.join(PDF_DIR, "productos_papeleria.pdf"),
    os.path.join(PDF_DIR, "productos_cintas.pdf"),
    os.path.join(PDF_DIR, "productos_gomas_siliconas.pdf")
]

def extract_products_from_pdf(pdf_path: str) -> List[Dict]:
    products = []
    if not os.path.exists(pdf_path):
        return products
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    # Parsear productos por bloques
    blocks = text.split("Nombre:")
    for block in blocks[1:]:
        lines = block.strip().split("\n")
        nombre = lines[0].strip() if lines else ""
        marca = ""
        descripcion = ""
        precio = ""
        stock = ""
        categoria = ""
        for line in lines[1:]:
            if line.startswith("Marca:"):
                marca = line.replace("Marca:", "").strip()
            elif line.startswith("Descripción:"):
                descripcion = line.replace("Descripción:", "").strip()
            elif line.startswith("Precio:"):
                precio = line.replace("Precio: S/", "").strip()
            elif line.startswith("Stock:"):
                stock = line.replace("Stock:", "").strip()
            elif line.startswith("Categoría:"):
                categoria = line.replace("Categoría:", "").strip()
        if nombre:
            products.append({
                "nombre": nombre,
                "marca": marca,
                "descripcion": descripcion,
                "precio": precio,
                "stock": stock,
                "categoria": categoria
            })
    return products

def get_all_products() -> List[Dict]:
    all_products = []
    for pdf_file in PDF_FILES:
        all_products.extend(extract_products_from_pdf(pdf_file))
    return all_products
