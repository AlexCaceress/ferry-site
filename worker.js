// getferry.net: serves the static site, the waitlist form ("Ferry for every AI")
// the feedback form on the welcome and goodbye pages, and anonymous install/uninstall counters.
// Each signup is emailed to the Ferry inbox through Cloudflare Email Routing (send_email binding "AVISO").
import { EmailMessage } from 'cloudflare:email';

const FROM = 'waitlist@getferry.net';
const TO = 'ferry.extension@gmail.com';
const EMAIL_OK = /^[^\s@<>"']{1,64}@[^\s@<>"']{1,190}\.[a-z]{2,24}$/i;

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

async function waitlist(request, env) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: 'bad-request' }, 400); }
  const email = String(data.email || '').trim();
  const lang = data.lang === 'es' ? 'es' : 'en';
  const IAS = ['ChatGPT', 'Claude', 'Gemini', 'Copilot', 'Perplexity', 'Grok', 'DeepSeek', 'Other'];
  const desde = IAS.includes(data.desde) ? data.desde : 'unknown';
  const hacia = IAS.includes(data.hacia) ? data.hacia : 'unknown';
  // Hidden field that people never fill in; bots usually do.
  if (data.website) return json({ ok: true });
  if (email.length > 254 || !EMAIL_OK.test(email)) return json({ ok: false, error: 'email' }, 400);

  const now = new Date();
  const raw = [
    `From: Ferry waitlist <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${email}`,
    `Subject: Ferry waitlist: ${desde} -> ${hacia}`,
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    `New signup for "Ferry for every AI".`,
    '',
    `Email: ${email}`,
    `Move from: ${desde}`,
    `Move to: ${hacia}`,
    `Language: ${lang}`,
    `Country: ${request.cf && request.cf.country ? request.cf.country : 'unknown'}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');

  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('waitlist send failed', e && e.message);
    return json({ ok: false, error: 'send' }, 502);
  }
  return json({ ok: true });
}

// ---------- Anonymous counters (Cloudflare D1 database "ferry-stats", binding STATS) ----------
// install / uninstall: the welcome page Ferry opens after it is installed and the goodbye page
// Chrome opens when it is removed (only those carry ?v=). <form>_answer and <form>_email: forms sent,
// and sent with an email. Only the day (UTC), the event, Ferry's version and the country are kept:
// no IP address, no email, no identifier of any kind.
const EVENTOS = ['install', 'uninstall'];
const versionValida = (v) => (/^\d{1,4}(\.\d{1,4}){0,3}$/.test(String(v || '')) ? String(v) : '');
const paisDe = (request) => {
  const p = request.cf && request.cf.country;
  return /^[A-Z]{2}$/.test(p || '') ? p : '';
};

async function contar(env, tipo, version, pais) {
  if (!env.STATS) return;
  const dia = new Date().toISOString().slice(0, 10);
  await env.STATS.prepare(
    'INSERT INTO eventos (dia, tipo, version, pais, n) VALUES (?1, ?2, ?3, ?4, 1) ' +
    'ON CONFLICT (dia, tipo, version, pais) DO UPDATE SET n = n + 1'
  ).bind(dia, tipo, version || '', pais || '').run();
}

async function hit(request, env, ctx) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = JSON.parse(await request.text()); } catch { return json({ ok: false }, 400); }
  // install / uninstall, or why_<option>: the option tapped first on the welcome page.
  const t = data && data.tipo;
  // pro_view_<place>: someone opened the automatic backup (Pro) page from Ferry's "I'm interested" button.
  const tipo = EVENTOS.includes(t) || (typeof t === 'string' && (
    (t.startsWith('why_') && OPCIONES.porque.includes(t.slice(4))) ||
    (t.startsWith('pro_view_') && LUGARES_PRO.includes(t.slice(9))))) ? t : null;
  const version = versionValida(data && data.version);
  if (!tipo || !version) return json({ ok: false }, 400);
  ctx.waitUntil(contar(env, tipo, version, paisDe(request)).catch((e) => console.error('count failed', e && e.message)));
  return json({ ok: true });
}

// GET /api/stats: totals only (no personal data), for the daily summary and the weekly review.
async function stats(request, env) {
  if (request.method !== 'GET') return json({ ok: false }, 405);
  if (!env.STATS) return json({ ok: false, error: 'no-db' }, 503);
  const ahora = new Date();
  const hace = (d) => new Date(ahora.getTime() - d * 86400000).toISOString().slice(0, 10);
  const db = env.STATS;
  const totales = async (desde) => {
    const r = await db.prepare('SELECT tipo, SUM(n) AS n FROM eventos WHERE dia >= ?1 GROUP BY tipo').bind(desde).all();
    return Object.fromEntries(r.results.map((x) => [x.tipo, x.n]));
  };
  const porDia = await db.prepare('SELECT dia, tipo, SUM(n) AS n FROM eventos WHERE dia >= ?1 GROUP BY dia, tipo ORDER BY dia').bind(hace(29)).all();
  const dias = {};
  for (const x of porDia.results) (dias[x.dia] = dias[x.dia] || {})[x.tipo] = x.n;
  const paises = await db.prepare("SELECT pais, SUM(n) AS n FROM eventos WHERE tipo = 'install' AND dia >= ?1 GROUP BY pais ORDER BY n DESC LIMIT 10").bind(hace(29)).all();
  const versiones = await db.prepare("SELECT version, SUM(n) AS n FROM eventos WHERE tipo = 'install' AND dia >= ?1 GROUP BY version ORDER BY n DESC").bind(hace(29)).all();
  const primero = await db.prepare('SELECT MIN(dia) AS d FROM eventos').first();
  return json({
    ok: true,
    generado: ahora.toISOString(),
    contando_desde: (primero && primero.d) || null,
    hoy: await totales(hace(0)),
    ultimos_7_dias: await totales(hace(6)),
    ultimos_30_dias: await totales(hace(29)),
    total: await totales('0000-00-00'),
    por_dia: dias,
    paises_instalaciones_30_dias: paises.results,
    versiones_instalaciones_30_dias: versiones.results,
  });
}

// Answers from the pages the extension opens: /welcome (after install), /bye (after uninstall)
// and /report (the "Report a problem" link in the panel).
// Allowed values must match the options in _build.py.
const OPCIONES = {
  porque: ['move', 'backup', 'other-ai', 'team', 'other'],
  que: ['projects', 'bulk-chats', 'memory', 'whole-account'],
  donde: ['claude-account', 'claude-chatgpt', 'claude-gemini', 'other-ai-claude', 'other'],
  motivo: ['done', 'broken', 'missing', 'hard', 'trust', 'trying', 'other'],
  problema: ['export', 'import', 'chat', 'other'],
};

function elegidas(valor, permitidas) {
  const lista = Array.isArray(valor) ? valor : [];
  return permitidas.filter((p) => lista.includes(p));
}

async function feedback(request, env, ctx) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: 'bad-request' }, 400); }
  if (data.website) return json({ ok: true });
  const tipo = ['welcome', 'bye', 'report'].includes(data.tipo) ? data.tipo : null;
  if (!tipo) return json({ ok: false, error: 'bad-request' }, 400);
  const lista = tipo === 'bye' ? OPCIONES.motivo : tipo === 'report' ? OPCIONES.problema : [];
  const motivo = lista.includes(data.motivo) ? data.motivo : '';
  // What they want to do with Ferry (welcome page only): tells which kind of person Ferry is for.
  // The tap itself is counted by /api/hit; this form only arrives when they leave an email.
  const porque = tipo === 'welcome' && OPCIONES.porque.includes(data.porque) ? data.porque : '';
  const que = tipo === 'welcome' ? elegidas(data.que, OPCIONES.que) : [];
  const donde = tipo === 'welcome' ? elegidas(data.donde, OPCIONES.donde) : [];
  const texto = String(data.texto || '').trim().slice(0, 2000);
  const email = String(data.email || '').trim();
  const version = /^\d{1,4}(\.\d{1,4}){0,3}$/.test(String(data.version || '')) ? String(data.version) : 'unknown';
  const lang = data.lang === 'es' ? 'es' : 'en';
  if (!motivo && !porque && !que.length && !donde.length && !texto) return json({ ok: false, error: 'empty' }, 400);
  if (email && (email.length > 254 || !EMAIL_OK.test(email))) return json({ ok: false, error: 'email' }, 400);
  // The welcome and "report a problem" forms need an email, so every answer can get a reply.
  if (!email && (tipo === 'welcome' || tipo === 'report')) return json({ ok: false, error: 'email' }, 400);

  const resumen = tipo === 'welcome' ? ([porque, que.join(', '), donde.join(', ')].filter(Boolean).join(' / ') || 'comment') : (motivo || 'comment');
  const respuestas = tipo === 'welcome'
    ? [`What they want to do: ${porque || '(none)'}`, ...(que.length ? [`What to move: ${que.join(', ')}`] : []), ...(donde.length ? [`Where to: ${donde.join(', ')}`] : [])]
    : [`${tipo === 'bye' ? 'Why they left' : 'Where it failed'}: ${motivo || '(none)'}`];
  const now = new Date();
  const raw = [
    `From: Ferry feedback <${FROM}>`,
    `To: ${TO}`,
    ...(email ? [`Reply-To: ${email}`] : []),
    `Subject: Ferry ${tipo}: ${resumen}`,
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    tipo === 'welcome' ? 'Answer from the welcome page (after installing Ferry).'
      : tipo === 'bye' ? 'Answer from the goodbye page (after removing Ferry).'
      : 'Problem report from the "Report a problem" page.',
    '',
    ...respuestas,
    `Comment: ${texto ? texto.replace(/\r?\n/g, '\r\n  ') : '(none)'}`,
    `Email: ${email || '(none)'}`,
    `Ferry version: ${version}`,
    `Language: ${lang}`,
    `Country: ${request.cf && request.cf.country ? request.cf.country : 'unknown'}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');

  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('feedback send failed', e && e.message);
    return json({ ok: false, error: 'send' }, 502);
  }
  const pais = paisDe(request);
  const contado = async () => {
    await contar(env, tipo + '_answer', version === 'unknown' ? '' : version, pais);
    if (email) await contar(env, tipo + '_email', version === 'unknown' ? '' : version, pais);
  };
  ctx.waitUntil(contado().catch((e) => console.error('count failed', e && e.message)));
  return json({ ok: true });
}

