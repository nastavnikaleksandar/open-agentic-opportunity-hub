import test from 'node:test';
import assert from 'node:assert/strict';
import { isKeylessLocalOllamaRouter } from '../runtime/model.js';
import { LlmClient } from '../runtime/llm.js';

test('keyless Ollama exception is restricted to loopback /v1 on port 11434', () => {
  for (const url of [
    'http://localhost:11434/v1',
    'http://127.0.0.1:11434/v1',
    'http://127.0.0.1:11434/v1/',
    'http://[::1]:11434/v1',
  ]) assert.equal(isKeylessLocalOllamaRouter(url), true, url);

  for (const url of [
    'https://127.0.0.1:11434/v1',
    'http://example.com:11434/v1',
    'http://127.0.0.1:11435/v1',
    'http://127.0.0.1:11434/v1?redirect=https://example.com',
    'http://user:pass@127.0.0.1:11434/v1',
    'http://192.168.1.10:11434/v1',
  ]) assert.equal(isKeylessLocalOllamaRouter(url), false, url);
});

test('local Ollama accepts a keyless chat and sends no Authorization header', async () => {
  const originalFetch = globalThis.fetch;
  let captured;
  const event1 = { model: 'qwen3:1.7b-tools', choices: [{ delta: { content: '4' }, finish_reason: null }] };
  const event2 = { choices: [{ delta: {}, finish_reason: 'stop' }] };
  const sse = 'data: ' + JSON.stringify(event1) + '\n\n'
    + 'data: ' + JSON.stringify(event2) + '\n\n'
    + 'data: [DONE]\n\n';
  globalThis.fetch = async (url, options) => {
    captured = { url: String(url), headers: options.headers, body: JSON.parse(options.body) };
    return new Response(sse, { status: 200, headers: { 'Content-Type': 'text/event-stream' } });
  };
  try {
    const client = new LlmClient({
      baseUrl: 'http://127.0.0.1:11434/v1',
      apiKey: '',
      trace: null,
      mock: false,
      publisherFunded: false,
    });
    const result = await client.chat({
      model: 'qwen3:1.7b-tools',
      messages: [{ role: 'user', content: 'What is 2 + 2?' }],
    });
    assert.equal(result.content, '4');
    assert.equal(captured.url, 'http://127.0.0.1:11434/v1/chat/completions');
    assert.equal(captured.headers.Authorization, undefined);
    assert.equal(captured.body.stream, true);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test('a remote provider still requires its own API key', async () => {
  const client = new LlmClient({
    baseUrl: 'https://api.example.com/v1',
    apiKey: '',
    trace: null,
    mock: false,
    publisherFunded: false,
  });
  await assert.rejects(
    () => client.chat({ model: 'example-model', messages: [{ role: 'user', content: 'hello' }] }),
    /AI provider key is required/,
  );
});
