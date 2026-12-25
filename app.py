
"""Portfolio Streamlit de Marcos Pascual Soler.

Edita portfolio.json para modificar contenido, enlaces e imágenes.
"""
from pathlib import Path
from base64 import b64encode, b64decode
from html import escape
from urllib.parse import urlsplit
import json

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif"
}

# Estilos de la nueva imagen de portada
HERO_CSS = """
.hero-graphic.hero-illustration {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 0;
    overflow: visible;
}

.hero-artwork {
    display: block;
    width: 100%;
    max-width: 480px;
    height: auto;
    object-fit: contain;
    animation: enter 0.8s ease-out both;
}

@media (max-width: 680px) {
    .hero-artwork {
        max-width: 320px;
    }
}

@media (prefers-reduced-motion: reduce) {
    .hero-artwork {
        animation: none;
    }
}
"""


def esc(value):
    return escape(str(value), quote=True)


def valid_url(value):
    """No convierte marcadores de posición ni URLs no seguras en enlaces."""
    try:
        parts = urlsplit(value)
        return bool(
            parts.scheme == "https"
            and parts.hostname
            and "." in parts.hostname
            and not parts.username
            and not parts.password
            and "REEMPLAZAR" not in value.upper()
            and not any(c.isspace() for c in value)
        )
    except (ValueError, TypeError, AttributeError):
        return False


def image_uri(relative_path):
    """Usa exclusivamente imágenes locales dentro de assets/."""
    if not relative_path or "REEMPLAZAR" in relative_path.upper():
        return None

    path = (ROOT / relative_path).resolve()

    if not path.is_relative_to(ASSETS.resolve()) or not path.is_file():
        return None

    mime = MIME.get(path.suffix.lower())

    if not mime:
        return None

    return f"data:{mime};base64,{b64encode(path.read_bytes()).decode('ascii')}"


def artwork(project_id):
    """Ilustraciones originales de CSS, conceptuales; no son datos reales."""
    if project_id == "urbanmarket":
        bars = "".join(
            f'<i style="--h:{h}%"></i>'
            for h in (24, 42, 34, 60, 49, 77, 65, 92, 83)
        )
        return f'<div class="art chart" aria-hidden="true"><div class="art-grid"></div><div class="chart-bars">{bars}</div><div class="art-label">MARKET / DATA</div></div>'

    if project_id == "stevens":
        labels = ["Nominal", "Ordinal", "Intervalo", "Razón"]
        tiles = "".join(
            f'<div class="scale"><span>{i:02}</span>{label}</div>'
            for i, label in enumerate(labels, 1)
        )
        return f'<div class="art scales" aria-hidden="true"><div class="art-grid"></div><div class="scale-grid">{tiles}</div><div class="art-label">SCALES / STATISTICS</div></div>'

    if project_id == "monty":
        doors = "".join(
            f'<div class="door door-{i}"><span>{i}</span><b></b></div>'
            for i in (1, 2, 3)
        )
        return f'<div class="art probability" aria-hidden="true"><div class="art-grid"></div><div class="doors">{doors}</div><div class="art-label">THREE DOORS / ONE DECISION</div></div>'

    return '<div class="art generic" aria-hidden="true"><div class="art-grid"></div></div>'


def project_card(project):
    project_id = project.get("id", "")
    variant = project_id if project_id in {
        "urbanmarket", "stevens", "monty"
    } else "default"

    name = esc(project["nombre"])
    image = image_uri(project.get("imagen"))

    visual = (
        f'<img class="project-image" src="{image}" alt="Vista de {name}">'
        if image else artwork(project_id)
    )

    tags = "".join(
        f'<span class="tag">{esc(tag)}</span>'
        for tag in project.get("etiquetas", [])
    )

    url = project.get("url", "")

    action = (
        f'<a class="project-link" href="{esc(url)}" target="_blank" rel="noopener noreferrer" aria-label="Abrir {name} en una nueva pestaña">Explorar aplicación <span aria-hidden="true">↗</span></a>'
        if valid_url(url)
        else '<span class="project-link unavailable">Enlace pendiente <span aria-hidden="true">·</span></span>'
    )

    return f"""
    <article class="project-card {variant}">
      <div class="visual">{visual}</div>
      <div class="card-content">
        <p class="category">{esc(project["categoria"])}</p>
        <h3>{name}</h3>
        <p class="description">{esc(project["descripcion"])}</p>
        <div class="tags">{tags}</div>
        <div class="card-action">{action}</div>
      </div>
    </article>
    """


