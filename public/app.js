import { fetchApod } from '/src/apod.js';
import { fetchMarsImages } from '/src/mars.js';

const $ = (selector) => document.querySelector(selector);
const els = {
  date: $('#today-date'), utc: $('#utc-time'), clock: $('#local-clock'),
  connection: $('#connection-status'), dot: $('#connection-dot'), refresh: $('#refresh-button'),
  frame: $('#image-frame'), image: $('#apod-image'), video: $('#apod-video'),
  imageDate: $('#image-date'), imageAlt: $('#image-alt'), mediaKind: $('#media-kind'),
  sourceLink: $('#source-link'), content: $('#apod-content')
};
const marsEls = {
  status: $('#mars-status'), gallery: $('#mars-gallery'),
  refresh: $('#mars-refresh'), loadMore: $('#mars-load-more')
};
const marsPageSize = 18;
let marsPage = 0;
let marsLoading = false;
const marsImageIds = new Set();

function tickClock() {
  const now = new Date();
  els.clock.textContent = new Intl.DateTimeFormat('es-MX', { hour: '2-digit', minute: '2-digit', second: '2-digit' }).format(now);
  els.utc.textContent = `UTC ${new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'UTC' }).format(now)}`;
  els.date.textContent = new Intl.DateTimeFormat('es-MX', { day: '2-digit', month: 'short', year: 'numeric', timeZone: 'UTC' }).format(now).toUpperCase().replace('.', '');
}

function renderBrief(item) {
  const heading = document.createElement('h2');
  heading.textContent = item.title;
  const date = document.createElement('p');
  date.className = 'apod-date';
  date.textContent = `${item.date} · OBSERVACIÓN PUBLICADA POR NASA`;
  const explanation = document.createElement('p');
  explanation.className = 'explanation';
  explanation.textContent = item.explanation;
  els.content.replaceChildren(heading, date, explanation);
}

function setConnection(state, message) {
  els.connection.textContent = message;
  els.dot.className = `status-dot ${state}`;
}

function renderMedia(item) {
  els.frame.classList.remove('loading');
  els.image.hidden = true;
  els.video.hidden = true;
  els.mediaKind.textContent = item.mediaType === 'video' ? 'VIDEO DISPONIBLE' : 'IMAGEN RECIBIDA';
  els.imageDate.textContent = item.date || 'NASA APOD';
  els.imageAlt.textContent = `${item.alt} · ${item.credit}`;
  els.sourceLink.href = item.sourceUrl;

  if (item.videoUrl) {
    const videoUrl = new URL(item.videoUrl);
    if (videoUrl.hostname === 'www.youtube.com' || videoUrl.hostname === 'youtube.com' || videoUrl.hostname === 'youtu.be') {
      videoUrl.pathname = '/embed/' + (videoUrl.searchParams.get('v') || videoUrl.pathname.split('/').filter(Boolean).at(-1));
      videoUrl.search = '';
    }
    els.video.src = videoUrl.href;
    els.video.hidden = false;
  } else {
    els.image.src = item.imageUrl;
    els.image.alt = item.alt;
    els.image.hidden = false;
  }
}

async function loadObservation() {
  els.refresh.disabled = true;
  els.connection.textContent = 'Consultando NASA';
  els.dot.className = 'status-dot pending';
  try {
    const item = await fetchApod();
    renderBrief(item);
    renderMedia(item);
    setConnection('connected', 'Enlace establecido');
  } catch (error) {
    els.mediaKind.textContent = 'SEÑAL NO DISPONIBLE';
    els.content.replaceChildren();
    const message = document.createElement('div');
    message.className = 'error-state';
    const title = document.createElement('strong');
    title.textContent = 'NO SE PUDO RECIBIR LA OBSERVACIÓN';
    const detail = document.createElement('span');
    detail.textContent = `${error.message} Comprueba tu conexión y vuelve a intentarlo.`;
    message.append(title, detail);
    els.content.append(message);
    els.imageAlt.textContent = 'La imagen se cargará cuando vuelva la conexión.';
    setConnection('error', 'Sin conexión con NASA');
  } finally {
    els.refresh.disabled = false;
  }
}

function formatUtc(value) {
  if (!value) return 'Fecha no indicada';
  const withZone = /(?:Z|[+-]\d{2}:?\d{2})$/i.test(value) ? value : `${value}Z`;
  const date = new Date(withZone);
  if (Number.isNaN(date.getTime())) return value;
  return `${new Intl.DateTimeFormat('es-MX', {
    dateStyle: 'medium', timeStyle: 'short', timeZone: 'UTC'
  }).format(date)} UTC`;
}

