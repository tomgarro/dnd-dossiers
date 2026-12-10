# Easter eggs · dnd-dossiers

## Dossier de Dieter (web) · Pacto con Shar
- **Qué hace:** al llegar leyendo a "The Pact with Shar", la luz de la página baja un poco (más oscura y contrastada). Al salir de esa sección, vuelve.
- **Cómo se activa:** scrollear hasta ese título en `dieter-dossier.html`.
- **Cómo se apaga:** se apaga solo al salir de la sección. Para quitarlo: borrar el `<script>` del final de la plantilla en `tools/build_web.py` y regenerar.

Los easter eggs de las hojas de combate están en el doc del proyecto (`EASTER_EGGS.md`).

## Tomo (ex Fogón, PWA) · Descanso de madrugada
- **Qué hace:** si tomás un **descanso largo** entre las 0 y las 6 de la mañana, el aviso cambia por uno con luna en vez del mensaje normal.
- **Cómo se activa:** tocar "Descanso largo" en la pestaña Combate de cualquier personaje, de madrugada.
- **Cómo se apaga:** en `mesa/index.html`, función `descanso()`, borrar la condición `hr < 6` del `toast(...)` (queda el mensaje normal).

## Tomo (ex Fogón, PWA) · Veinte justos
- **Qué hace:** si en el teclado de vida marcás exactamente **20**, el número brilla dorado y aparece una estrellita (✦), como un 20 natural.
- **Cómo se activa:** tocar Daño, Curar o Temp (o el anillo de HP) y marcar 20.
- **Cómo se apaga:** en `mesa/index.html`, borrar las condiciones `valor === "20"` en `teclado()` y en el manejador de teclas (`data-k`), y la regla `.pad .v.n20` del CSS.

## Tomo (ex Fogón) v1.5 · El fogón de la noche
- **Qué hace:** de noche (entre las 20 y las 5), la primera vez que abrís la lista de personajes, una luz anaranjada titila desde abajo unos segundos, como un fogón. Después se apaga sola.
- **Cómo se activa:** abrir Tomo de noche (una vez por apertura de la app).
- **Cómo se apaga:** se apaga solo. Para quitarlo: en `mesa/index.html` borrar las dos líneas marcadas con 🥚 al final de `roster()` y las reglas `#app.fuego::before` y `@keyframes fogon` del CSS.

## Tomo v1.9 · Smite
- **Qué hace:** al lanzar cualquier spell "Smite" desde las tarjetas, el aviso termina con una frase corta ("Por Arendal." o "Sin piedad.").
- **Cómo se activa:** pestaña Spells de Dieter, tocar Cast en un Smite (Searing, Thunderous, Wrathful, Branding…).
- **Cómo se apaga:** en `mesa/index.html`, función `castSpell()`, borrar la línea `const egg` y el `+ egg` del toast.

## Tomo v1.11 · Snicker-snack
- **Cómo se activa:** en la pestaña Catalog, agregá al Inventory un **Vorpal Sword**, un **Deck of Many Things** o un **Ring of Three Wishes**. El aviso trae una frase extra.
- **Cómo se apaga:** borrar la línea `const egg = …` en `catAgregar` (index.html) y dejar el toast sin `egg`.

## Tomo v1.13 · Todavía no te toca
- **Qué hace:** al tocar "Nat 20" en el panel de death saves, el aviso al levantarte con 1 HP cambia: Dieter recibe "Remember. Punish. Repeat." y los demás "Todavía no te toca."
- **Cómo se activa:** llegar a 0 HP y tocar "Nat 20" en Combate.
- **Cómo se apaga:** en `dsAccion` (mesa/index.html), línea con el comentario 🥚, dejar solo el texto "20 natural: te levantás con 1 HP."

## Vellum v1.16 · Los dados también duermen
- **Qué hace:** si subís la mesa a la nube entre las 00:00 y las 04:59, el aviso agrega "Los dados también duermen."
- **Cómo se activa:** Opciones → Sincronizar → Subir, de madrugada.
- **Cómo se apaga:** en `sync()` (mesa/index.html), línea con el comentario 🥚, dejar solo `"Mesa subida."`.
