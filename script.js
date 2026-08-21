import business from "./business-config.js";

document.documentElement.classList.add("has-js");

const all = (selector) => [...document.querySelectorAll(selector)];

const setText = (selector, value) => {
  all(selector).forEach((element) => {
    element.textContent = value;
  });
};

const whatsappUrl = (message) =>
  `https://wa.me/${business.phoneInternational}?text=${encodeURIComponent(message)}`;

const safeExternalLink = (element, href, label) => {
  element.href = href;
  element.target = "_blank";
  element.rel = "noopener noreferrer";
  if (label) element.setAttribute("aria-label", label);
};

const randomId = () => {
  if (globalThis.crypto?.randomUUID) return globalThis.crypto.randomUUID();
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (character) => {
    const random = Math.floor(Math.random() * 16);
    const value = character === "x" ? random : (random & 0x3) | 0x8;
    return value.toString(16);
  });
};

setText("[data-founding-year]", business.foundingYear);
setText("[data-rating]", business.rating.value.toFixed(1).replace(".", ","));
setText("[data-review-count]", business.rating.count);
setText("[data-address-street]", business.address.street);
setText(
  "[data-address-area]",
  `${business.address.district} · ${business.address.city}, ${business.address.state} · ${business.address.postalCode}`,
);
setText("[data-address-reference]", business.address.reference);
setText("[data-schedule-note]", business.scheduleNote);
setText("[data-current-year]", new Date().getFullYear());

all("[data-whatsapp]").forEach((link) => {
  const message = business.whatsappMessages[link.dataset.whatsapp];
  safeExternalLink(
    link,
    whatsappUrl(message),
    "Abrir o suporte da Fiaiz Barbershop no WhatsApp",
  );
});

all("[data-booksy-cta]").forEach((link) => {
  safeExternalLink(link, business.booksy.profileUrl, "Abrir a agenda online da Fiaiz no Booksy");
});

all("[data-booksy-link]").forEach((link) => {
  safeExternalLink(link, business.booksy.profileUrl, "Abrir o perfil da Fiaiz no Booksy");
});

all("[data-map-link]").forEach((link) => {
  safeExternalLink(link, business.mapUrl, "Abrir a localização da Fiaiz no Google Maps");
});

const servicesCatalog = document.querySelector("#services-catalog");
servicesCatalog.innerHTML = business.services
  .map(
    (service, index) => `
      <article class="service-card reveal">
        <div class="service-card-topline">
          <span class="service-number" aria-hidden="true">${String(index + 1).padStart(2, "0")}</span>
          <span class="service-badge">${service.label}</span>
        </div>
        <div class="service-card-body">
          <h3>${service.name}</h3>
          <p>${service.description}</p>
        </div>
        <div class="service-meta">
          <strong>${service.price}</strong>
          <span>${service.duration}</span>
        </div>
        <a
          class="service-action"
          href="${business.booksy.profileUrl}"
          target="_blank"
          rel="noopener noreferrer"
          data-booksy-service="${service.variantId}"
          data-service-name="${service.name}"
          aria-label="Escolher ${service.name} e abrir a agenda online"
        >
          Escolher este serviço <span aria-hidden="true">↗</span>
        </a>
      </article>
    `,
  )
  .join("");

document.querySelector("#team-grid").innerHTML = business.team
  .map(
    (member) => `
      <article class="team-member reveal">
        <div class="team-photo">
          <img
            src="${member.image}"
            alt="${member.name}, ${member.role.toLowerCase()} da Fiaiz Barbershop"
            width="900"
            height="1125"
            decoding="async"
          />
        </div>
        <div>
          <h3>${member.name}</h3>
          <p>${member.role}</p>
        </div>
      </article>
    `,
  )
  .join("");

document.querySelector("#review-stack").innerHTML = business.reviews
  .map(
    (review) => `
      <figure class="review-card reveal">
        <div class="stars" aria-label="5 estrelas">★★★★★</div>
        <p class="review-text">${review.text}</p>
        <figcaption>
          <strong>${review.author}</strong>
          <span>${review.detail} no Booksy</span>
        </figcaption>
      </figure>
    `,
  )
  .join("");

document.querySelector("#amenities-list").innerHTML = business.amenities
  .map((amenity) => `<li><span aria-hidden="true">✓</span>${amenity}</li>`)
  .join("");