// "Move your whole account" offer on the landing page (#pro). Nothing is sold yet:
// a click on "Get it for $15" and the email left afterwards are both emailed, to count interest.
async function preorder(request, env) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: 'bad-request' }, 400); }
  if (data.website) return json({ ok: true });
  const paso = data.paso === 'email' ? 'email' : data.paso === 'click' ? 'click' : null;
  if (!paso) return json({ ok: false, error: 'bad-request' }, 400);
  const email = String(data.email || '').trim();
  if (paso === 'email' && (email.length > 254 || !EMAIL_OK.test(email))) return json({ ok: false, error: 'email' }, 400);
  const lang = data.lang === 'es' ? 'es' : 'en';
  const now = new Date();
  const raw = [
    `From: Ferry pre-order <${FROM}>`,
    `To: ${TO}`,
    ...(paso === 'email' ? [`Reply-To: ${email}`] : []),
    `Subject: Ferry pre-order ${paso === 'email' ? 'email' : 'click'}: whole account`,
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    paso === 'email'
      ? 'Someone left their email for "Move your whole account" (shown at $15 / 15 EUR, one-time).'
      : 'Someone clicked "Get it" on "Move your whole account" (shown at $15 / 15 EUR, one-time).',
    '',
    `Email: ${paso === 'email' ? email : '(not yet)'}`,
    `Language: ${lang}`,
    `Country: ${request.cf && request.cf.country ? request.cf.country : 'unknown'}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');
  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('preorder send failed', e && e.message);
    return json({ ok: false, error: 'send' }, 502);
  }
  return json({ ok: true });
}

// "Moving several people at your company?" form (#teams on the landing page, linked from the
// welcome page). Emailed to the Ferry inbox and counted as teams_contact, to measure interest from companies.
const TAMANOS = ['2-5', '6-20', '21-100', '100+'];

async function teams(request, env, ctx) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: 'bad-request' }, 400); }
  if (data.website) return json({ ok: true });
  const tamano = TAMANOS.includes(data.tamano) ? data.tamano : null;
  const email = String(data.email || '').trim();
  const texto = String(data.texto || '').trim().slice(0, 2000);
  const origen = data.origen === 'welcome' ? 'welcome page' : 'website';
  const lang = data.lang === 'es' ? 'es' : 'en';
  if (!tamano) return json({ ok: false, error: 'size' }, 400);
  if (email.length > 254 || !EMAIL_OK.test(email)) return json({ ok: false, error: 'email' }, 400);

  const now = new Date();
  const raw = [
    `From: Ferry teams <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${email}`,
    `Subject: Ferry teams: ${tamano} people`,
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    'Someone wants help moving several people at their company.',
    '',
    `People: ${tamano}`,
    `Comment: ${texto ? texto.replace(/\r?\n/g, '\r\n  ') : '(none)'}`,
    `Email: ${email}`,
    `Came from: ${origen}`,
    `Language: ${lang}`,
    `Country: ${request.cf && request.cf.country ? request.cf.country : 'unknown'}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');
  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('teams send failed', e && e.message);
    return json({ ok: false, error: 'send' }, 502);
  }
  ctx.waitUntil(contar(env, 'teams_contact', '', paisDe(request)).catch((e) => console.error('count failed', e && e.message)));
  return json({ ok: true });
}

