import { additiveProducts } from "./product-data.js?v=20261210-1";
import { buildWhatsAppUrl } from "./quote.js";
import { mountMotionEnhancements } from "./assets/motion-enhancements.js?v=20261210-1";

const slug = document.body.dataset.productSlug;
const product = additiveProducts[slug];

if (product) {
  document.querySelectorAll("[data-product-name]").forEach((element) => {
    element.textContent = product.name;
  });
  document.querySelector("[data-product-descriptor]").textContent = product.descriptor;
  document.querySelector("[data-product-problem]").textContent = product.problem;
  document.querySelector("[data-product-description]").textContent = product.description;
  const applications = document.querySelector("[data-product-applications]");
  product.applications.forEach((application) => {
    const item = document.createElement("li");
    item.textContent = application;
    applications.append(item);
  });

  const applicationsTitle = document.createElement("h3");
  applicationsTitle.className = "product-page__subheading";
  applicationsTitle.textContent = "Usos y aplicaciones";
  applications.before(applicationsTitle);

  if (product.accent) document.body.style.setProperty("--accent", product.accent);

  const caption = document.querySelector(".product-page__visual figcaption");
  if (caption) {
    if (product.presentations) caption.textContent = `Presentaciones: ${product.presentations}`;
    else caption.remove();
  }

  const facts = document.createElement("dl");
  facts.className = "product-page__facts";
  const addFact = (label, value, href) => {
    const item = document.createElement("div");
    const term = document.createElement("dt");
    term.textContent = label;
    const description = document.createElement("dd");
    if (href) {
      const link = document.createElement("a");
      link.href = href;
      link.setAttribute("download", "");
      link.textContent = value;
      description.append(link);
    } else {
      description.textContent = value;
    }
    item.append(term, description);
    facts.append(item);
  };
  if (product.doseValue) {
    addFact(slug === "cure" ? "Rendimiento" : "Dosificación", `${product.doseValue} ${product.doseUnit}`);
  } else if (product.doseUnit) {
    addFact("Uso", product.doseUnit);
  }
  if (product.presentations) addFact("Presentaciones", product.presentations);
  if (product.sheet) addFact("Ficha técnica", "Descargar PDF ↓", `../../assets/documents/${product.sheet}`);
  else addFact("Ficha técnica", "En preparación");
  document.querySelector(".product-page__actions")?.after(facts);

  const quoteMessage = `Hola FORTICEM, quiero solicitar información y cotizar ${product.name}.`;
  document.querySelector("[data-product-quote]").href = buildWhatsAppUrl(quoteMessage);

  if (product.sheet) {
    const details = document.createElement("section");
    details.className = "product-page__details";
    details.setAttribute("aria-label", `Detalles técnicos de ${product.name}`);
    details.innerHTML = `
      <div class="container product-page__details-inner">
        <div class="product-page__details-heading">
          <span class="product-page__eyebrow">Información de la ficha técnica</span>
          <h2>Datos para planificar<br />su aplicación.</h2>
        </div>
        <div class="product-page__detail-grid">
          <article class="product-page__detail-card">
            <h3>Beneficios</h3>
            <ul data-detail-benefits></ul>
          </article>
          <article class="product-page__detail-card">
            <h3>Dosificación orientativa</h3>
            <p data-detail-dosage></p>
          </article>
          <article class="product-page__detail-card">
            <h3>Modo de uso</h3>
            <ul data-detail-use></ul>
          </article>
          <article class="product-page__detail-card">
            <h3>Propiedades estimadas</h3>
            <dl data-detail-properties></dl>
          </article>
        </div>
        <div class="product-page__sheet">
          <div>
            <span>Presentaciones indicadas</span>
            <p data-detail-presentations></p>
            <p class="product-page__storage" data-detail-storage hidden></p>
          </div>
          <a class="product-page__download" data-detail-sheet download>Descargar ficha técnica PDF <span aria-hidden="true">↓</span></a>
        </div>
        <p class="product-page__technical-note">La dosificación es orientativa y debe verificarse para los materiales y condiciones de cada obra. Consulte la ficha técnica completa antes de usar el producto.</p>
      </div>
    `;

    const appendItems = (selector, items) => {
      const list = details.querySelector(selector);
      items.forEach((value) => {
        const item = document.createElement("li");
        item.textContent = value;
        list.append(item);
      });
    };

    appendItems("[data-detail-benefits]", product.benefits);
    appendItems("[data-detail-use]", product.use);
    details.querySelector("[data-detail-dosage]").textContent = product.dosage;
    details.querySelector("[data-detail-presentations]").textContent = product.presentations;
    product.properties.forEach(([label, value]) => {
      const term = document.createElement("dt");
      term.textContent = label;
      const description = document.createElement("dd");
      description.textContent = value;
      details.querySelector("[data-detail-properties]").append(term, description);
    });
    if (product.storage) {
      const storage = details.querySelector("[data-detail-storage]");
      storage.textContent = product.storage;
      storage.hidden = false;
    }
    details.querySelector("[data-detail-sheet]").href = `../../assets/documents/${product.sheet}`;
    document.querySelector("main").append(details);
    mountMotionEnhancements();
  }
}
