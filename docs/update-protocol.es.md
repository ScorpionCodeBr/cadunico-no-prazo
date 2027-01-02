# Protocolo de actualización de las tablas de reglas

Procedimiento repetible para reverificar y actualizar las tablas de
plazos cuando el MDS publique una nueva edición de la Instrucción
Normativa Conjunta nº 2/2026 (o de una instrucción sucesora). Quien
ejecute este protocolo no necesita conocer el proyecto: basta seguir
los pasos en orden. Tiempo esperado: menos de una hora cuando nada
cambia; un día de trabajo cuidadoso cuando la tabla cambia.

## Reglas que nunca cambian en este proceso

- **Nunca invente una fecha.** Si la nueva edición no define un
  público por mes de actualización (como la Verificación Catastral —
  AVE26), la calculadora sigue devolviendo "desconocido", con la
  explicación — nunca una fecha calculada desde otro cuadro.
- **Cada fecha lleva su regla y su fuente oficial.** Ninguna fecha
  entra en la tabla sin el cuadro/ítem del que fue copiada.
- **El intervalo sigue siendo intervalo.** Si la fuente oficial trae
  un intervalo (ej.: exclusión del Público 1) o una marca de "puede
  cambiar" (`**`), la tabla guarda intervalo y marca **por fecha** —
  nunca un día único inventado ni una marca genérica.
- **Documentos obligatorios y útiles quedan siempre separados**, en
  los tres idiomas.
- **Fuente única:** `src/cadunico_prazo/rules.py` es la única copia
  de la tabla. El sitio y la calculadora en el navegador se
  **generan** desde ella con `tools/build_site.py` — nunca edite la
  tabla a mano en HTML o JavaScript.

## Paso 1 — Verificar la fuente oficial

1. Abra la página oficial de legislación del MDS (gov.br), sección
   de instrucciones normativas de la Acción de Calificación
   Catastral, y descargue el PDF del Anexo I de la instrucción
   vigente.
2. Anote, de la primera página del PDF: número y fecha de la
   instrucción, **edición** (mes/año) y cuántas ediciones hubo (la
   introducción de cada edición resume lo que cambiaron las
   anteriores).
3. Revise también la página de Preguntas Frecuentes de la Acción de
   Calificación Catastral de 2026 en gov.br (fecha de actualización
   al pie de la página) y eventuales informes del Cadastro Único que
   citen la instrucción.
4. Registre la verificación — fecha, edición encontrada y dirección
   oficial — antes de tocar cualquier archivo.

**Si la edición es la misma ya codificada** (compare con el
encabezado de `rules.py` y con `SOURCE_IN2`): ninguna regla cambió.
Anote la verificación en el `CHANGELOG.md` (tres idiomas) y **pare
aquí** — el sello `RULES_AS_OF` **no** cambia, porque marca la fecha
de las reglas vigentes, no la de la última mirada.

## Paso 2 — Comparar, cuadro por cuadro

Con el PDF nuevo abierto, compare con `rules.py`, ítem por ítem:

- organización de los públicos (quién entra en cada público y por
  qué mes de actualización);
- cuadro de plazos de la Revisión (bloqueo, cancelación, exclusión)
  — fecha por fecha, público por público, **incluidas las marcas
  `**` separadas para bloqueo y cancelación**;
- cuadro de plazos de la Verificación (públicos definidos o no; qué
  fechas existen y para quién valen);
- fecha desde la cual una actualización cuenta como regularización;
- reglas citadas fuera de los cuadros y usadas por la herramienta
  (ej.: duración del bloqueo, regla de los 24 meses, exclusión a los
  48 meses, documentos del ítem de orientaciones generales,
  flexibilidades con fecha de fin);
- preguntas frecuentes citadas en `rules.py` (`SOURCE_FAQ`,
  `SOURCE_DOCS`) — número y texto de cada pregunta usada.

Anote cada diferencia como "antes → después", con el cuadro/ítem de
la fuente nueva. Una diferencia que no esté en esa lista no entra en
el código.

## Paso 3 — Actualizar la fuente única

1. Edite **solo** `src/cadunico_prazo/rules.py`: fechas, marcas `**`
   por fecha, intervalos de exclusión, textos de fuente (`SOURCE_*`)
   y el encabezado del módulo (edición, cuadros, notas de
   honestidad).
2. Actualice `RULES_AS_OF` a la fecha de esta reverificación — el
   sello cambia **siempre** que cambia cualquier regla.
3. Si surge un público nuevo o cambia la definición de un público,
   ajuste `calculator.py`/`checklist.py` solo donde lo mande la
   lista de diferencias del Paso 2 — y preserve el comportamiento de
   no inventar fecha para públicos sin tabla por mes.
4. Actualice los textos que citan fechas o cuadros: `docs/design.md`,
   `docs/design.pt-BR.md`, `docs/design.es.md`, los tres `README.*`
   y los ejemplos en `examples/` — siempre en los tres idiomas.

## Paso 4 — Probar

1. Ejecute primero las pruebas dirigidas a lo que cambió:
   `python -m pytest tests/ -k <patrón>` (y actualice las pruebas
   que codifican fechas antiguas, citando la nueva edición en el
   comentario).
2. Después ejecute la suite completa **una vez**:
   `python -m pytest tests/`.
3. La paridad JavaScript↔Python de la calculadora del sitio
   (`tests/test_web_calculator.py`) debe pasar sin excepción:
   garantiza que el navegador usa la misma tabla que `rules.py`.

## Paso 5 — Reconstruir el sitio y conferir

1. `python tools/build_site.py`
2. Confiera en el diff que las cuatro páginas cambiaron juntas
   cuando cambia la tabla: `index.html`, `pt/index.html`,
   `en/index.html`, `es/index.html` — y que el sello "reglas al"
   exhibido es el nuevo `RULES_AS_OF`.

## Paso 6 — Registrar y publicar

1. Entrada en el `CHANGELOG.md`, en los tres idiomas, con: edición
   antigua → edición nueva, ejemplos de fechas que cambiaron
   (antes → después), lo que **no** cambió y el nuevo sello de
   reglas.
2. Barrido de datos personales antes del commit: nombre del
   mantenedor (todas las variantes) y cualquier dato personal — el
   resultado debe ser **cero**. Sin autoría personal en commits o
   archivos.
3. Commit, push y, con el sitio en el aire, conferir HTTP 200 en
   `/`, `/pt/`, `/en/` y `/es/`.
4. Si la actualización cierra un hito del `docs/ROADMAP.md`,
   actualice la tabla y el porcentaje en el mismo commit.

## Registro de verificaciones

| Fecha | Edición encontrada | Resultado |
|---|---|---|
| 2026-12-31 | Agosto/2026 (4ª edición) | Tabla actualizada de la edición de marzo/2026 a la de agosto/2026 (Cuadro 7) |
| 2027-01-01 | Agosto/2026 (4ª edición) | Sin cambio; sello mantenido en 2026-12-31 |
| 2027-01-01 | Agosto/2026 (4ª edición) | Sin cambio; protocolo E4 documentado en este archivo |
| 2027-01-01 | Agosto/2026 (4ª edición) | Sin cambio; sello mantenido en 2026-12-31 |
| 2027-01-02 | Agosto/2026 (4ª edición) | Sin cambio; sello mantenido en 2026-12-31 |
