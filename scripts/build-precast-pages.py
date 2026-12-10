"""Genera las fichas de King Block, Adoquines y Escantillones.

Los datos provienen de las fichas técnicas oficiales (assets/documents) y de la
lista de precios de escantillones. La cabecera de navegación se toma de la
ficha de separadores para que todas las páginas de producto compartan el mismo
header. Ejecutar desde la raíz del proyecto:

    python scripts/build-precast-pages.py
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://forticemgroup.com"
ORG_ID = f"{SITE}/#organization"
VERSION = "20261210-15"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def shared_header() -> str:
    source = (ROOT / "productos/separadores-concreto/index.html").read_text(encoding="utf-8")
    start = source.index('    <a class="skip-link"')
    end = source.index('    <main id="contenido">')
    return source[start:end]


def json_ld(graph: list[dict]) -> str:
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)
    return "\n".join("      " + line for line in data.splitlines())


def breadcrumb(url: str, name: str) -> dict:
    return {
        "@type": "BreadcrumbList",
        "@id": f"{url}#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url},
        ],
    }


def webpage(url: str, title: str, description: str, image: str) -> dict:
    return {
        "@type": "WebPage",
        "@id": f"{url}#webpage",
        "url": url,
        "name": title,
        "description": description,
        "inLanguage": "es-PE",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "publisher": {"@id": ORG_ID},
        "breadcrumb": {"@id": f"{url}#breadcrumb"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": image, "width": 1080, "height": 1080},
    }


def spec_rows(rows: list[tuple[str, str]]) -> str:
    return "\n".join(
        f"                <div><dt>{esc(label)}</dt><dd>{esc(value)}</dd></div>" for label, value in rows
    )


def render(page: dict) -> str:
    url = f"{SITE}/productos/{page['slug']}/"
    image_base = f"assets/images/products/{page['image']}"
    og_image = f"{SITE}/{image_base}.png"
    facts = "\n".join(
        f"              <div><dt>{esc(value)}</dt><dd>{esc(label)}</dd></div>" for value, label in page["facts"]
    )
    nav = "".join(f'<a href="#{anchor}">{esc(label)}</a>' for anchor, label in page["nav"])
    download = ""
    if page.get("sheet"):
        download = (
            f'            <a class="separator-download" href="../../assets/documents/{page["sheet"]}" download>\n'
            f'              Descargar ficha técnica PDF <span aria-hidden="true">↓</span>\n'
            f"            </a>\n"
        )
    graph = [breadcrumb(url, page["name"]), webpage(url, page["title"], page["description"], og_image)]
    graph.extend(page.get("extra_ld", []))

    return f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="description" content="{esc(page['description'])}" />
    <meta name="theme-color" content="#04142F" />
    <title>{esc(page['title'])}</title>
    <link rel="canonical" href="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="FORTICEM" />
    <meta property="og:locale" content="es_PE" />
    <meta property="og:title" content="{esc(page['title'])}" />
    <meta property="og:description" content="{esc(page['description'])}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{og_image}" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1080" />
    <meta property="og:image:height" content="1080" />
    <meta property="og:image:alt" content="{esc(page['image_alt'])}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(page['title'])}" />
    <meta name="twitter:description" content="{esc(page['description'])}" />
    <meta name="twitter:image" content="{og_image}" />
    <link rel="icon" type="image/svg+xml" href="../../assets/brand/favicon.svg" />
    <link rel="apple-touch-icon" href="../../assets/brand/apple-touch-icon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="../../styles.css?v={VERSION}" />
    <link rel="stylesheet" href="../../assets/product-header.css?v=20260921-1" />
    <link rel="stylesheet" href="../separadores-concreto/separator-page.css?v=20260925-policy1" />
    <link rel="stylesheet" href="../precast-page.css?v={VERSION}" />
    <script type="module" src="../../assets/vendor/model-viewer.min.js"></script>
    <script type="module" src="../../assets/product-header.js?v={VERSION}"></script>
    <script type="module" src="../precast-page.js?v={VERSION}"></script>
    <script type="application/ld+json">
{json_ld(graph)}
    </script>
  </head>
  <body class="separator-page product-page precast-page" data-product-name="{esc(page['name'])}">
{shared_header()}    <main id="contenido">
      <nav class="product-section-nav" aria-label="Secciones de {esc(page['name'])}">
        <div class="container product-section-nav__inner"><span>{esc(page['name'])}</span>{nav}<a href="../../#productos">Catálogo completo ↗</a></div>
      </nav>
      <section class="separator-hero" aria-labelledby="precast-title">
        <div class="separator-hero__grid container">
          <div class="separator-hero__copy">
            <span class="separator-eyebrow"><i aria-hidden="true"></i> {esc(page['eyebrow'])}</span>
            <h1 id="precast-title">{page['h1']}</h1>
            <p>{esc(page['lead'])}</p>
            <div class="separator-hero__actions">
              <a class="hero__primary" href="#{page['nav'][0][0]}">{esc(page['primary_cta'])} <span aria-hidden="true">↓</span></a>
              <a class="hero__secondary" data-quote="{esc(page['quote'])}" href="../../#cotizacion">Cotizar {esc(page['short'])} <span aria-hidden="true">↗</span></a>
            </div>
{download}            <dl class="separator-hero__facts">
{facts}
            </dl>
          </div>

          <figure class="separator-hero__model">
            <model-viewer
              src="../../assets/models/{page['model']['src']}"
              poster="../../{image_base}.webp"
              alt="{esc(page['model']['alt'])}"
              camera-controls
              auto-rotate
              auto-rotate-delay="0"
              rotation-per-second="7deg"
              camera-orbit="{page['model']['orbit']}"
              shadow-intensity="1.1"
              shadow-softness="0.88"
              environment-image="neutral"
              exposure="1.02"
              interaction-prompt="none"
              loading="eager"
              reveal="auto"
            ></model-viewer>
            <figcaption><span>Modelo interactivo</span><small>Arrastra para inspeccionar</small></figcaption>
          </figure>
        </div>
      </section>
{page['body']}
      <section class="separator-process" aria-labelledby="process-title">
        <div class="container">
          <header class="separator-section-heading separator-section-heading--light">
            <span>Cómo cotizar</span>
            <div>
              <h2 id="process-title">De la especificación al pedido.</h2>
              <p>Con tres datos preparamos una cotización precisa y coordinamos el despacho.</p>
            </div>
          </header>
          <ol class="separator-process__steps">
{page['steps']}
          </ol>
        </div>
      </section>

      <section class="separator-final-cta precast-final-cta" aria-labelledby="precast-cta-title">
        <div class="container">
          <span>{esc(page['name'])} FORTICEM</span>
          <h2 id="precast-cta-title">{esc(page['cta_title'])}</h2>
          <a class="hero__primary" data-quote="{esc(page['quote'])}" href="../../#cotizacion">Solicitar cotización <span aria-hidden="true">↗</span></a>
        </div>
      </section>
    </main>
  </body>
</html>
"""


