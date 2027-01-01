# CadÚnico no Prazo — Nota Técnica

## 1. El problema

El Cadastro Único es la puerta de entrada al Bolsa Família, al beneficio BPC y a la Tarifa Social de Energía Eléctrica en Brasil. Para mantener la base confiable, el MDS realiza la **Acción de Calificación Catastral**. En la acción de 2026, según el propio MDS, **11.294.149 familias** fueron incluidas en los procesos de calificación; en el balance de septiembre de 2026, **el 45,2% de las familias llamadas en la revisión aún no había regularizado** su registro. En 2025, 6,4 millones de familias pasaron por procesos de calificación.

La familia pierde el beneficio, la mayoría de las veces, sin mala fe: no sabe **cuál es su plazo** — porque el plazo depende del mes de la última actualización y del grupo ("público") en el que cayó — ni **qué documentos pedirá el CRAS**. La información oficial existe, pero está repartida en una instrucción normativa de decenas de páginas, cuadros y preguntas frecuentes.

## 2. Qué hace esta herramienta

**CadÚnico no Prazo** es un programa gratuito, de código abierto y **100% sin conexión** que transforma las reglas públicas oficiales en tres respuestas simples:

1. **Calculadora de plazos** — la familia informa el mes/año de la última actualización y si recibe beneficio; el programa dice en qué público de la Revisión Catastral 2026 está y muestra las fechas para evitar el **bloqueo**, la **cancelación** y la **exclusión**, cada fecha acompañada de la regla y de la fuente oficial de donde salió.
2. **Lista de documentos del CRAS** — generada según la composición de la familia (niños, personas mayores, un solo adulto, persona con discapacidad, responsable legal, trabajo informal, familia de una sola persona), separando lo **obligatorio** de lo que solo **ayuda**.
3. **Explicador en lenguaje simple** — la diferencia entre averiguación, revisión, bloqueo, suspensión y cancelación.

## 3. Las reglas, verificadas en las fuentes oficiales

Reglas verificadas el **31/12/2026** en las fuentes oficiales del MDS (gov.br):

- **Actualización cada 24 meses** — el Cadastro Único debe actualizarse al menos cada 24 meses, aunque nada haya cambiado en la familia (Decreto nº 11.016/2022; Portaria MC nº 810/2022). Las familias beneficiarias pueden ser convocadas entre los 18 y los 24 meses (Ley nº 15.077/2024).
- **Revisión Catastral 2026 (REV26)** — las familias beneficiarias (Bolsa Família, BPC o Tarifa Social) se dividieron en públicos por el mes de la última actualización: Público 1 = hasta noviembre/2023; Público 2 = diciembre/2023; Públicos 3 a 15 = enero/2024 a enero/2025, uno por mes. Las fechas límite de bloqueo y cancelación de cada público están en el **Cuadro 7 del Anexo I de la Instrucción Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, del 30/01/2026 (edición de agosto/2026)** — la edición de mayo/2026 prorrogó los plazos de la Revisión, y la de agosto/2026 es la vigente. Las familias **sin** beneficio y sin actualizar desde diciembre/2023 forman el Público 16: para ellas no hay bloqueo ni cancelación, solo exclusión.
- **Exclusión a los 48 meses** — sin actualización, el registro se excluye en el mes en que completa 48 meses desactualizado (Portaria MC nº 810/2022, art. 27). Para el Público 1, el cuadro oficial presenta un **intervalo** (marzo/2027 a noviembre/2027), porque ese público reúne muchos meses distintos — la herramienta muestra el intervalo y el mes de los 48 meses de la familia, nunca un día inventado.
- **Regularización** — cuenta como regularizada la actualización realizada a partir del **12/01/2026** (IN Conjunta nº 2/2026, Anexo I, ítem 4.2).
- **Documentos obligatorios** — Responsable Familiar: CPF (de preferencia) o Título de Elector, documento de identificación con foto y comprobante de residencia (o declaración de residencia firmada). Demás personas de la familia: al menos un documento de una lista oficial (CPF, certificados, RG, Libreta de Trabajo, Título de Elector, RANI para indígenas). Responsable Legal: CPF y prueba de la guarda/tutela/curatela, más los documentos de la persona representada. Familias de una sola persona: inclusión del documento con foto en el sistema y firma del Término de Responsabilidad (IN Conjunta nº 4/2023), con excepciones para familias indígenas, quilombolas y en situación de calle (Portaria MC nº 810/2022; IN Conjunta nº 2/2026, Anexo I, ítem 10; Preguntas Frecuentes del MDS, pregunta 75).
- **BPC** — un registro desactualizado por más de 24 meses puede generar notificación del INSS, bloqueo (por hasta dos pagos), suspensión y, 30 días después, cese del beneficio (IN Conjunta nº 2/2026, Anexo I, ítem 5.4).

