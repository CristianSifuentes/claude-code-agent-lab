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

function safeMarsUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === 'https:' && url.hostname === 'mars.nasa.gov' ? url.href : '';
  } catch {
    return '';
  }
}

function validImageId(value) {
  return typeof value === 'string' && /^[A-Za-z0-9_-]{1,128}$/.test(value);
}

export function normalizeMarsImages(payload) {
  if (!payload || typeof payload !== 'object' || !Array.isArray(payload.images)) {
    throw new Error('NASA returned an invalid Mars image catalog.');
  }

  const images = payload.images.map((record) => {
    if (!record || typeof record !== 'object' || !validImageId(record.imageid)) return null;
    const files = record.image_files && typeof record.image_files === 'object' ? record.image_files : {};
    const thumbnailUrl = safeMarsUrl(files.small || files.medium || files.large);
    const fullImageUrl = safeMarsUrl(files.full_res || files.large || files.medium);
    const sourceUrl = safeMarsUrl(record.link);
    if (!thumbnailUrl || !fullImageUrl || !sourceUrl) return null;

    const solValue = record.sol === null || record.sol === undefined || record.sol === '' ? NaN : Number(record.sol);
    const title = stripMarkup(record.title || `Perseverance, sol ${Number.isFinite(solValue) ? solValue : 'desconocido'}`);
    const camera = stripMarkup(record.camera?.instrument || 'Cámara no indicada');
    return {
      id: record.imageid,
      sol: Number.isFinite(solValue) ? solValue : null,
      title,
      caption: stripMarkup(record.caption || ''),
      camera,
      capturedAt: stripMarkup(record.date_taken_utc || ''),
      receivedAt: stripMarkup(record.date_received || ''),
      credit: stripMarkup(record.credit || 'NASA/JPL-Caltech'),
      thumbnailUrl,
      fullImageUrl,
      sourceUrl
    };
  }).filter(Boolean);

  const totalResults = payload.total_results === null
    || payload.total_results === undefined
    || payload.total_results === ''
    ? NaN
    : Number(payload.total_results);
  const page = Number(payload.page);
  return {
    images,
    page: Number.isInteger(page) && page >= 0 ? page : 0,
    totalResults: Number.isFinite(totalResults) && totalResults >= 0 ? totalResults : null
  };
}

export async function fetchMarsImages(page = 0, { fetchImpl = fetch, signal } = {}) {
  const response = await fetchImpl(`/api/mars-images?page=${page}`, {
    signal,
    headers: { accept: 'application/json' }
  });
  if (!response.ok) throw new Error(`NASA Mars images request failed (${response.status}).`);
  return response.json();
}