def steps(items: list[tuple[str, str]]) -> str:
    return "\n".join(
        f'            <li><span>0{index}</span><strong>{esc(title)}</strong><p>{esc(text)}</p></li>'
        for index, (title, text) in enumerate(items, start=1)
    )


# --------------------------------------------------------------------------
# King Block
# --------------------------------------------------------------------------
KING_VARIANTS = [
    {
        "id": "p9",
        "name": "King Block P9",
        "size": "9 × 19 × 39 cm",
        "sheet": "ficha-tecnica-king-block-p9.pdf",
        "summary": "Bloque de concreto hueco para muros de menor espesor.",
        "rows": [
            ("Entero", "90 × 190 × 390 mm"),
            ("Medio", "90 × 190 × 190 mm"),
            ("Vacíos", "33 %"),
            ("Peso por unidad", "10.4 kg"),
            ("Peso del muro", "138 kg/m² sin concreto líquido"),
            ("Acabado", "Liso normal"),
            ("Resistencia al fuego", "Rf > 120′ parcialmente relleno con tarrajeo de 10 mm · Rf = 120′ totalmente relleno"),
            ("Aislamiento acústico", "45 dBA parcialmente relleno · 47 dBA totalmente relleno"),
            ("Norma", "NTP 399.600 y E.070 del RNE"),
        ],
    },
    {
        "id": "p12",
        "name": "King Block P12",
        "size": "12 × 19 × 39 cm",
        "sheet": "ficha-tecnica-king-block-p12.pdf",
        "summary": "Bloque intermedio para albañilería armada.",
        "rows": [
            ("Entero", "120 × 190 × 390 mm"),
            ("Medio", "120 × 190 × 190 mm"),
            ("Vacíos", "41.5 %"),
            ("Peso por unidad", "11.8 ± 0.3 kg"),
            ("Peso del muro", "158 kg/m² sin concreto líquido"),
            ("Acabado", "Liso y texturado"),
            ("Resistencia al fuego", "Rf = 185′ totalmente lleno"),
            ("Aislamiento acústico", "49 dBA parcialmente relleno · 52 dBA totalmente relleno"),
            ("Norma", "E.070 de albañilería del RNE · Clase P"),
        ],
    },
    {
        "id": "p14",
        "name": "King Block P14",
        "size": "14 × 19 × 39 cm",
        "sheet": "ficha-tecnica-king-block-p14.pdf",
        "summary": "Bloque de mayor espesor, con pieza esquinera.",
        "rows": [
            ("Entero", "140 × 190 × 390 mm"),
            ("Medio", "140 × 190 × 190 mm"),
            ("Esquinero", "140/190 × 190 × 390 mm"),
            ("Vacíos", "46.5 %"),
            ("Peso por unidad", "12.5 kg"),
            ("Peso del muro", "168 kg/m² sin concreto líquido"),
            ("Acabado", "Liso y texturado"),
            ("Resistencia al fuego", "Rf > 120′ parcialmente relleno con tarrajeo de 10 mm · Rf > 120′ totalmente relleno"),
            ("Aislamiento acústico", "47 dBA parcialmente relleno · 51 dBA totalmente relleno"),
            ("Norma", "NTP 399.602 y E.070 del RNE"),
        ],
    },
]