// "Automatic backup · Pro" page (/pro/, opened from Ferry). Nothing is sold yet: the email is sent to
// the Ferry inbox and counted as pro_email, to measure interest in automatic backups.
const LUGARES_PRO = ['inicio', 'cuenta', 'guardado'];

async function pro(request, env, ctx) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: 'bad-request' }, 400); }
  if (data.website) return json({ ok: true });
  const email = String(data.email || '').trim();
  if (email.length > 254 || !EMAIL_OK.test(email)) return json({ ok: false, error: 'email' }, 400);
  const de = LUGARES_PRO.includes(data.de) ? data.de : 'web';
  const version = versionValida(data.version);
  const lang = data.lang === 'es' ? 'es' : 'en';
  const sitio = { inicio: "Ferry's home screen", cuenta: 'the "Whole account" tab', guardado: 'after saving the whole account', web: 'the website' }[de];
  const now = new Date();
  const raw = [
    `From: Ferry pro <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${email}`,
    'Subject: Ferry pro: interested',
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    'Someone wants Ferry Pro (unlimited chats and projects, automatic backup; shown at $3 / 3 EUR a month or 24 a year, 7-day refund).',
    '',
    `Email: ${email}`,
    `Came from: ${sitio}`,
    `Ferry version: ${version || 'unknown'}`,
    `Language: ${lang}`,
    `Country: ${request.cf && request.cf.country ? request.cf.country : 'unknown'}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');
  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('pro send failed', e && e.message);
    return json({ ok: false, error: 'send' }, 502);
  }
  ctx.waitUntil(contar(env, 'pro_email', version, paisDe(request)).catch((e) => console.error('count failed', e && e.message)));
  return json({ ok: true });
}

// ---------- Early access to Pro, from inside the extension (POST /api/acceso) ----------
// Ferry's free plan is 10 chats and 2 projects. Pro can't be paid for yet: when someone reaches the
// limit, the panel offers Pro for free until it launches in exchange for their email. The panel sends
// it here only when the person asks; it arrives in the Ferry inbox and is counted as pro_acceso
// (plus pro_acceso_<reason>). The extension has no permission for getferry.net, so this answers the
// cross-origin request from Ferry's own pages (chrome-extension://…) and nothing else.
// Pro early access is free for the first 50 people. Table "pro" keeps one row per person: a fingerprint
// of the email (SHA-256, never the email itself), its state ('dentro' has Pro, 'espera' came too late) and the day.
const PLAZAS_PRO = 50;
// What Ferry tells whoever comes too late: 'semana' (Pro goes on sale next week) or 'pronto' (soon).
const PRO_A_LA_VENTA = 'semana';

async function huella(email) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('ferry-pro:' + email.toLowerCase()));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
}

// → { dentro, nuevo }. Someone who already has Pro always keeps it, on any computer.
// If the database fails, the door stays open: better one person too many than an error.
async function plaza(env, email, sinTope) {
  try {
    const h = await huella(email);
    const ya = await env.STATS.prepare('SELECT estado FROM pro WHERE huella = ?1').bind(h).first();
    if (ya && ya.estado === 'dentro') return { dentro: true, nuevo: false };
    const { n } = await env.STATS.prepare("SELECT COUNT(*) AS n FROM pro WHERE estado = 'dentro'").first();
    const dentro = sinTope || n < PLAZAS_PRO;
    if (ya && !dentro) return { dentro, nuevo: false };
    await env.STATS.prepare(
      'INSERT INTO pro (huella, estado, dia) VALUES (?1, ?2, ?3) ON CONFLICT (huella) DO UPDATE SET estado = ?2, dia = ?3'
    ).bind(h, dentro ? 'dentro' : 'espera', new Date().toISOString().slice(0, 10)).run();
    return { dentro, nuevo: true };
  } catch (e) {
    console.error('pro places failed', e && e.message);
    return { dentro: true, nuevo: true };
  }
}

async function soltarPlaza(env, email) {
  try {
    await env.STATS.prepare('DELETE FROM pro WHERE huella = ?1').bind(await huella(email)).run();
  } catch (e) { console.error('pro places failed', e && e.message); }
}

const MOTIVOS_ACCESO = ['chats', 'proyectos', 'cuenta', 'interes'];
const ORIGEN_EXTENSION = /^chrome-extension:\/\/[a-p]{32}$/;

function cors(request, response) {
  const origen = request.headers.get('Origin') || '';
  if (!ORIGEN_EXTENSION.test(origen)) return response;
  const r = new Response(response.body, response);
  r.headers.set('Access-Control-Allow-Origin', origen);
  r.headers.set('Access-Control-Allow-Methods', 'POST, OPTIONS');
  r.headers.set('Access-Control-Allow-Headers', 'Content-Type');
  r.headers.set('Access-Control-Max-Age', '86400');
  r.headers.set('Vary', 'Origin');
  return r;
}

async function acceso(request, env, ctx) {
  if (request.method === 'OPTIONS') return cors(request, new Response(null, { status: 204 }));
  if (request.method !== 'POST') return cors(request, json({ ok: false }, 405));
  let data;
  try { data = JSON.parse(await request.text()); } catch { return cors(request, json({ ok: false, error: 'bad-request' }, 400)); }
  const email = String((data && data.email) || '').trim();
  if (email.length > 254 || !EMAIL_OK.test(email)) return cors(request, json({ ok: false, error: 'email' }, 400));
  const motivo = MOTIVOS_ACCESO.includes(data.motivo) ? data.motivo : 'chats';
  const version = versionValida(data.version);
  const lang = data.lang === 'es' ? 'es' : 'en';
  const porque = { chats: 'used the 10 free chats', proyectos: 'used the 2 free projects', cuenta: 'whole account bigger than the free plan', interes: 'pressed "I\'m interested" before reaching the limit' }[motivo];
  // Ferry 1.0.x does not know the "no places left" answer and never mentions the 50: it always gets Pro
  const { dentro, nuevo } = await plaza(env, email, /^1\.0\./.test(version || ''));
  const respuesta = dentro ? { ok: true } : { ok: false, error: 'lleno', cuando: PRO_A_LA_VENTA };
  if (!nuevo) return cors(request, json(respuesta));
  const now = new Date();
  const raw = [
    `From: Ferry pro <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${email}`,
    'Subject: Ferry pro: ' + (dentro ? 'early access' : 'waiting for Pro'),
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@getferry.net>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    '',
    dentro ? 'Someone unlocked Pro early access (free until Pro launches).' : `The ${PLAZAS_PRO} free places are taken. This person does NOT have Pro and wants to know when it goes on sale.`,
    'Write to them before charging anything.',
    '',
    `Email: ${email}`,
    `Why: ${porque}`,
    `Ferry version: ${version || 'unknown'}`,
    `Language: ${lang}`,
    `Time: ${now.toISOString()}`,
  ].join('\r\n');
  try {
    await env.AVISO.send(new EmailMessage(FROM, TO, raw));
  } catch (e) {
    console.error('acceso send failed', e && e.message);
    // The email only reaches us in that message: forget the place so that a retry sends it again
    await soltarPlaza(env, email);
    return cors(request, json({ ok: false, error: 'send' }, 502));
  }
  ctx.waitUntil(Promise.all([
    contar(env, dentro ? 'pro_acceso' : 'pro_espera', version, ''),
    contar(env, (dentro ? 'pro_acceso_' : 'pro_espera_') + motivo, version, ''),
  ]).catch((e) => console.error('count failed', e && e.message)));
  return cors(request, json(respuesta));
}

// The demo video. Static assets ignore Range requests, and Safari needs them to play video,
// so this path runs through the Worker first (run_worker_first in wrangler.jsonc).
async function video(request, env) {
  const r = await env.ASSETS.fetch(new Request(request.url, { method: 'GET' }));
  if (r.status !== 200) return r;
  const datos = await r.arrayBuffer();
  const total = datos.byteLength;
  const h = new Headers(r.headers);
  h.set('Content-Type', 'video/mp4');
  h.set('Accept-Ranges', 'bytes');
  h.set('Content-Length', String(total));
  const cuerpo = (x) => (request.method === 'HEAD' ? null : x);
  const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('Range') || '');
  if (!m || (!m[1] && !m[2])) return new Response(cuerpo(datos), { status: 200, headers: h });
  const ini = m[1] ? Number(m[1]) : Math.max(0, total - Number(m[2]));
  const fin = m[1] && m[2] ? Math.min(Number(m[2]), total - 1) : total - 1;
  if (ini >= total || ini > fin) {
    h.set('Content-Range', `bytes */${total}`);
    h.delete('Content-Length');
    return new Response(null, { status: 416, headers: h });
  }
  h.set('Content-Range', `bytes ${ini}-${fin}/${total}`);
  h.set('Content-Length', String(fin - ini + 1));
  return new Response(cuerpo(datos.slice(ini, fin + 1)), { status: 206, headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === '/api/waitlist') return waitlist(request, env);
    if (url.pathname === '/api/feedback') return feedback(request, env, ctx);
    if (url.pathname === '/api/hit') return hit(request, env, ctx);
    if (url.pathname === '/api/stats') return stats(request, env);
    if (url.pathname === '/api/preorder') return preorder(request, env);
    if (url.pathname === '/api/teams') return teams(request, env, ctx);
    if (url.pathname === '/api/pro') return pro(request, env, ctx);
    if (url.pathname === '/api/acceso') return acceso(request, env, ctx);
    if (url.pathname === '/img/ferry-demo.mp4') return video(request, env);
    return env.ASSETS.fetch(request);
  },
};
