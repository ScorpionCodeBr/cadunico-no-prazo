# CadÚnico no Prazo

**Su plazo del Cadastro Único, en lenguaje simple — sin internet, sin registro, sin adivinanzas.**

En la Acción de Calificación Catastral de 2026, el Ministerio de Desarrollo Social (MDS) de Brasil llamó a **11.294.149 familias** a actualizar el Cadastro Único (el registro único detrás del Bolsa Família, del beneficio BPC y de la Tarifa Social de Energía Eléctrica) — y, en el balance de septiembre de 2026, **el 45,2% aún no había regularizado**. Muchas familias pierden el beneficio no por fraude, sino por no saber **cuál es su plazo** (depende del mes de la última actualización y del "público" de la familia en la Revisión Catastral) ni **qué documentos pedirá el CRAS**.

**CadÚnico no Prazo** transforma las reglas públicas oficiales en respuestas directas, en su propio aparato, **100% sin conexión**:

- **Calculadora de plazos** — informe el mes/año de la última actualización y si la familia recibe Bolsa Família, BPC o Tarifa Social. El programa muestra las fechas para evitar el **bloqueo**, la **cancelación** y la **exclusión** — cada fecha con la regla y la fuente oficial de donde salió.
- **Lista de documentos** — qué llevar al CRAS según su familia (niños, personas mayores, un solo adulto, persona con discapacidad, responsable legal, trabajo informal, familia de una sola persona), separando lo **obligatorio** de lo que **ayuda**.
- **Explicador simple** — averiguación, revisión, bloqueo, suspensión y cancelación, sin lenguaje jurídico.

## Honestidad primero

- Las fechas vienen del **Cuadro 7 del Anexo I de la Instrucción Normativa Conjunta MDS nº 2/2026 (edición de agosto/2026)** y de las Preguntas Frecuentes oficiales del MDS (gov.br), verificadas el **31/12/2026**. Cada plazo aparece con su fuente.
- Donde la regla oficial es un **intervalo** (exclusión del Público 1) o **puede cambiar** (fechas de 2027 marcadas con "**" en el cuadro oficial), el programa muestra exactamente eso — **ninguna fecha es inventada**.
- Para la **Averiguación Catastral**, no existe un cuadro oficial por mes de actualización: el programa **se niega** a calcular una fecha exacta y explica el porqué.
- El programa **no accede a su registro**, no ve datos de nadie y **no actualiza** nada. No sustituye la convocatoria oficial, la aplicación Cadastro Único, el teléfono 121 ni el CRAS.

## Cómo usar

**En el navegador (sin instalar nada, sin servidor):** abra el sitio del proyecto — la calculadora y la lista de documentos del CRAS funcionan enteras en su aparato, desde la misma tabla de reglas verificada de la versión de línea de comandos.

```bash
# ¿Cuál es mi plazo? (familia beneficiaria, última actualización en ene/2024)
python -m cadunico_prazo prazo --ultima-atualizacao 01/2024 --beneficiario

# ¿Qué llevo al CRAS? (2 niños, 1 persona mayor, trabajo informal)
python -m cadunico_prazo documentos --criancas 2 --idosos 1 --trabalho-informal

# ¿Qué significa "bloqueio" (bloqueo)? (sin argumento: los cinco conceptos)
python -m cadunico_prazo explicar bloqueio
```

Requiere Python 3.10+. Solo biblioteca estándar: nada para instalar, nada de red.

## Nota de implementación abierta

Las ideas, la arquitectura y los métodos aquí publicados son abiertos: **cualquier país, gobierno, órgano público o regulador, institución o empresa puede aplicarlos e implementarlos — en todo o en parte, en lo que corresponda a su competencia y a su ordenamiento jurídico — adaptándolos a su realidad, sin necesidad de autorización.**

## Licencia

Código abierto bajo **AGPLv3**. Las reglas y los textos oficiales citados pertenecen a sus órganos emisores (MDS/Gobierno Federal de Brasil).

---

*Lea en [Português](README.pt-BR.md) o [English](README.md). Nota técnica completa: [docs/design.es.md](docs/design.es.md). Protocolo de actualización de las tablas: [docs/update-protocol.es.md](docs/update-protocol.es.md).*
