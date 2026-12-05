import { fetchApod } from '/src/apod.js';

const $ = (selector) => document.querySelector(selector);
const els = {
  date: $('#today-date'), utc: $('#utc-time'), clock: $('#local-clock'),
  connection: $('#connection-status'), dot: $('#connection-dot'), refresh: $('#refresh-button'),
  frame: $('#image-frame'), image: $('#apod-image'), video: $('#apod-video'),
  imageDate: $('#image-date'), imageAlt: $('#image-alt'), mediaKind: $('#media-kind'),
  sourceLink: $('#source-link'), content: $('#apod-content')
};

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

tickClock();
setInterval(tickClock, 1000);
els.refresh.addEventListener('click', loadObservation);
loadObservation();
