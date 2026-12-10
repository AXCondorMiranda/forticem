// Separador de concreto volador: recorre los márgenes de la pantalla y muestra
// datos breves de los productos. Se puede ocultar durante la sesión.

const STORAGE_KEY = "forticem-separator-buddy-hidden";
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

const facts = {
  separadores: [
    { text: "Nuestros separadores alcanzan 596 kg/cm² de resistencia a los 28 días.", href: "/productos/separadores-concreto/", cta: "Ver separadores" },
    { text: "Separadores de 2 a 10 cm de recubrimiento, desde S/ 0.40 la unidad con IGV.", href: "/productos/separadores-concreto/#precios", cta: "Ver precios" },
    { text: "Se fijan con clip de polipropileno o alambre a varillas de 1/4″ a 5/8″.", href: "/productos/separadores-concreto/", cta: "Ver separadores" },
  ],
  blockGrass: [
    { text: "Block Grass tipo Michi: 8 unidades por m² y 15.20 kg por pieza.", href: "/productos/block-grass/", cta: "Ver Block Grass" },
    { text: "Block Grass en 18 MPa para áreas peatonales y 35 MPa para tránsito vehicular.", href: "/productos/block-grass/", cta: "Ver Block Grass" },
  ],
  kingBlock: [
    { text: "King Block rinde 12.5 unidades por m² de muro, en anchos de 9, 12 y 14 cm.", href: "/productos/king-block/", cta: "Ver King Block" },
  ],
  adoquines: [
    { text: "El adoquín de 8 cm llega a 37 MPa: listo para tránsito vehicular.", href: "/productos/adoquines/", cta: "Ver adoquines" },
    { text: "50 adoquines por m², en rojo, natural, amarillo y negro.", href: "/productos/adoquines/", cta: "Ver adoquines" },
  ],
  escantillones: [
    { text: "Escantillones de 10 a 70 cm, desde S/ 92 el ciento.", href: "/productos/escantillones/", cta: "Ver precios" },
  ],
  aditivos: [
    { text: "FORTICEM FLOW mejora la trabajabilidad con 0,72 a 1,0 % del peso del cemento.", href: "/aditivos/flow/", cta: "Ver FLOW" },
    { text: "FORTICEM CURE rinde aproximadamente 1 L por cada 5 m² de superficie.", href: "/aditivos/cure/", cta: "Ver CURE" },
    { text: "Seis aditivos para concreto, en envases de 4 L, 20 L, 200 L y 1000 L.", href: "/#linea-aditivos", cta: "Ver aditivos" },
  ],
  cobertura: [
    { text: "Despachamos a Lima, Callao, Trujillo, Ica, Ayacucho, Cusco, Juliaca y Moquegua.", href: "/#entregas", cta: "Ver entregas" },
  ],
};

const pageGroup = () => {
  const path = window.location.pathname;
  if (path.includes("separadores")) return "separadores";
  if (path.includes("block-grass")) return "blockGrass";
  if (path.includes("king-block")) return "kingBlock";
  if (path.includes("adoquines")) return "adoquines";
  if (path.includes("escantillones")) return "escantillones";
  if (path.includes("/aditivos/")) return "aditivos";
  return null;
};

const buildFactQueue = () => {
  const current = pageGroup();
  const others = Object.keys(facts).filter((key) => key !== current);
  // Intercala grupos para que no se repita el mismo producto seguido.
  const queue = [];
  const pools = others.map((key) => [...facts[key]]);
  while (pools.some((pool) => pool.length)) {
    pools.forEach((pool) => {
      if (pool.length) queue.push(pool.shift());
    });
  }
  return current ? [...facts[current], ...queue] : queue;
};