function makeMarsCard(item) {
  const card = document.createElement('article');
  card.className = 'mars-card';

  const imageLink = document.createElement('a');
  imageLink.className = 'mars-card-image';
  imageLink.href = item.fullImageUrl;
  imageLink.target = '_blank';
  imageLink.rel = 'noreferrer';
  imageLink.setAttribute('aria-label', `Ampliar imagen de NASA: ${item.title}`);
  const image = document.createElement('img');
  image.src = item.thumbnailUrl;
  image.alt = item.caption || item.title;
  image.loading = 'lazy';
  image.decoding = 'async';
  imageLink.append(image);

  const body = document.createElement('div');
  body.className = 'mars-card-body';
  const meta = document.createElement('p');
  meta.className = 'mars-card-meta';
  meta.textContent = `${item.sol === null ? 'SOL NO INDICADO' : `SOL ${item.sol}`} · ${item.camera}`;
  const title = document.createElement('h3');
  title.textContent = item.title;
  const caption = document.createElement('p');
  caption.className = 'mars-card-caption';
  caption.textContent = item.caption || 'NASA no publicó una descripción para esta imagen.';
  const times = document.createElement('p');
  times.className = 'mars-card-times';
  times.textContent = `Capturada: ${formatUtc(item.capturedAt)}${item.receivedAt ? ` · Recibida: ${formatUtc(item.receivedAt)}` : ''}`;
  const footer = document.createElement('div');
  footer.className = 'mars-card-footer';
  const credit = document.createElement('span');
  credit.textContent = item.credit;
  const source = document.createElement('a');
  source.href = item.sourceUrl;
  source.target = '_blank';
  source.rel = 'noreferrer';
  source.textContent = 'FICHA NASA ↗';
  const fullImage = document.createElement('a');
  fullImage.href = item.fullImageUrl;
  fullImage.target = '_blank';
  fullImage.rel = 'noreferrer';
  fullImage.textContent = 'AMPLIAR ↗';
  const links = document.createElement('span');
  links.className = 'mars-card-footer-links';
  links.append(fullImage, source);
  footer.append(credit, links);
  body.append(meta, title, caption, times, footer);
  card.append(imageLink, body);
  return card;
}

function renderMarsImages(images, { reset = false } = {}) {
  if (reset) {
    marsEls.gallery.replaceChildren();
    marsImageIds.clear();
  }
  const fragment = document.createDocumentFragment();
  let added = 0;
  for (const item of images) {
    if (marsImageIds.has(item.id)) continue;
    marsImageIds.add(item.id);
    fragment.append(makeMarsCard(item));
    added += 1;
  }
  marsEls.gallery.append(fragment);
  return added;
}

async function loadMarsGallery({ reset = false } = {}) {
  if (marsLoading) return;
  marsLoading = true;
  marsEls.refresh.disabled = true;
  marsEls.loadMore.disabled = true;
  marsEls.status.textContent = reset ? 'Consultando las imágenes más recientes de NASA…' : 'Cargando más imágenes…';
  try {
    const requestedPage = reset ? 0 : marsPage;
    const result = await fetchMarsImages(requestedPage);
    const added = renderMarsImages(result.images, { reset });
    marsPage = requestedPage + 1;
    const hasMore = result.totalResults === null
      ? result.images.length >= marsPageSize
      : marsPage * marsPageSize < result.totalResults;
    marsEls.loadMore.hidden = !hasMore;
    const latestSol = result.images.find((image) => image.sol !== null)?.sol;
    const updated = result.fetchedAt ? ` Consulta: ${formatUtc(result.fetchedAt)}.` : '';
    const cachedNotice = result.stale ? ' Mostrando el último catálogo guardado; NASA no respondió.' : '';
    marsEls.status.textContent = added
      ? `${reset ? 'Catálogo cargado' : `${added} imágenes añadidas`}${latestSol === undefined ? '' : ` · sol más reciente en esta página: ${latestSol}`}.${updated}${cachedNotice}`
      : (marsImageIds.size ? 'No hay imágenes nuevas en esta página.' : 'NASA no devolvió imágenes para mostrar.');
  } catch (error) {
    marsEls.status.textContent = `${error.message} Puedes consultar el catálogo oficial de NASA desde el enlace. La galería anterior permanece visible.`;
    if (reset && marsEls.gallery.childElementCount === 0) {
      const fallback = document.createElement('p');
      fallback.className = 'mars-empty';
      fallback.textContent = 'No se pudieron recibir imágenes ahora. Intenta de nuevo más tarde.';
      marsEls.gallery.append(fallback);
    }
  } finally {
    marsLoading = false;
    marsEls.refresh.disabled = false;
    marsEls.loadMore.disabled = false;
  }
}

tickClock();
setInterval(tickClock, 1000);
els.refresh.addEventListener('click', loadObservation);
marsEls.refresh.addEventListener('click', () => loadMarsGallery({ reset: true }));
marsEls.loadMore.addEventListener('click', () => loadMarsGallery());
loadObservation();
loadMarsGallery({ reset: true });