def variant_cards(variants: list[dict]) -> str:
    cards = []
    for variant in variants:
        cards.append(
            f"""          <article class="precast-variant" id="{variant['id']}">
            <header>
              <span>{esc(variant['size'])}</span>
              <h3>{esc(variant['name'])}</h3>
              <p>{esc(variant['summary'])}</p>
            </header>
            <dl class="precast-spec-list">
{spec_rows(variant['rows'])}
            </dl>
            <footer>
              <a data-quote="Hola FORTICEM, quiero cotizar {esc(variant['name'])} ({esc(variant['size'])}).&#10;Cantidad: &#10;Distrito o destino: " href="../../#cotizacion">Cotizar {esc(variant['name'])} <span aria-hidden="true">↗</span></a>
              <a class="precast-variant__sheet" href="../../assets/documents/{variant['sheet']}" download>Ficha PDF <span aria-hidden="true">↓</span></a>
            </footer>
          </article>"""
        )
    return "\n".join(cards)


KING_COMMON = [
    ("Tipo de unidad", "Bloque de concreto hueco"),
    ("Resistencia a la compresión", "≥ 9.0 MPa (área bruta)"),
    ("Absorción", "< 7 % del peso seco"),
    ("Densidad", "> 2100 kg/m³"),
    ("Variación dimensional", "± 1.0 mm en ancho, alto y largo"),
    ("Rendimiento", "12.5 und/m²"),
    ("Color", "Gris natural; otros colores bajo pedido según cantidad"),
]

