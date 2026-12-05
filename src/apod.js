const FALLBACK_IMAGE = 'https://science.nasa.gov/wp-json/wp/v2/apod-basic/';

function stripMarkup(value = '') {
  return String(value)
    .replace(/<br\s*\/?\s*>/gi, ' ')
    .replace(/<\/(p|div|li|h[1-6])\s*>/gi, ' ')
    .replace(/<[^>]*>/g, ' ')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&#0*39;|&apos;/gi, "'")
    .replace(/&quot;/gi, '"')
    .replace(/\s+/g, ' ')
    .trim();
}

function safeUrl(value, allowedHosts = null) {
  try {
    const url = new URL(value);
    if (url.protocol !== 'https:') return '';
    if (allowedHosts && !allowedHosts.some((host) => host.startsWith('.')
      ? url.hostname.endsWith(host) && url.hostname !== host.slice(1)
      : url.hostname === host)) return '';
    return url.href;
  } catch {
    return '';
  }
}

export function normalizeApod(payload) {
  const record = Array.isArray(payload) ? payload[0] : payload;
  if (!record || typeof record !== 'object') throw new Error('NASA returned no observation.');
  const image = record.media_type === 'image' ? safeUrl(record.hdurl || record.url, ['.nasa.gov']) : '';
  const candidateVideo = record.media_type === 'video' ? safeUrl(record.url || record.permalink, ['youtube.com', 'www.youtube.com', 'youtu.be', 'player.vimeo.com']) : '';
  const video = candidateVideo;
  if (!record.title || (!image && !video)) throw new Error('NASA response is missing a title or media URL.');

  return {
    title: stripMarkup(record.title),
    date: record.date || '',
    explanation: stripMarkup(record.explanation || 'NASA did not provide an explanation for this observation.'),
    credit: stripMarkup(record.copyright || record.credit || 'NASA'),
    alt: stripMarkup(record.alt || record.title),
    imageUrl: image,
    videoUrl: video,
    sourceUrl: safeUrl(record.permalink, ['.nasa.gov']) || FALLBACK_IMAGE,
    mediaType: record.media_type || (image ? 'image' : 'video')
  };
}

export async function fetchApod({ fetchImpl = fetch, signal } = {}) {
  const response = await fetchImpl('/api/apod', { signal, headers: { accept: 'application/json' } });
  if (!response.ok) throw new Error(`NASA request failed (${response.status}).`);
  return normalizeApod(await response.json());
}
