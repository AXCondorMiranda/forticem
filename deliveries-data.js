/*
 * Fuente única de registros de entrega FORTICEM.
 *
 * Campos requeridos para publicar en Home:
 * id, slug, product, productSlug, city, citySlug, image y alt.
 *
 * Campos opcionales:
 * label (texto visible en lugar de city), destination, region, date,
 * clientType, quantity, description,
 * project, featured, priority, images, objectPosition y imageAspect.
 *
 * No se incluyen registros hasta contar con fotografía, producto y destino
 * confirmados. Esta colección puede migrarse posteriormente a un CMS o API
 * sin cambiar el componente de presentación.
 */
export const deliveries = Object.freeze([
  {
    id: "delivery-separadores-juliaca-01",
    slug: "separadores-concreto-juliaca",
    product: "Separadores de concreto",
    productSlug: "separadores-concreto",
    city: "Juliaca",
    citySlug: "juliaca",
    region: "Puno",
    label: "Juliaca · Puno",
    image: {
      src: "assets/images/deliveries/separadores-juliaca-v1.jpeg",
      webpSrcset: "assets/images/deliveries/separadores-juliaca-v1-thumb.webp 560w, assets/images/deliveries/separadores-juliaca-v1.webp 1122w",
      sizes: "(min-width: 1024px) 58vw, 100vw",
      width: 1122,
      height: 1402,
    },
    alt: "Envío de separadores de concreto FORTICEM con destino a Juliaca, Puno",
    description: "Pedido de separadores de concreto enviado a Juliaca.",
    href: "/productos/separadores-concreto/#evidencia",
    featured: true,
    priority: 1,
    objectPosition: "center",
    imageAspect: "4 / 5",
  },
  {
    id: "delivery-block-grass-camioneta-01",
    slug: "block-grass-despacho-camioneta",
    product: "Block Grass tipo Michi",
    productSlug: "block-grass",
    city: "Despacho local",
    citySlug: "lima",
    image: {
      src: "assets/images/deliveries/block-grass-camioneta-v1.jpeg",
      webpSrcset: "assets/images/deliveries/block-grass-camioneta-v1-thumb.webp 560w, assets/images/deliveries/block-grass-camioneta-v1.webp 1200w",
      sizes: "(min-width: 1024px) 40vw, 100vw",
      width: 1200,
      height: 900,
    },
    alt: "Block Grass tipo Michi FORTICEM cargados en la tolva de una camioneta",
    description: "Pedido de Block Grass tipo Michi listo para entrega en obra.",
    href: "/productos/block-grass/#entregas-block-grass",
    featured: true,
    priority: 2,
    objectPosition: "center",
  },
  {
    id: "delivery-separadores-moto-01",
    slug: "separadores-concreto-reparto-moto",
    product: "Separadores 2.5 cm",
    productSlug: "separadores-concreto",
    city: "Reparto en moto",
    citySlug: "lima",
    image: {
      src: "assets/images/deliveries/separadores-moto-25cm-v1.jpeg",
      webpSrcset: "assets/images/deliveries/separadores-moto-25cm-v1-thumb.webp 560w, assets/images/deliveries/separadores-moto-25cm-v1.webp 899w",
      sizes: "(min-width: 1024px) 40vw, 100vw",
      width: 899,
      height: 674,
    },
    alt: "Saco de 300 separadores de concreto de 2.5 cm sobre una moto de reparto",
    description: "Saco de 300 unidades de 2.5 cm en ruta hacia el cliente.",
    href: "/productos/separadores-concreto/#evidencia",
    featured: true,
    priority: 3,
    objectPosition: "center",
  },
  {
    id: "delivery-block-grass-trailer-01",
    slug: "block-grass-despacho-trailer",
    product: "Block Grass a escala",
    productSlug: "block-grass",
    city: "Despacho en tráiler",
    citySlug: "lima",
    image: {
      src: "assets/images/deliveries/block-grass-trailer-v1.jpeg",
      webpSrcset: "assets/images/deliveries/block-grass-trailer-v1.webp 464w",
      sizes: "(min-width: 1024px) 48vw, 100vw",
      width: 464,
      height: 348,
    },
    alt: "Tráiler cargado con pallets de Block Grass tipo Michi FORTICEM",
    description: "Pallets de Block Grass asegurados para un despacho de gran volumen.",
    href: "/productos/block-grass/#entregas-block-grass",
    featured: true,
    priority: 4,
    objectPosition: "center 70%",
    imageAspect: "16 / 9",
  },
  {
    id: "delivery-block-grass-montacargas-01",
    slug: "block-grass-carga-montacargas",
    product: "Carga paletizada",
    productSlug: "block-grass",
    city: "Planta FORTICEM",
    citySlug: "ventanilla",
    image: {
      src: "assets/images/deliveries/block-grass-montacargas-v1.jpeg",
      webpSrcset: "assets/images/deliveries/block-grass-montacargas-v1.webp 478w",
      sizes: "(min-width: 1024px) 48vw, 100vw",
      width: 478,
      height: 358,
    },
    alt: "Montacargas trasladando un pallet de Block Grass FORTICEM hacia el camión",
    description: "Carga con montacargas de pallets de Block Grass para despacho.",
    href: "/productos/block-grass/#entregas-block-grass",
    featured: true,
    priority: 5,
    objectPosition: "center 40%",
    imageAspect: "16 / 9",
  },
  {
    id: "delivery-separadores-ica-01",
    slug: "separadores-concreto-ica",
    product: "Separadores de concreto",
    productSlug: "separadores-concreto",
    city: "Ica",
    citySlug: "ica",
    region: "Ica",
    image: {
      src: "assets/images/deliveries/separadores-ica-v1.jpeg",
      width: 1122,
      height: 1402,
    },
    alt: "Entrega documentada de separadores de concreto FORTICEM con destino a Ica",
    description: "Despacho documentado de separadores de concreto con destino a Ica.",
    href: "/productos/separadores-concreto/#evidencia",
    featured: false,
    priority: 6,
    objectPosition: "center",
    imageAspect: "4 / 5",
  },
]);

export const getDeliveriesByProduct = (productSlug) =>
  deliveries.filter((delivery) => delivery.productSlug === productSlug);

export const getDeliveriesByCity = (citySlug) =>
  deliveries.filter((delivery) => delivery.citySlug === citySlug);

const hasHomeEvidence = (delivery) =>
  Boolean(
    delivery?.id &&
      delivery.slug &&
      delivery.product &&
      delivery.productSlug &&
      delivery.city &&
      delivery.citySlug &&
      delivery.image?.src &&
      delivery.image?.width &&
      delivery.image?.height &&
      delivery.alt,
  );

export const getFeaturedDeliveries = () =>
  deliveries
    .filter((delivery) => delivery.featured && hasHomeEvidence(delivery))
    .sort((first, second) => (first.priority ?? 999) - (second.priority ?? 999))
    .slice(0, 5);