king_body = f"""
      <section class="separator-measures precast-section" id="variantes" aria-labelledby="variants-title">
        <div class="container">
          <header class="separator-section-heading">
            <span>01 / Variantes</span>
            <div>
              <h2 id="variants-title">Tres espesores para cada muro.</h2>
              <p>Los tres bloques comparten altura y largo modular (19 × 39 cm) y se diferencian por su ancho. Elige el espesor que indique el plano de arquitectura o estructuras.</p>
            </div>
          </header>
          <div class="precast-variants">
{variant_cards(KING_VARIANTS)}
          </div>
        </div>
      </section>

      <section class="separator-performance precast-common" id="especificaciones" aria-labelledby="common-title">
        <div class="container separator-performance__grid">
          <div class="separator-performance__claim">
            <span>02 / Común a la familia</span>
            <p class="separator-performance__metric"><strong>12.5</strong><em>und/m²</em></p>
            <h2 id="common-title">Rendimiento modular.</h2>
            <p>Todos los King Block rinden <strong>12.5 unidades por metro cuadrado</strong> de muro, con resistencia a la compresión igual o mayor a 9.0 MPa según sus fichas técnicas.</p>
          </div>
          <dl class="precast-spec-list precast-spec-list--dark">
{spec_rows(KING_COMMON)}
          </dl>
        </div>
      </section>
"""

KING = {
    "slug": "king-block",
    "name": "King Block",
    "short": "King Block",
    "title": "King Block P9, P12 y P14: bloques de concreto | FORTICEM",
    "description": "Bloques de concreto King Block P9, P12 y P14 de 19 × 39 cm: ≥ 9.0 MPa, 12.5 und/m² y fichas técnicas descargables. Cotiza con entrega en Lima y Callao.",
    "image": "king-block-familia-studio-v1",
    "image_alt": "Familia de bloques King Block FORTICEM P9, P12 y P14",
    "eyebrow": "Prefabricados / Bloques",
    "h1": "King<br />Block.",
    "lead": "Bloques de concreto huecos en tres anchos —9, 12 y 14 cm— para albañilería armada. Fabricados en Ventanilla, con fichas técnicas por variante.",
    "primary_cta": "Ver variantes",
    "quote": "Hola FORTICEM, quiero cotizar King Block.\nVariante (P9, P12 o P14): \nCantidad: \nDistrito o destino: ",
    "facts": [("≥ 9.0 MPa", "Resistencia a compresión"), ("12.5 und/m²", "Rendimiento"), ("P9 · P12 · P14", "Variantes")],
    "nav": [("variantes", "Variantes"), ("especificaciones", "Especificaciones")],
    "sheet": None,
    "model": {"src": "king-block-familia-v1.glb", "alt": "Modelo 3D de los bloques King Block P9, P12 y P14", "orbit": "35deg 66deg 118%"},
    "body": king_body,
    "steps": steps([
        ("Elige la variante", "Confirma el ancho del bloque según el plano: P9, P12 o P14."),
        ("Calcula la cantidad", "Multiplica el área de muro por 12.5 und/m² y suma medios y esquineros."),
        ("Indica el destino", "Coordinamos disponibilidad y entrega en obra según la ubicación."),
    ]),
    "cta_title": "Indica variante, metraje y ubicación.",
}

# --------------------------------------------------------------------------
# Adoquines
# --------------------------------------------------------------------------
PAVER_THICKNESS = [
    ("4", "Tipo I", "30 MPa · 300 kg/cm²", "1.8 – 1.9 kg", "Tránsito peatonal"),
    ("6", "Tipo II", "31 MPa · 320 kg/cm²", "2.8 – 2.9 kg", "Tránsito vehicular ligero"),
    ("8", "Tipo II", "37 MPa · 380 kg/cm²", "3.5 – 3.7 kg", "Tránsito vehicular ligero"),
]

paver_cards = "\n".join(
    f"""            <article class="precast-thickness">
              <p class="precast-thickness__value"><strong>{value}</strong><span>cm de espesor</span></p>
              <dl class="precast-spec-list">
                <div><dt>Clasificación</dt><dd>{kind}</dd></div>
                <div><dt>Resistencia</dt><dd>{strength}</dd></div>
                <div><dt>Peso por unidad</dt><dd>{weight}</dd></div>
                <div><dt>Uso orientativo</dt><dd>{use}</dd></div>
              </dl>
              <a data-quote="Hola FORTICEM, quiero cotizar adoquines de {value} cm.&#10;Color: &#10;Metraje (m²): &#10;Distrito o destino: " href="../../#cotizacion">Cotizar {value} cm <span aria-hidden="true">↗</span></a>
            </article>"""
    for value, kind, strength, weight, use in PAVER_THICKNESS
)

