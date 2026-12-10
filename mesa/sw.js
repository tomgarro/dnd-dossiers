/* Vellum (ex Tomo, Fogón y Mesa) · service worker: la app, los spells y los dossiers quedan en caché para usar sin conexión. */
const V = "mesa-1.16.0";
const BASE = ["./", "./index.html", "./manifest.webmanifest", "./spells.json", "./catalog.json", "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png",
  "./img/dieter.webp", "./img/eclipso.webp", "./img/nabi.webp", "./img/narxira.webp", "./img/ront.webp",
  "./dossiers/dieter.txt", "./dossiers/eclipso.txt", "./dossiers/nabi.txt", "./dossiers/narxira.txt", "./dossiers/ront.txt"];

self.addEventListener("install", e => { e.waitUntil(caches.open(V).then(c => c.addAll(BASE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
/* Cache first (fast and offline); refreshed in the background for next time. */
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const propio = url.origin === location.origin, fuentes = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (!propio && !fuentes) return;
  e.respondWith(caches.open(V).then(async c => {
    const key = req.mode === "navigate" ? "./index.html" : req;
    const hit = await c.match(key, { ignoreSearch: req.mode === "navigate" });
    const red = fetch(req).then(r => { if (r && (r.ok || r.type === "opaque")) c.put(key, r.clone()); return r; }).catch(() => hit);
    return hit || red;
  }));
});