def render(data):
    name = esc(data["nombre"])
    logo = image_uri(data.get("logo"))

    logo_html = (
        f'<img src="{logo}" alt="" class="brand-image">'
        if logo
        else '<span class="monogram" aria-hidden="true">MP<span>.</span></span>'
    )

    # Nueva imagen principal de portada
    hero_image = image_uri("assets/portada.png")

    # Si falta la imagen, se muestra el logotipo original
    hero_visual = (
        f'<img class="hero-artwork" src="{hero_image}" alt="Aprendizaje interactivo de la estadística y la ciencia de datos">'
        if hero_image
        else (
            f'<img class="hero-logo" src="{logo}" alt="Logotipo">'
            if logo
            else '<div class="core"><span>MP</span><i></i></div>'
        )
    )

    cards = "".join(
        project_card(p) for p in data["proyectos"]
    )

    social = "".join(
        f'<a href="{esc(data[key])}" target="_blank" rel="noopener noreferrer">{label} ↗</a>'
        for key, label in [
            ("github", "GitHub"),
            ("linkedin", "LinkedIn")
        ]
        if valid_url(data.get(key, ""))
    )

    social_html = (
        f'<div class="social-links">{social}</div>'
        if social else ""
    )

    return f"""
    <div class="portfolio">

      <header class="topbar">
        <a class="brand" href="#inicio">
          {logo_html}<span>{name}</span>
        </a>
        <nav aria-label="Navegación principal">
          <a href="#proyectos">Proyectos</a>
          <a href="#sobre-mi">Sobre mí</a>
        </nav>
      </header>

      <main id="inicio">

        <section class="hero" aria-labelledby="hero-title">

          <div class="hero-copy">
            <p class="eyebrow">
              <span class="signal" aria-hidden="true"></span>
              {esc(data["subtitulo"])}
            </p>

            <h1 id="hero-title">
              Explorar datos.<br>
              <span>Aprender experimentando.</span>
            </h1>

            <p class="hero-description">
              {esc(data["descripcion"])}
            </p>

            <a class="primary-button" href="#proyectos">
              Ver mis proyectos
              <span aria-hidden="true">↓</span>
            </a>
          </div>

          <div class="hero-graphic hero-illustration">
            {hero_visual}
          </div>

        </section>

        <section class="projects" id="proyectos" aria-labelledby="project-title">

          <div class="section-heading">
            <h2 id="project-title">Mis aplicaciones</h2>
            <p>{len(data["proyectos"])} proyectos interactivos</p>
          </div>

          <div class="project-grid">
            {cards}
          </div>

        </section>

        <section class="about" id="sobre-mi" aria-labelledby="about-title">

          <div class="about-mark" aria-hidden="true">
            {logo_html}
          </div>

          <div class="about-text">
            <h2 id="about-title">Sobre mí</h2>
            <p>
              Profesor de Análisis de datos e investigación de mercados.
              Este portfolio reúne mis aplicaciones relacionadas con la
              ciencia de datos, la estadística y el aprendizaje interactivo.
            </p>
            {social_html}
          </div>

        </section>

      </main>

      <footer>
        <span>© {name}</span>
        <a href="#inicio">Volver arriba ↑</a>
      </footer>

    </div>
    """


def main():
    import streamlit as st

    data = json.loads(
        (ROOT / "portfolio.json").read_text(encoding="utf-8")
    )

    logo = image_uri(data.get("logo"))
    favicon = b64decode(logo.split(",", 1)[1]) if logo else "📊"

    st.set_page_config(
        page_title="Marcos Pascual Soler | Portfolio",
        page_icon=favicon,
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    css = (ASSETS / "styles.css").read_text(encoding="utf-8")

    st.html(f"<style>{css}\n{HERO_CSS}</style>{render(data)}")


if __name__ == "__main__":
    main()