const separatorSvg = `
<svg viewBox="0 0 96 96" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="sb-top" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f5f6"/><stop offset="1" stop-color="#d9dcdf"/></linearGradient>
    <linearGradient id="sb-left" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9cdd1"/><stop offset="1" stop-color="#aab0b6"/></linearGradient>
    <linearGradient id="sb-right" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b6bbc0"/><stop offset="1" stop-color="#8f969d"/></linearGradient>
    <linearGradient id="sb-clip" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f74ff"/><stop offset="1" stop-color="#1546b8"/></linearGradient>
  </defs>
  <path d="M48 30 78 44 48 58 18 44Z" fill="url(#sb-top)"/>
  <path d="M18 44 48 58 48 88 18 74Z" fill="url(#sb-left)"/>
  <path d="M78 44 48 58 48 88 78 74Z" fill="url(#sb-right)"/>
  <g fill="#7d848b" opacity=".55">
    <circle cx="28" cy="58" r="1.1"/><circle cx="36" cy="68" r=".9"/><circle cx="25" cy="69" r=".8"/><circle cx="40" cy="78" r="1"/>
    <circle cx="58" cy="66" r="1"/><circle cx="68" cy="58" r=".9"/><circle cx="64" cy="75" r="1.1"/><circle cx="72" cy="68" r=".8"/>
    <circle cx="44" cy="42" r=".8"/><circle cx="56" cy="46" r=".9"/><circle cx="38" cy="47" r=".7"/>
  </g>
  <g class="separator-buddy__clip" fill="none" stroke="url(#sb-clip)" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M30 45 V24 Q30 12 39 12 Q48 12 48 24 V34 Q48 12 57 12 Q66 12 66 24 V45"/>
  </g>
</svg>`;

