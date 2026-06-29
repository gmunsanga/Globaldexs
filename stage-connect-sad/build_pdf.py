#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble les chapitres Markdown du SAD Stage Connect en un seul PDF."""

import os
import glob
import markdown
from xhtml2pdf import pisa

DOCS_DIR = os.path.join(os.path.dirname(__file__), "docs")
OUTPUT = os.path.join(os.path.dirname(__file__), "Stage_Connect_SAD.pdf")

CSS = """
@page { size: A4; margin: 2cm 1.8cm 2.2cm 1.8cm; @frame footer {
    -pdf-frame-content: footerContent; bottom: 1cm; height: 1cm; }
}
body { font-family: Helvetica, Arial, sans-serif; font-size: 10.5px;
    color: #222; line-height: 1.5; }
h1 { color: #0d3b66; font-size: 20px; border-bottom: 3px solid #1565C0;
    padding-bottom: 6px; margin-top: 18px; page-break-before: always; }
h2 { color: #1565C0; font-size: 15px; margin-top: 16px;
    border-left: 4px solid #F57C00; padding-left: 8px; }
h3 { color: #2E7D32; font-size: 12.5px; margin-top: 12px; }
p { margin: 5px 0; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9.5px; }
th { background-color: #1565C0; color: #fff; padding: 5px; text-align: left;
    border: 1px solid #0d3b66; }
td { padding: 5px; border: 1px solid #bbb; vertical-align: top; }
tr:nth-child(even) td { background-color: #f2f6fb; }
pre { background-color: #f4f4f4; border: 1px solid #ddd; border-left: 4px solid #1565C0;
    padding: 8px; font-family: Courier, monospace; font-size: 8.5px;
    white-space: pre-wrap; color: #111; }
code { font-family: Courier, monospace; background: #eef; padding: 1px 3px; }
blockquote { border-left: 4px solid #2E7D32; background: #f0f7f0;
    margin: 8px 0; padding: 6px 12px; color: #1b4d1b; }
ul, ol { margin: 5px 0 5px 18px; }
a { color: #1565C0; }
.footer { text-align: center; font-size: 8px; color: #888; }
"""



COVER_HTML = """
<div style="text-align:center; margin-top:120px;">
  <div style="font-size:14px; color:#1565C0; letter-spacing:3px;">
    SOFTWARE ARCHITECTURE DOCUMENT</div>
  <div style="font-size:48px; color:#0d3b66; font-weight:bold; margin-top:20px;">
    STAGE CONNECT</div>
  <div style="font-size:14px; color:#555; margin-top:14px;">
    Plateforme de mise en relation<br/>
    Etudiants &middot; Universites &middot; Entreprises</div>
  <div style="margin-top:60px; font-size:11px; color:#333;">
    <table style="width:60%; margin:0 auto; border:none;">
      <tr><td style="border:none;"><b>Version</b></td><td style="border:none;">1.0</td></tr>
      <tr><td style="border:none;"><b>Auteur</b></td><td style="border:none;">gmunsanga &mdash; L3 Informatique</td></tr>
      <tr><td style="border:none;"><b>Contexte</b></td><td style="border:none;">Soutenance &amp; Startup</td></tr>
      <tr><td style="border:none;"><b>Pays</b></td><td style="border:none;">Republique Democratique du Congo</td></tr>
      <tr><td style="border:none;"><b>Date</b></td><td style="border:none;">Juin 2026</td></tr>
    </table>
  </div>
  <div style="margin-top:90px; font-size:9px; color:#999;">
    Document de reference technique &mdash; Genere avec Kiro AI</div>
</div>
<div style="page-break-after: always;"></div>
"""

# Ordre des chapitres
FILES = [
    "01-presentation-projet.md", "02-besoins.md", "03-personas.md",
    "04-architecture-globale.md", "05-choix-technologiques.md",
    "06-backend-nestjs.md", "07-flutter.md", "08-nextjs.md",
    "09-base-de-donnees.md", "10-api-rest.md", "11-auth-roles.md",
    "12-paiement.md", "13-notifications.md", "14-stockage-fichiers.md",
    "15-temps-reel.md", "16-ia.md", "17-securite.md", "18-design-system.md",
    "19-uml.md", "20-deploiement.md", "21-tests.md", "22-roadmap.md",
    "23-conventions.md", "24-annexes.md",
]

TOC_ENTRIES = [
    "1. Presentation du projet", "2. Analyse des besoins",
    "3. Personas et cas d'utilisation", "4. Architecture globale",
    "5. Choix technologiques", "6. Architecture Backend NestJS",
    "7. Architecture Flutter", "8. Architecture Next.js",
    "9. Modelisation de la base de donnees", "10. API REST",
    "11. Authentification et roles", "12. Module de paiement",
    "13. Notifications", "14. Stockage des fichiers",
    "15. Temps reel (WebSocket)", "16. Architecture IA",
    "17. Securite", "18. Design System", "19. Diagrammes UML",
    "20. Deploiement (Docker/CI-CD)", "21. Strategie de tests",
    "22. Roadmap", "23. Conventions & Git Flow", "24. Annexes techniques",
]



def build_toc():
    rows = "".join(
        f'<tr><td style="border:none; padding:3px 0;">{e}</td></tr>'
        for e in TOC_ENTRIES
    )
    return (
        '<h1 style="page-break-before: avoid;">Table des matieres</h1>'
        f'<table style="border:none; font-size:11px;">{rows}</table>'
        '<div style="page-break-after: always;"></div>'
    )


def md_to_html(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return markdown.markdown(
        text, extensions=["tables", "fenced_code", "toc", "sane_lists"]
    )


def main():
    body_parts = [COVER_HTML, build_toc()]
    for fname in FILES:
        fpath = os.path.join(DOCS_DIR, fname)
        if os.path.exists(fpath):
            body_parts.append(md_to_html(fpath))
        else:
            print(f"AVERTISSEMENT: fichier manquant {fname}")

    footer = ('<div id="footerContent" class="footer">'
              'Stage Connect &mdash; Software Architecture Document v1.0 '
              '&mdash; <pdf:pagenumber>/<pdf:pagecount></div>')

    html = (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head>"
            f"<body>{footer}{''.join(body_parts)}</body></html>")

    with open(OUTPUT, "wb") as out:
        result = pisa.CreatePDF(html, dest=out, encoding="utf-8")

    if result.err:
        print(f"ERREUR lors de la generation du PDF ({result.err} erreurs)")
    else:
        size = os.path.getsize(OUTPUT) / 1024
        print(f"PDF genere: {OUTPUT} ({size:.1f} KB)")


if __name__ == "__main__":
    main()
