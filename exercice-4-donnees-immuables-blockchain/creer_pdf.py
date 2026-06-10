"""
Cree le fichier PDF de l'exercice : "Hello from <Samuel Theytaz> to blockchain".

A lancer une seule fois pour generer le PDF. Ce PDF sera ensuite hashe puis
publie sur GitHub, et son hash sera enregistre dans la blockchain.

Samuel Theytaz - Module Blockchain
"""

from fpdf import FPDF

NOM_ETUDIANT = "Samuel Theytaz"
FICHIER_PDF = "samuel_theytaz.pdf"

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=16)
pdf.cell(0, 10, f"Hello from {NOM_ETUDIANT} to blockchain")
pdf.output(FICHIER_PDF)

print(f"PDF créé : {FICHIER_PDF}")