export const mountSeparatorBuddy = () => {
  if (document.querySelector("[data-separator-buddy]")) return;
  try {
    if (window.sessionStorage.getItem(STORAGE_KEY) === "1") return;
  } catch {
    /* almacenamiento no disponible: se muestra igual */
  }

  const queue = buildFactQueue();
  if (!queue.length) return;
  let factIndex = 0;

  const root = document.createElement("div");
  root.className = "separator-buddy";
  root.dataset.separatorBuddy = "";
  root.innerHTML = `
    <div class="separator-buddy__body">
      <button class="separator-buddy__button" type="button" aria-expanded="false" aria-controls="separator-buddy-bubble" aria-label="Mostrar un dato de los productos FORTICEM">
        <span class="separator-buddy__float">${separatorSvg}</span>
        <span class="separator-buddy__shadow" aria-hidden="true"></span>
      </button>
      <div class="separator-buddy__bubble" id="separator-buddy-bubble" role="status" hidden>
        <span class="separator-buddy__eyebrow">Dato FORTICEM</span>
        <p data-buddy-text></p>
        <div class="separator-buddy__actions">
          <a data-buddy-link href="#"></a>
          <button type="button" data-buddy-hide>Ocultar</button>
        </div>
      </div>
    </div>`;
  document.body.append(root);

  const button = root.querySelector(".separator-buddy__button");
  const bubble = root.querySelector(".separator-buddy__bubble");
  const bubbleText = root.querySelector("[data-buddy-text]");
  const bubbleLink = root.querySelector("[data-buddy-link]");
  const hideButton = root.querySelector("[data-buddy-hide]");

  let roamTimer = null;
  let factTimer = null;
  let closeTimer = null;
  let hovering = false;
  let suppressed = false;
  let visible = false;
  let lastClosed = 0;

  const canRoam = () => !reduceMotion.matches && window.innerWidth >= 768;

  const waypoints = () => {
    const width = document.documentElement.clientWidth || window.innerWidth;
    const height = window.innerHeight;
    const size = 84;
    const container = Math.min(width, 1280);
    const gutter = (width - container) / 2;
    const leftX = gutter > size + 24 ? gutter / 2 - size / 2 : 16;
    const rightX = gutter > size + 24 ? width - gutter / 2 - size / 2 : width - size - 16;
    const ys = [0.24, 0.42, 0.6].map((ratio) => Math.round(height * ratio));
    // La esquina inferior derecha queda libre para el botón de WhatsApp.
    return [
      ...ys.map((y) => ({ x: leftX, y, side: "left" })),
      ...ys.slice(0, 2).map((y) => ({ x: rightX, y, side: "right" })),
      { x: leftX, y: Math.round(height * 0.74), side: "left" },
    ];
  };

  let currentPoint = null;
  let lastMove = 0;
  const moveTo = (point) => {
    currentPoint = point;
    lastMove = Date.now();
    root.style.setProperty("--buddy-x", `${Math.round(point.x)}px`);
    root.style.setProperty("--buddy-y", `${Math.round(point.y)}px`);
    root.dataset.side = point.side;
  };

  const parkPoint = () => ({ x: 16, y: window.innerHeight - 110, side: "left" });

  const roam = () => {
    if (!canRoam()) {
      moveTo(parkPoint());
      return;
    }
    // Quieto mientras se lee un dato o el cursor está encima: no se mueve sobre el contenido.
    if (hovering || !bubble.hidden || Date.now() - lastClosed < 2500) return;
    const options = waypoints().filter(
      (point) => !currentPoint || Math.abs(point.x - currentPoint.x) + Math.abs(point.y - currentPoint.y) > 40,
    );
    const next = options[Math.floor(Math.random() * options.length)];
    if (next) moveTo(next);
  };

  const closeBubble = () => {
    window.clearTimeout(closeTimer);
    bubble.hidden = true;
    button.setAttribute("aria-expanded", "false");
    root.classList.remove("is-talking");
    lastClosed = Date.now();
  };

  const openBubble = (fromUser = false) => {
    if (!visible) return;
    if (!fromUser && Date.now() - lastMove < 2800) {
      window.setTimeout(() => openBubble(), 2800 - (Date.now() - lastMove));
      return;
    }
    const active = document.activeElement;
    if (!fromUser && active && /^(INPUT|TEXTAREA|SELECT)$/.test(active.tagName)) return;
    const fact = queue[factIndex % queue.length];
    factIndex += 1;
    bubbleText.textContent = fact.text;
    bubbleLink.textContent = `${fact.cta} →`;
    bubbleLink.href = fact.href;
    bubble.hidden = false;
    button.setAttribute("aria-expanded", "true");
    root.classList.add("is-talking");
    window.clearTimeout(closeTimer);
    closeTimer = window.setTimeout(() => {
      if (!hovering && !root.contains(document.activeElement)) closeBubble();
    }, fromUser ? 9000 : 7000);
  };

  const setVisible = (next) => {
    if (visible === next) return;
    visible = next;
    root.classList.toggle("is-visible", next);
    if (!next) closeBubble();
  };

  const updateVisibility = () => {
    const pastHero = window.scrollY > window.innerHeight * 0.55;
    const dialogOpen = Boolean(document.querySelector("dialog[open]"));
    setVisible(pastHero && !suppressed && !dialogOpen);
  };

  // Si se toca mientras vuela, se detiene donde está antes de mostrar el dato.
  const freezeInPlace = () => {
    if (Date.now() - lastMove > 2700) return;
    const matrix = new DOMMatrixReadOnly(getComputedStyle(root).transform);
    const side = currentPoint?.side || "left";
    moveTo({ x: matrix.m41, y: matrix.m42, side });
  };

  button.addEventListener("click", () => {
    if (bubble.hidden) {
      freezeInPlace();
      openBubble(true);
      return;
    }
    closeBubble();
  });

  hideButton.addEventListener("click", () => {
    try {
      window.sessionStorage.setItem(STORAGE_KEY, "1");
    } catch {
      /* sin almacenamiento */
    }
    root.classList.add("is-leaving");
    window.clearInterval(roamTimer);
    window.clearInterval(factTimer);
    window.setTimeout(() => root.remove(), 600);
  });

  root.addEventListener("pointerenter", () => { hovering = true; });
  root.addEventListener("pointerleave", () => { hovering = false; });
  root.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeBubble();
      button.focus();
    }
  });

  // No tapa el formulario de cotización ni el pie de página.
  const quietZones = document.querySelectorAll(".quote-section, .site-footer, .separator-final-cta, .precast-final-cta");
  if (quietZones.length && "IntersectionObserver" in window) {
    const inView = new Set();
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) inView.add(entry.target);
        else inView.delete(entry.target);
      });
      suppressed = inView.size > 0;
      updateVisibility();
    }, { threshold: 0.12 });
    quietZones.forEach((zone) => observer.observe(zone));
  }

  window.addEventListener("scroll", updateVisibility, { passive: true });
  window.addEventListener("resize", () => {
    if (canRoam()) roam();
    else moveTo(parkPoint());
  });
  new MutationObserver(updateVisibility).observe(document.body, {
    subtree: true,
    attributes: true,
    attributeFilter: ["open"],
  });

  moveTo(canRoam() ? waypoints()[1] : parkPoint());
  updateVisibility();

  roamTimer = window.setInterval(roam, 6500);
  // En pantallas pequeñas los datos solo aparecen al tocar el separador.
  const autoFacts = () => !reduceMotion.matches && window.innerWidth >= 768;
  window.setTimeout(() => {
    if (autoFacts()) openBubble();
  }, 5000);
  factTimer = window.setInterval(() => {
    if (!hovering && bubble.hidden && autoFacts()) openBubble();
  }, 22000);
};
