"""Genera sitemap-forticem.xml (URLs + imágenes) y sitemap.xml (índice).

robots.txt apunta a sitemap-forticem.xml; sitemap.xml queda como índice que
remite al mismo archivo, para que ambas rutas nunca vuelvan a divergir.
Actualiza LASTMOD de una página cuando cambie su contenido y ejecuta:

    python scripts/generate-sitemap.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://forticemgroup.com"
IMG = f"{SITE}/assets/images"

PAGES = [
    ("/", "2026-12-10", [
        f"{IMG}/social/forticem-og-v2.jpg",
        f"{IMG}/deliveries/separadores-juliaca-v1.jpeg",
        f"{IMG}/deliveries/block-grass-camioneta-v1.jpeg",
        f"{IMG}/operations/planta-ventanilla.webp",
    ]),
    ("/productos/block-grass/", "2026-12-10", [
        f"{IMG}/products/block-michi-studio-v3.png",
        f"{IMG}/products/block-grass-tipo-8-reference.png",
        f"{IMG}/block-grass-entregas/entrega-trailer.jpeg",
    ]),
    ("/productos/separadores-concreto/", "2026-12-10", [
        f"{IMG}/products/separadores-concreto-studio-v2.png",
        f"{IMG}/deliveries/separadores-ica-v1.jpeg",
        f"{IMG}/deliveries/separadores-juliaca-v1.jpeg",
    ]),
    ("/productos/king-block/", "2026-12-10", [f"{IMG}/products/king-block-familia-studio-v1.png"]),
    ("/productos/adoquines/", "2026-12-10", [f"{IMG}/products/adoquines-colores-studio-v1.png"]),
    ("/productos/escantillones/", "2026-12-10", [f"{IMG}/products/escantillones-studio-v2.png"]),
    ("/aditivos/flow/", "2026-12-10", [f"{IMG}/products/aditivos-forticem-familia-studio-v1.png"]),
    ("/aditivos/flow-plus/", "2026-12-10", []),
    ("/aditivos/cure/", "2026-12-10", []),
    ("/aditivos/fast/", "2026-12-10", []),
    ("/aditivos/release/", "2026-12-10", []),
    ("/aditivos/seal/", "2026-12-10", []),
]


def main() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    ]
    for path, lastmod, images in PAGES:
        lines += ["  <url>", f"    <loc>{escape(SITE + path)}</loc>", f"    <lastmod>{lastmod}</lastmod>"]
        lines += [f"    <image:image><image:loc>{escape(src)}</image:loc></image:image>" for src in images]
        lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap-forticem.xml").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    newest = max(lastmod for _path, lastmod, _images in PAGES)
    index = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        "  <sitemap>",
        f"    <loc>{SITE}/sitemap-forticem.xml</loc>",
        f"    <lastmod>{newest}</lastmod>",
        "  </sitemap>",
        "</sitemapindex>",
    ]
    (ROOT / "sitemap.xml").write_text("\n".join(index) + "\n", encoding="utf-8", newline="\n")
    print(f"OK {len(PAGES)} URLs")


if __name__ == "__main__":
    main()
