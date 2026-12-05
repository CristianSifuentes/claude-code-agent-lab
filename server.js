import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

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
let cachedApod = null;
let cachedAt = 0;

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

const server = createServer(async (request, response) => {
  const pathname = new URL(request.url, 'http://localhost').pathname;
  if (pathname === '/api/apod') {
    if (request.method !== 'GET') {
      response.writeHead(405, { allow: 'GET' }).end('Method not allowed');
      return;
    }
    await getApod(response);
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
