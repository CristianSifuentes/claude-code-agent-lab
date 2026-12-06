import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { normalizeMarsImages } from './src/mars.js';

const root = fileURLToPath(new URL('.', import.meta.url));
const publicRoot = resolve(root, 'public');
const sourceRoot = resolve(root, 'src');
const types = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml'
};
const nasaEndpoint = 'https://science.nasa.gov/wp-json/wp/v2/apod-basic/?api_key=DEMO_KEY';
const marsImagesEndpoint = 'https://mars.nasa.gov/rss/api/';
let cachedApod = null;
let cachedAt = 0;
const marsCache = new Map();
const marsCacheDuration = 10 * 60 * 1000;

async function getApod(response) {
  if (cachedApod && Date.now() - cachedAt < 60 * 60 * 1000) {
    response.writeHead(200, { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'public, max-age=3600' });
    response.end(JSON.stringify(cachedApod));
    return;
  }
  try {
    const upstream = await fetch(nasaEndpoint, { signal: AbortSignal.timeout(12000), headers: { accept: 'application/json' } });
    if (!upstream.ok) {
      response.writeHead(upstream.status, { 'content-type': 'application/json; charset=utf-8' });
      response.end(JSON.stringify({ error: `NASA request failed (${upstream.status}).` }));
      return;
    }
    const data = await upstream.json();
    if (!Array.isArray(data) || !data.length) throw new Error('NASA returned no observations.');
    const fields = ['date', 'post_id', 'title', 'permalink', 'media_type', 'explanation', 'credit', 'copyright', 'alt', 'url', 'hdurl'];
    cachedApod = data.slice(0, 1).map((record) => Object.fromEntries(fields.filter((field) => field in record).map((field) => [field, record[field]])));
    cachedAt = Date.now();
    response.writeHead(200, { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'public, max-age=3600' });
    response.end(JSON.stringify(cachedApod));
  } catch (error) {
    response.writeHead(502, { 'content-type': 'application/json; charset=utf-8' });
    response.end(JSON.stringify({ error: error.message || 'NASA is temporarily unavailable.' }));
  }
}

function sendJson(response, status, payload, cacheSeconds = 0) {
  const headers = { 'content-type': 'application/json; charset=utf-8' };
  headers['cache-control'] = cacheSeconds ? `public, max-age=${cacheSeconds}` : 'no-store';
  response.writeHead(status, headers);
  response.end(JSON.stringify(payload));
}

async function getMarsImages(page, response) {
  const cached = marsCache.get(page);
  if (cached && Date.now() - cached.cachedAt < marsCacheDuration) {
    sendJson(response, 200, { ...cached.payload, stale: false }, 600);
    return;
  }

  const endpoint = new URL(marsImagesEndpoint);
  for (const [key, value] of Object.entries({
    feed: 'raw_images',
    category: 'mars2020',
    feedtype: 'json',
    ver: '1.2',
    num: '18',
    page: String(page),
    order: 'sol desc',
    extended: 'sample_type::full,'
  })) endpoint.searchParams.set(key, value);

  try {
    const upstream = await fetch(endpoint, {
      signal: AbortSignal.timeout(12000),
      headers: { accept: 'application/json' }
    });
    if (!upstream.ok) throw new Error(`NASA request failed (${upstream.status}).`);
    const normalized = normalizeMarsImages(await upstream.json());
    const payload = { ...normalized, stale: false, fetchedAt: new Date().toISOString() };
    marsCache.set(page, { payload, cachedAt: Date.now() });
    sendJson(response, 200, payload, 600);
  } catch (error) {
    if (cached) {
      sendJson(response, 200, { ...cached.payload, stale: true }, 60);
      return;
    }
    sendJson(response, 502, { error: error.message || 'NASA Mars images are temporarily unavailable.' });
  }
}

const server = createServer(async (request, response) => {
  const requestUrl = new URL(request.url, 'http://localhost');
  const pathname = requestUrl.pathname;
  if (pathname === '/api/apod') {
    if (request.method !== 'GET') {
      response.writeHead(405, { allow: 'GET' }).end('Method not allowed');
      return;
    }
    await getApod(response);
    return;
  }
  if (pathname === '/api/mars-images') {
    if (request.method !== 'GET') {
      response.writeHead(405, { allow: 'GET' }).end('Method not allowed');
      return;
    }
    const pageParam = requestUrl.searchParams.get('page') ?? '0';
    if (!/^\d{1,2}$/.test(pageParam) || Number(pageParam) > 50) {
      sendJson(response, 400, { error: 'Page must be a number between 0 and 50.' });
      return;
    }
    await getMarsImages(Number(pageParam), response);
    return;
  }
  let requested;
  try {
    requested = decodeURIComponent(pathname === '/' ? '/index.html' : pathname);
  } catch {
    response.writeHead(400).end('Bad request');
    return;
  }
  const base = requested.startsWith('/src/') ? sourceRoot : publicRoot;
  const relative = requested.startsWith('/src/') ? requested.slice(4) : requested;
  const file = resolve(base, `.${relative}`);

  if (file !== base && !file.startsWith(`${base}${sep}`)) {
    response.writeHead(403).end('Forbidden');
    return;
  }

  try {
    const body = await readFile(file);
    response.writeHead(200, { 'content-type': types[extname(file)] ?? 'application/octet-stream' });
    response.end(body);
  } catch {
    response.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' }).end('Not found');
  }
});

const port = Number(process.env.PORT ?? 4173);
server.listen(port, '127.0.0.1', () => {
  console.log(`Mission Control Lab ready at http://localhost:${port}`);
});