PAVER_COLORS = [("Rojo", "#9d3b2e"), ("Natural", "#b9b6ae"), ("Amarillo", "#c9a24a"), ("Negro", "#34373b")]
paver_swatches = "\n".join(
    f'              <li><i style="--swatch: {color}" aria-hidden="true"></i><span>{name}</span></li>'
    for name, color in PAVER_COLORS
)

PAVER_COMMON = [
    ("Formato", "Rectangular · 20 × 10 cm"),
    ("Rendimiento", "50 und/m²"),
    ("Absorción", "< 5 % del peso seco"),
    ("Densidad", "> 2100 kg/m³"),
    ("Variación dimensional", "± 1.6 mm en largo y ancho · ± 3.2 mm en alto"),
    ("Norma", "NTP 399.611 · Adoquines de concreto para pavimentos"),
]

paver_body = f"""
      <section class="separator-measures precast-section" id="espesores" aria-labelledby="thickness-title">
        <div class="container">
          <header class="separator-section-heading">
            <span>01 / Espesores</span>
            <div>
              <h2 id="thickness-title">Elige por tipo de tránsito.</h2>
              <p>Un mismo formato de 20 × 10 cm en tres espesores. La resistencia a la compresión aumenta con el espesor, según la ficha técnica FT001.</p>
            </div>
          </header>
          <div class="precast-thickness-grid">
{paver_cards}
          </div>
          <p class="separator-technical-note"><strong>Referencia de orientación:</strong> la clasificación por tipo de tránsito sigue la NTP 399.611. Valida el espesor con el diseño del pavimento.</p>
        </div>
      </section>

      <section class="separator-performance precast-common" id="colores" aria-labelledby="colors-title">
        <div class="container separator-performance__grid">
          <div class="separator-performance__claim">
            <span>02 / Colores y usos</span>
            <p class="separator-performance__metric"><strong>50</strong><em>und/m²</em></p>
            <h2 id="colors-title">Cuatro colores, un formato.</h2>
            <p>Disponibles en <strong>rojo, natural, amarillo y negro</strong> para veredas, plazas, parques, bulevares, estacionamientos y accesos vehiculares.</p>
            <ul class="precast-swatches" aria-label="Colores disponibles">
{paver_swatches}
            </ul>
          </div>
          <dl class="precast-spec-list precast-spec-list--dark">
{spec_rows(PAVER_COMMON)}
          </dl>
        </div>
      </section>
"""

PAVERS = {
    "slug": "adoquines",
    "name": "Adoquines",
    "short": "adoquines",
    "title": "Adoquines de concreto 4, 6 y 8 cm en Lima | FORTICEM",
    "description": "Adoquines de concreto 20 × 10 cm en 4, 6 y 8 cm, hasta 37 MPa, NTP 399.611. Colores rojo, natural, amarillo y negro; 50 und/m². Cotiza para Lima y Callao.",
    "image": "adoquines-colores-studio-v1",
    "image_alt": "Adoquines de concreto FORTICEM en varios colores",
    "eyebrow": "Prefabricados / Pavimentos",
    "h1": "Adoquines<br />de concreto.",
    "lead": "Adoquines rectangulares de 20 × 10 cm en espesores de 4, 6 y 8 cm, fabricados según la NTP 399.611 para pavimentos peatonales y vehiculares.",
    "primary_cta": "Ver espesores",
    "quote": "Hola FORTICEM, quiero cotizar adoquines de concreto.\nEspesor (4, 6 u 8 cm): \nColor: \nMetraje (m²): \nDistrito o destino: ",
    "facts": [("Hasta 37 MPa", "Espesor de 8 cm"), ("50 und/m²", "Rendimiento"), ("4 colores", "Rojo · natural · amarillo · negro")],
    "nav": [("espesores", "Espesores"), ("colores", "Colores y usos")],
    "sheet": "ficha-tecnica-adoquines-concreto.pdf",
    "model": {"src": "adoquines-familia-v1.glb", "alt": "Modelo 3D de adoquines de concreto FORTICEM", "orbit": "36deg 66deg 110%"},
    "body": paver_body,
    "steps": steps([
        ("Define el tránsito", "Peatonal o vehicular: determina el espesor del adoquín."),
        ("Calcula el metraje", "Multiplica los m² del área por 50 und/m² y elige el color."),
        ("Indica el destino", "Coordinamos disponibilidad y entrega según la ubicación de la obra."),
    ]),
    "cta_title": "Indica espesor, color y metraje.",
}