### Lo que la herramienta se niega a inventar

- **Averiguación Catastral 2026 (AVE26):** desde la edición de mayo/2026, la Averiguación tiene un público único (familias sin beneficio, elegidas por señales de divergencia — composición familiar o ingresos CNIS), y no por el mes de la última actualización. No existe un cuadro oficial que vincule el mes de la última actualización con un plazo de la Averiguación. El único plazo del cuadro oficial de la Averiguación (Cuadro 6) es la fecha para evitar la exclusión, 12/08/2027, válida para quien fue efectivamente llamado a ese público. Por eso, para quien fue llamado por la Averiguación, la herramienta **no calcula una fecha exacta**: explica el porqué y orienta a la familia a seguir el plazo de su propia convocatoria.
- **Las fechas marcadas con "\*\*" en el cuadro oficial** (en la edición de agosto/2026: la cancelación de los Públicos 7 a 9 y los plazos de 2027 de los Públicos 10 a 15) pueden cambiar según el calendario operativo de 2027. La herramienta muestra la fecha oficial **y** ese aviso, juntos.
- Los municipios en situación de emergencia o calamidad reconocida pueden tener plazos prorrogados por la gestión del programa — la herramienta no conoce el municipio de la familia y lo dice.

## 4. Los cinco conceptos, en lenguaje simple

- **Averiguación catastral** — una verificación: el gobierno cruza el registro con otras bases y llama a la familia si hay una diferencia (quién vive en la casa, los ingresos).
- **Revisión catastral** — la llamada a quienes llevan más de 24 meses sin actualizar.
- **Bloqueo** — el pago queda retenido, pero el beneficio sigue existiendo; en el proceso de calificación dura hasta tres meses, y la regularización libera los valores según la regla del programa.
- **Suspensión** — en las reglas del BPC, después de la notificación y del bloqueo sin actualización, el pago deja de enviarse; la persona tiene 30 días para actualizar antes del cese.
- **Cancelación** — el beneficio termina; el regreso depende de la reversión por la gestión municipal o de un nuevo análisis. Sin actualizar por 48 meses, el registro es **excluido**.

## 5. Límites honestos

- La herramienta **no accede** al Cadastro Único, **no ve** datos de ninguna familia y **no actualiza** ningún registro. Trabaja solo con las reglas públicas y con lo que la propia familia escribe, en su aparato, sin internet.
- **No sustituye** la convocatoria oficial (que puede traer la fecha exacta de la familia), la aplicación Cadastro Único, el teléfono 121 ni la atención en el CRAS.
- Las reglas son las verificadas en la fecha indicada por el programa ("reglas en"). Si el MDS publica una nueva edición de la instrucción normativa, los cuadros deben actualizarse — el código guarda cada fecha junto a su fuente justamente para que esa verificación sea posible. El procedimiento repetible de esa reverificación y actualización está documentado en `docs/update-protocol.es.md`.

## 6. Arquitectura

Python puro, solo biblioteca estándar, sin red: `rules.py` guarda los cuadros oficiales con sus fuentes; `calculator.py` transforma mes/año + situación de la familia en la línea de tiempo de plazos; `checklist.py` arma la lista de documentos por composición familiar; `explainer.py` trae los conceptos en lenguaje simple; `cli.py` es la interfaz de línea de comandos. Las pruebas automatizadas cubren los meses de frontera de cada público, los años bisiestos, las composiciones de la lista de documentos y los casos en que ninguna fecha puede calcularse.
