import { buildWhatsAppUrl } from "../quote.js";

// Cada enlace con data-quote abre WhatsApp con su mensaje; sin JavaScript
// conserva el enlace al formulario de cotización del inicio.
document.querySelectorAll("[data-quote]").forEach((link) => {
  link.href = buildWhatsAppUrl(link.dataset.quote);
  link.target = "_blank";
  link.rel = "noopener noreferrer";
});