# --------------------------------------------------------------------------
# Escantillones
# --------------------------------------------------------------------------
GAUGE_PRICES = {
    "Estándar": [
        ("10", 92, 830), ("15", 106, 968), ("20", 120, 1106), ("25", 135, 1244), ("30", 177, 1590),
        ("35", 248, 2281), ("40", 282, 2488), ("45", 310, 2766), ("50", 409, 3456),
    ],
    "5 × 5 cm": [
        ("40", 453, 4147), ("45", 524, 4838), ("50", 595, 5529), ("55", 666, 6220), ("60", 737, 6912),
        ("70", 1062, 9676),
    ],
}


def money(value: int) -> str:
    return f"S/ {value:,.2f}"


def price_table(title: str, rows: list[tuple[str, int, int]]) -> str:
    body = "\n".join(
        f"""                <tr>
                  <th scope="row">{size} cm</th>
                  <td>{money(hundred)}</td>
                  <td>{money(thousand)}</td>
                  <td><a data-quote="Hola FORTICEM, quiero cotizar escantillones {esc(title)} de {size} cm.&#10;Precio publicado por ciento: {money(hundred)}&#10;Cantidad: &#10;Distrito o destino: " href="../../#cotizacion" aria-label="Cotizar escantillón {esc(title)} de {size} cm">Cotizar <span aria-hidden="true">↗</span></a></td>
                </tr>"""
        for size, hundred, thousand in rows
    )
    return f"""            <div class="precast-price-table">
              <h3>Escantillón {esc(title)}</h3>
              <table>
                <thead><tr><th scope="col">Medida</th><th scope="col">Ciento</th><th scope="col">Millar</th><th scope="col"><span class="visually-hidden">Acción</span></th></tr></thead>
                <tbody>
{body}
                </tbody>
              </table>
            </div>"""


gauge_body = f"""
      <section class="separator-measures precast-section" id="precios" aria-labelledby="prices-title">
        <div class="container">
          <header class="separator-section-heading">
            <span>01 / Medidas y precios</span>
            <div>
              <h2 id="prices-title">Precios por ciento y millar.</h2>
              <p>Dos líneas de escantillones de concreto: la estándar, de 10 a 50 cm, y la de sección 5 × 5 cm, de 40 a 70 cm. Elige la medida y cotiza directamente por WhatsApp.</p>
            </div>
          </header>
          <div class="precast-price-grid">
{price_table("Estándar", GAUGE_PRICES["Estándar"])}
{price_table("5 × 5 cm", GAUGE_PRICES["5 × 5 cm"])}
          </div>
          <aside class="separator-volume-callout" aria-label="Condiciones de compra">
            <span>Compra informada</span>
            <p><strong>Precios referenciales de lista.</strong> Confirma con un asesor el IGV, el flete y la disponibilidad de la medida antes de cerrar tu pedido.</p>
            <a data-quote="Hola FORTICEM, quiero confirmar precios y disponibilidad de escantillones de concreto.&#10;Medida: &#10;Cantidad: &#10;Distrito o destino: " href="../../#cotizacion">Hablar con un asesor <span aria-hidden="true">↗</span></a>
          </aside>
        </div>
      </section>

      <section class="separator-performance precast-common" id="beneficios" aria-labelledby="benefits-title">
        <div class="container separator-performance__grid">
          <div class="separator-performance__claim">
            <span>02 / Por qué elegirlos</span>
            <p class="separator-performance__metric"><strong>15</strong><em>medidas</em></p>
            <h2 id="benefits-title">Precisión que construye confianza.</h2>
            <p>Escantillones de concreto pensados para brindar <strong>medidas exactas, resistencia y durabilidad</strong> en cada proyecto, con entregas en Lima y envíos a provincias.</p>
          </div>
          <ul class="separator-benefits precast-benefits">
            <li><span>Precisión</span><strong>Medidas estándar y uniformes</strong></li>
            <li><span>Resistencia</span><strong>Fabricados en concreto</strong></li>
            <li><span>Variedad</span><strong>De 10 a 70 cm de largo</strong></li>
            <li><span>Despacho</span><strong>Por ciento o por millar</strong></li>
          </ul>
        </div>
      </section>
"""

