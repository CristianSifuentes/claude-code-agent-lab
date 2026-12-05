import test from 'node:test';
import assert from 'node:assert/strict';
import { normalizeApod } from '../src/apod.js';

test('normalizes the current NASA WordPress APOD response', () => {
  const item = normalizeApod([{
    title: 'Mars &amp; its moons', date: '2026-12-05', media_type: 'image',
    explanation: '<strong>Explanation:</strong> A red planet.',
    hdurl: 'https://assets.science.nasa.gov/mars.jpg',
    permalink: 'https://science.nasa.gov/image-article/mars/', alt: 'Mars at dusk', credit: 'NASA'
  }]);
  assert.equal(item.title, 'Mars & its moons');
  assert.equal(item.explanation, 'Explanation: A red planet.');
  assert.equal(item.imageUrl, 'https://assets.science.nasa.gov/mars.jpg');
  assert.equal(item.sourceUrl, 'https://science.nasa.gov/image-article/mars/');
});

test('normalizes a video observation without inventing an image URL', () => {
  const item = normalizeApod({ title: 'Transit', media_type: 'video', url: 'https://www.youtube.com/watch?v=123' });
  assert.equal(item.videoUrl, 'https://www.youtube.com/watch?v=123');
  assert.equal(item.imageUrl, '');
});

test('rejects incomplete API responses', () => {
  assert.throws(() => normalizeApod(null), /no observation/i);
  assert.throws(() => normalizeApod({ title: 'Missing media' }), /missing a title or media URL/i);
});

test('rejects unsafe remote media URLs', () => {
  assert.throws(() => normalizeApod({ title: 'Bad link', media_type: 'image', url: 'javascript:alert(1)' }), /missing a title or media URL/i);
  assert.throws(() => normalizeApod({ title: 'Unexpected video host', media_type: 'video', url: 'https://example.com/embed/1' }), /missing a title or media URL/i);
});
