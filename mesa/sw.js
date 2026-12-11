/* Vellum (ex Tomo, Fogón y Mesa) · service worker: la app, los spells y los dossiers quedan en caché para usar sin conexión. */
const V = "mesa-1.18.1";
const BASE = ["./", "./index.html", "./manifest.webmanifest", "./tom-update.js", "./tom-push-client.js", "./spells.json", "./catalog.json", "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png",
  "./img/dieter.webp", "./img/eclipso.webp", "./img/nabi.webp", "./img/narxira.webp", "./img/ront.webp",
  "./dossiers/dieter.txt", "./dossiers/eclipso.txt", "./dossiers/nabi.txt", "./dossiers/narxira.txt", "./dossiers/ront.txt"];

self.addEventListener("install", e => { e.waitUntil(caches.open(V).then(c => Promise.all(BASE.map(u => fetch(u, { cache: "reload" }).then(r => c.put(u, r))))).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
/* Pantalla principal: red primero (si hay internet siempre abre la versión nueva; si no, la guardada). Lo demás: caché primero. */
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const propio = url.origin === location.origin, fuentes = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (!propio && !fuentes) return;
  if (propio && url.pathname.endsWith("/app.json")) return;   // la versión siempre se consulta a la red
  e.respondWith(caches.open(V).then(async c => {
    const nav = req.mode === "navigate", key = nav ? "./index.html" : req;
    const hit = await c.match(key, { ignoreSearch: nav });
    const red = fetch(nav ? new Request("./index.html", { cache: "no-cache" }) : req).then(r => { if (r && (r.ok || r.type === "opaque")) c.put(key, r.clone()); return r; });
    if (nav) return Promise.race([red, new Promise((_, no) => setTimeout(no, 3000))]).catch(() => hit || red);
    return hit || red.catch(() => hit);
  }));
});