offers = []
for line, rows in GAUGE_PRICES.items():
    for size, hundred, _thousand in rows:
        offers.append({
            "@type": "Product",
            "name": f"Escantillón de concreto {line} {size} cm (ciento)",
            "size": f"{size} cm",
            "brand": {"@type": "Brand", "name": "FORTICEM"},
            "image": f"{SITE}/assets/images/products/escantillones-studio-v2.png",
            "offers": {
                "@type": "Offer",
                "url": f"{SITE}/productos/escantillones/#precios",
                "price": f"{hundred:.2f}",
                "priceCurrency": "PEN",
                "availability": "https://schema.org/InStock",
                "itemCondition": "https://schema.org/NewCondition",
                "eligibleQuantity": {"@type": "QuantitativeValue", "value": 100, "unitText": "unidades"},
                "seller": {"@id": ORG_ID},
            },
        })

GAUGES = {
    "slug": "escantillones",
    "name": "Escantillones",
    "short": "escantillones",
    "title": "Escantillones de concreto: precios por ciento y millar | FORTICEM",
    "description": "Escantillones de concreto FORTICEM de 10 a 70 cm desde S/ 92 el ciento. Línea estándar y 5 × 5 cm, con precios por ciento y millar. Cotiza por WhatsApp.",
    "image": "escantillones-studio-v2",
    "image_alt": "Escantillones de concreto FORTICEM",
    "eyebrow": "Prefabricados / Obra",
    "h1": "Escantillones<br />de concreto.",
    "lead": "Escantillones de concreto de 10 a 70 cm en dos líneas, estándar y 5 × 5 cm, con precios publicados por ciento y millar.",
    "primary_cta": "Ver precios",
    "quote": "Hola FORTICEM, quiero cotizar escantillones de concreto.\nMedida: \nCantidad: \nDistrito o destino: ",
    "facts": [("Desde S/ 92", "El ciento de 10 cm"), ("15 medidas", "De 10 a 70 cm"), ("2 líneas", "Estándar y 5 × 5 cm")],
    "nav": [("precios", "Medidas y precios"), ("beneficios", "Beneficios")],
    "sheet": None,
    "model": {"src": "escantillon-concreto-v1.glb", "alt": "Modelo 3D de escantillones de concreto FORTICEM", "orbit": "32deg 69deg 115%"},
    "body": gauge_body,
    "extra_ld": [{
        "@type": "ProductGroup",
        "@id": f"{SITE}/productos/escantillones/#product",
        "name": "Escantillones de concreto FORTICEM",
        "description": "Escantillones de concreto de 10 a 70 cm en línea estándar y 5 × 5 cm.",
        "url": f"{SITE}/productos/escantillones/",
        "image": f"{SITE}/assets/images/products/escantillones-studio-v2.png",
        "brand": {"@type": "Brand", "name": "FORTICEM"},
        "productGroupID": "FORTICEM-ESCANTILLONES",
        "variesBy": "https://schema.org/size",
        "hasVariant": offers,
    }],
    "steps": steps([
        ("Elige la línea", "Estándar (10 a 50 cm) o sección 5 × 5 cm (40 a 70 cm)."),
        ("Define la cantidad", "Compra por ciento o por millar según el avance de la obra."),
        ("Indica el destino", "Confirmamos IGV, flete y fecha de entrega según la ubicación."),
    ]),
    "cta_title": "Indica medida, cantidad y ubicación.",
}


def main() -> None:
    for page in (KING, PAVERS, GAUGES):
        target = ROOT / "productos" / page["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(page), encoding="utf-8", newline="\n")
        print(f"OK {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