const bookingDialog = document.querySelector("#booking-dialog");
const bookingFrame = document.querySelector("#booking-frame");
const bookingLoading = document.querySelector("#booking-loading");
const bookingTitle = document.querySelector("#booking-title");
let bookingChannel = null;

const sendToBookingWidget = (message) => {
  bookingFrame.contentWindow?.postMessage(
    { ...message, channel: bookingChannel },
    new URL(business.booksy.widgetUrl).origin,
  );
};

const bookingWidgetUrl = (variantId) => {
  bookingChannel = randomId();
  const url = new URL(business.booksy.widgetUrl);
  url.search = new URLSearchParams({
    realm: "marketplace",
    country: business.booksy.country,
    language: business.booksy.language,
    fingerprint: randomId(),
    channel: bookingChannel,
    id: business.booksy.businessId,
    variantId,
    ba_s: "website",
  }).toString();
  return url.toString();
};

const closeBooking = () => {
  if (bookingDialog.open) bookingDialog.close();
};

window.addEventListener("message", (event) => {
  const message = event.data;
  const widgetOrigin = new URL(business.booksy.widgetUrl).origin;
  if (
    event.origin !== widgetOrigin ||
    event.source !== bookingFrame.contentWindow ||
    message?.channel !== bookingChannel
  ) {
    return;
  }

  if (message.type === "handshake") {
    sendToBookingWidget({ id: "$1$", type: "handshake-response" });
    return;
  }

  if (message.type === "get" && message.name === "identity") {
    sendToBookingWidget({
      id: message.id,
      type: "response",
      data: undefined,
    });
    return;
  }

  if (message.type !== "emit") return;

  if (message.name === "ready") {
    bookingLoading.hidden = true;
    bookingFrame.classList.add("is-ready");
  } else if (message.name === "close") {
    closeBooking();
  } else if (message.name === "goToUrl" && message.data?.url) {
    const destination = new URL(message.data.url, widgetOrigin);
    if (destination.protocol === "https:") {
      globalThis.open(destination.toString(), "_blank", "noopener,noreferrer");
    }
  }
});

servicesCatalog.addEventListener("click", (event) => {
  const link = event.target.closest("[data-booksy-service]");
  if (!link || typeof bookingDialog.showModal !== "function") return;

  event.preventDefault();
  bookingTitle.textContent = `Agendar ${link.dataset.serviceName}`;
  bookingLoading.hidden = false;
  bookingFrame.classList.remove("is-ready");
  bookingDialog.showModal();
  bookingFrame.src = bookingWidgetUrl(link.dataset.booksyService);
});

all("[data-booking-close]").forEach((button) => {
  button.addEventListener("click", closeBooking);
});

bookingDialog.addEventListener("click", (event) => {
  if (event.target === bookingDialog) closeBooking();
});

bookingDialog.addEventListener("close", () => {
  bookingFrame.src = "about:blank";
  bookingFrame.classList.remove("is-ready");
  bookingLoading.hidden = false;
  bookingChannel = null;
});

const structuredData = {
  "@context": "https://schema.org",
  "@type": "HairSalon",
  name: business.name,
  url: "https://www.fiaizbarbershop.com.br/",
  telephone: `+${business.phoneInternational}`,
  foundingDate: String(business.foundingYear),
  image: "https://www.fiaizbarbershop.com.br/assets/founder-digao-DGIYy73b.jpg",
  address: {
    "@type": "PostalAddress",
    streetAddress: business.address.street,
    addressLocality: business.address.city,
    addressRegion: business.address.state,
    postalCode: business.address.postalCode,
    addressCountry: business.address.country,
  },
  aggregateRating: {
    "@type": "AggregateRating",
    ratingValue: business.rating.value,
    reviewCount: business.rating.count,
    bestRating: 5,
  },
};

const jsonLd = document.createElement("script");
jsonLd.type = "application/ld+json";
jsonLd.textContent = JSON.stringify(structuredData);
document.head.appendChild(jsonLd);

if (
  "IntersectionObserver" in window &&
  !window.matchMedia("(prefers-reduced-motion: reduce)").matches
) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { rootMargin: "0px 0px -8%", threshold: 0.08 },
  );

  all(".reveal").forEach((element) => observer.observe(element));
} else {
  all(".reveal").forEach((element) => element.classList.add("is-visible"));
}
