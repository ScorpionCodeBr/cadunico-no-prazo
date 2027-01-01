"use strict";
/* CadÚnico no Prazo — static in-browser calculator and CRAS checklist.
 *
 * No server, no network, no data leaves the device. The rule data is
 * injected by tools/build_site.py from src/cadunico_prazo/rules.py
 * (the same table the Python CLI uses) into a JSON block on each page:
 * <script id="cad-data" type="application/json">.
 *
 * Honesty rules, mirrored from the Python calculator:
 * - Averiguação (averiguacao) NEVER returns a computed date: its cohort
 *   is not defined by the month of the last update, so the result is
 *   status "unknown_cohort" with an explanation and no steps.
 * - Every step carries its rule and its official source.
 * - Mandatory and helpful documents are always separate lists.
 */
(function () {

var MONTHS = {
  pt: ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"],
  en: ["January","February","March","April","May","June","July","August","September","October","November","December"],
  es: ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
};

var S = {
pt: {
  monthOf: function (label) { return label; },
  aveSummary: "Não é possível calcular uma data exata para a Averiguação Cadastral 2026 só com o mês da última atualização. Na edição de agosto/2026 da norma, a Averiguação tem um público único (Público 1), formado por famílias SEM benefício escolhidas por sinais de divergência no cadastro (quem mora na casa ou pessoas excluídas após o cruzamento de renda do CNIS) — e não pelo mês da última atualização. Por isso o prazo da sua família é o que está na convocação que ela recebeu (mensagem no aplicativo do Cadastro Único, carta ou aviso do CRAS). Não aceite um prazo calculado por fora: confira a convocação ou ligue 121.",
  aveWarn1: function (d) { return "Se a sua família foi chamada para o Público 1 da Averiguação 2026, o quadro oficial (Quadro 6) traz UMA data: regularizar até " + d.aveExclusion + " para evitar a exclusão do cadastro. Para esse público NÃO há bloqueio nem cancelamento de benefício. Vale como regularização a atualização feita a partir de " + d.aveFrom + "."; },
  aveWarn2: "A Averiguação confere diferenças entre o cadastro e outras bases do governo (por exemplo, quem mora na casa ou a renda). Para regularizar na Averiguação, a regra exige entrevista em casa para todas as famílias, com exceções (área de violência, local de difícil acesso, calamidade, família indígena ou quilombola, situação de rua, entre outras).",
  revSummary: function (p) { return "Sua família está na Revisão Cadastral 2026 (Público " + p + "). Veja os prazos abaixo — cada um com a regra oficial de onde ele saiu."; },
  blockTitle: "Atualize até esta data para evitar o BLOQUEIO do Bolsa Família",
  cancelTitle: "Atualize até esta data para evitar o CANCELAMENTO do Bolsa Família e da Tarifa Social",
  blockRule: function (p, label) { return "Sua família está no Público " + p + " da Revisão Cadastral 2026, definido pelo mês da última atualização (" + label + ")."; },
  cancelRule: "Se o cadastro continuar sem atualização depois do bloqueio, o benefício é cancelado.",
  exclusionTitle: "Exclusão do Cadastro Único",
  exclusionRule: function (note) { return "Sem atualização, o cadastro é excluído no mês em que completa 48 meses desatualizado. No quadro oficial, a entrada deste público é: '" + note + "'."; },
  regularFrom: function (d) { return "Vale como regularização qualquer atualização feita a partir de " + d.regularisationFrom + "."; },
  blockWarn: "Bloqueio não é cancelamento: no bloqueio, o pagamento fica retido por até três meses e depois o benefício é cancelado se o cadastro continuar sem regularização (IN Conjunta nº 2/2026, Anexo I, item 5.2.1, edição de agosto/2026).",
  mayChangeWarn: "ATENÇÃO: no quadro oficial, uma ou mais datas deste público estão marcadas com '**': elas podem mudar no fim de 2026, conforme o calendário operacional de 2027. Confira a convocação da sua família antes de confiar só nesta data.",
  notCalledBenSummary: "Pelo mês da última atualização, sua família NÃO entra na Revisão Cadastral 2026: a revisão chamou quem atualizou por último entre dezembro de 2023 (ou antes) e janeiro de 2025. Mesmo assim, o cadastro tem prazo geral de validade — veja abaixo.",
  generalTitle: "Prazo geral: atualize de novo até",
  generalRule: "O Cadastro Único deve ser atualizado pelo menos a cada 24 meses, mesmo que nada tenha mudado na família.",
  summonsTitle: "Convocação do Bolsa Família pode chegar a partir de",
  summonsRule: "Famílias beneficiárias podem ser convocadas para atualizar entre 18 e 24 meses depois da última atualização (Lei nº 15.077/2024).",
  changeWarn: "Atualize antes do prazo sempre que algo mudar na família: endereço, renda, quem mora na casa, nascimento ou morte de alguém.",
  p16Summary: "Sua família está no Público 16 da Revisão Cadastral 2026 (famílias sem Bolsa Família, BPC ou Tarifa Social, com última atualização até dezembro de 2023). Para este público NÃO existe bloqueio nem cancelamento de benefício — o risco é a exclusão do cadastro.",
  p16Rule: "A exclusão acontece no mês em que o cadastro completa 48 meses sem atualização, dentro da janela oficial de janeiro de 2027 a dezembro de 2027 do Quadro 7. O mês exato depende da data da última atualização da sua família.",
  p16Warn2: "Mesmo sem benefício hoje, ficar fora do Cadastro Único atrapalha o acesso futuro a programas sociais.",
  notCalledSummary: "Pelo mês da última atualização, sua família NÃO entra na Revisão Cadastral 2026. Vale o prazo geral de atualização do Cadastro Único.",
  notCalledWarn: "Se a família passar a receber Bolsa Família, BPC ou Tarifa Social, ela pode ser chamada em uma próxima revisão.",
  ruleLabel: "Regra", sourceLabel: "Fonte", warnLabel: "ATENÇÃO",
  mandatoryTitle: "DOCUMENTOS OBRIGATÓRIOS", helpfulTitle: "NÃO É OBRIGATÓRIO, MAS AJUDA", notesTitle: "OBSERVAÇÕES",
  freeNote: "A atualização é GRATUITA e feita com um entrevistador, no CRAS ou no posto do Cadastro Único da sua cidade. Ninguém pode cobrar taxa para agendar ou atualizar.",
  printTitle: "RESUMO DE UMA PÁGINA — LEVE AO CRAS",
  printNoDeadline: "Prazos: calcule os prazos acima para incluir aqui as datas da sua família.",
  printNoDocs: "Documentos: monte a lista de documentos acima para incluir aqui os documentos da sua família."
},
en: {
  monthOf: function (label) { return label; },
  aveSummary: "An exact date for the 2026 Cadastral Cross-Checking (Averiguação) cannot be computed from the month of the last update alone. In the August/2026 edition of the rule, the Cross-Checking has a single cohort (Público 1) of families WITHOUT a benefit, selected by signs of inconsistency in the registry (who lives in the home, or members removed after the CNIS income cross-check) — not by the month of the last update. Your family's deadline is therefore the one in the summons it received (message in the Cadastro Único app, letter or CRAS notice). Do not trust a deadline computed elsewhere: check the summons or call 121.",
  aveWarn1: function (d) { return "If your family was called into Público 1 of the 2026 Cross-Checking, the official table (Table 6) gives ONE date: regularise by " + d.aveExclusion + " to avoid exclusion from the registry. For this cohort there is NO blocking or cancellation of benefits. An update made on or after " + d.aveFrom + " counts as regularisation."; },
  aveWarn2: "The Cross-Checking compares the registry with other government databases (for example, who lives in the home, or income). To regularise in the Cross-Checking, the rule requires a home interview for all families, with exceptions (area of violence, hard-to-reach location, disaster, indigenous or quilombola family, street situation, among others).",
  revSummary: function (p) { return "Your family is in the 2026 Cadastral Review (Público " + p + "). See the deadlines below — each with the official rule behind it."; },
  blockTitle: "Update by this date to avoid BLOCKING of Bolsa Família",
  cancelTitle: "Update by this date to avoid CANCELLATION of Bolsa Família and the Social Electricity Tariff",
  blockRule: function (p, label) { return "Your family is in Público " + p + " of the 2026 Cadastral Review, defined by the month of the last update (" + label + ")."; },
  cancelRule: "If the registry remains outdated after blocking, the benefit is cancelled.",
  exclusionTitle: "Exclusion from the Cadastro Único",
  exclusionRule: function (note) { return "Without an update, the registry is excluded in the month it completes 48 months outdated. In the official table, this cohort's entry reads (in Portuguese): '" + note + "'."; },
  regularFrom: function (d) { return "An update made on or after " + d.regularisationFrom + " counts as regularisation."; },
  blockWarn: "Blocking is not cancellation: in blocking, payment is withheld for up to three months and the benefit is then cancelled if the registry is still not regularised (Joint Normative Instruction nº 2/2026, Annex I, item 5.2.1, August/2026 edition).",
  mayChangeWarn: "WARNING: in the official table, one or more of this cohort's dates are marked '**': they may change at the end of 2026, under the 2027 operational calendar. Check your family's summons before relying on this date alone.",
  notCalledBenSummary: "By the month of the last update, your family is NOT in the 2026 Cadastral Review: the review called families whose last update was between December 2023 (or earlier) and January 2025. The registry still has a general validity deadline — see below.",
  generalTitle: "General deadline: update again by",
  generalRule: "The Cadastro Único must be updated at least every 24 months, even if nothing changed in the family.",
  summonsTitle: "A Bolsa Família summons may arrive from",
  summonsRule: "Beneficiary families may be summoned to update between 18 and 24 months after the last update (Law nº 15.077/2024).",
  changeWarn: "Update before the deadline whenever something changes in the family: address, income, who lives in the home, a birth or a death.",
  p16Summary: "Your family is in Público 16 of the 2026 Cadastral Review (families without Bolsa Família, BPC or the Social Tariff, last update up to December 2023). For this cohort there is NO blocking or cancellation of benefits — the risk is exclusion from the registry.",
  p16Rule: "Exclusion happens in the month the registry completes 48 months without an update, inside the official January 2027 to December 2027 window of Table 7. The exact month depends on your family's last update date.",
  p16Warn2: "Even without a benefit today, being out of the Cadastro Único hinders future access to social programmes.",
  notCalledSummary: "By the month of the last update, your family is NOT in the 2026 Cadastral Review. The general Cadastro Único update deadline applies.",
  notCalledWarn: "If the family starts receiving Bolsa Família, BPC or the Social Tariff, it may be called in a future review.",
  ruleLabel: "Rule", sourceLabel: "Source", warnLabel: "WARNING",
  mandatoryTitle: "MANDATORY DOCUMENTS", helpfulTitle: "NOT MANDATORY, BUT HELPFUL", notesTitle: "NOTES",
  freeNote: "Updating is FREE and done with an interviewer, at the CRAS office or your city's Cadastro Único post. Nobody may charge a fee to book or update.",
  printTitle: "ONE-PAGE SUMMARY — TAKE IT TO THE CRAS OFFICE",
  printNoDeadline: "Deadlines: compute the deadlines above to include your family's dates here.",
  printNoDocs: "Documents: build the document checklist above to include your family's documents here."
},
es: {
  monthOf: function (label) { return label; },
  aveSummary: "No es posible calcular una fecha exacta para la Verificación Catastral 2026 (Averiguação) solo con el mes de la última actualización. En la edición de agosto/2026 de la norma, la Verificación tiene un público único (Público 1), formado por familias SIN beneficio elegidas por señales de divergencia en el registro (quién vive en la casa o personas excluidas tras el cruce de ingresos del CNIS) — y no por el mes de la última actualización. Por eso el plazo de su familia es el de la convocatoria que recibió (mensaje en la aplicación del Cadastro Único, carta o aviso del CRAS). No acepte un plazo calculado por fuera: consulte la convocatoria o llame al 121.",
  aveWarn1: function (d) { return "Si su familia fue llamada al Público 1 de la Verificación 2026, el cuadro oficial (Cuadro 6) trae UNA fecha: regularizar hasta el " + d.aveExclusion + " para evitar la exclusión del registro. Para este público NO hay bloqueo ni cancelación de beneficio. Vale como regularización la actualización hecha a partir del " + d.aveFrom + "."; },
  aveWarn2: "La Verificación compara el registro con otras bases del gobierno (por ejemplo, quién vive en la casa o los ingresos). Para regularizar en la Verificación, la regla exige entrevista en casa para todas las familias, con excepciones (zona de violencia, lugar de difícil acceso, calamidad, familia indígena o quilombola, situación de calle, entre otras).",
  revSummary: function (p) { return "Su familia está en la Revisión Catastral 2026 (Público " + p + "). Vea los plazos abajo — cada uno con la regla oficial de donde salió."; },
  blockTitle: "Actualice hasta esta fecha para evitar el BLOQUEO del Bolsa Família",
  cancelTitle: "Actualice hasta esta fecha para evitar la CANCELACIÓN del Bolsa Família y de la Tarifa Social",
  blockRule: function (p, label) { return "Su familia está en el Público " + p + " de la Revisión Catastral 2026, definido por el mes de la última actualización (" + label + ")."; },
  cancelRule: "Si el registro sigue sin actualización después del bloqueo, el beneficio se cancela.",
  exclusionTitle: "Exclusión del Cadastro Único",
  exclusionRule: function (note) { return "Sin actualización, el registro se excluye en el mes en que completa 48 meses desactualizado. En el cuadro oficial, la entrada de este público dice (en portugués): '" + note + "'."; },
  regularFrom: function (d) { return "Vale como regularización cualquier actualización hecha a partir del " + d.regularisationFrom + "."; },
  blockWarn: "Bloqueo no es cancelación: en el bloqueo, el pago queda retenido por hasta tres meses y después el beneficio se cancela si el registro sigue sin regularización (Instrucción Normativa Conjunta nº 2/2026, Anexo I, ítem 5.2.1, edición de agosto/2026).",
  mayChangeWarn: "ATENCIÓN: en el cuadro oficial, una o más fechas de este público están marcadas con '**': pueden cambiar a fin de 2026, según el calendario operativo de 2027. Consulte la convocatoria de su familia antes de confiar solo en esta fecha.",
  notCalledBenSummary: "Por el mes de la última actualización, su familia NO entra en la Revisión Catastral 2026: la revisión llamó a quienes actualizaron por última vez entre diciembre de 2023 (o antes) y enero de 2025. Aun así, el registro tiene un plazo general de validez — vea abajo.",
  generalTitle: "Plazo general: actualice de nuevo hasta",
  generalRule: "El Cadastro Único debe actualizarse al menos cada 24 meses, aunque nada haya cambiado en la familia.",
  summonsTitle: "La convocatoria del Bolsa Família puede llegar a partir de",
  summonsRule: "Las familias beneficiarias pueden ser convocadas para actualizar entre 18 y 24 meses después de la última actualización (Ley nº 15.077/2024).",
  changeWarn: "Actualice antes del plazo siempre que algo cambie en la familia: dirección, ingresos, quién vive en la casa, nacimiento o muerte de alguien.",
  p16Summary: "Su familia está en el Público 16 de la Revisión Catastral 2026 (familias sin Bolsa Família, BPC ni Tarifa Social, con última actualización hasta diciembre de 2023). Para este público NO existe bloqueo ni cancelación de beneficio — el riesgo es la exclusión del registro.",
  p16Rule: "La exclusión ocurre en el mes en que el registro completa 48 meses sin actualización, dentro de la ventana oficial de enero de 2027 a diciembre de 2027 del Cuadro 7. El mes exacto depende de la fecha de la última actualización de su familia.",
  p16Warn2: "Aunque hoy no tenga beneficio, quedar fuera del Cadastro Único dificulta el acceso futuro a programas sociales.",
  notCalledSummary: "Por el mes de la última actualización, su familia NO entra en la Revisión Catastral 2026. Vale el plazo general de actualización del Cadastro Único.",
  notCalledWarn: "Si la familia pasa a recibir Bolsa Família, BPC o Tarifa Social, puede ser llamada en una próxima revisión.",
  ruleLabel: "Regla", sourceLabel: "Fuente", warnLabel: "ATENCIÓN",
  mandatoryTitle: "DOCUMENTOS OBLIGATORIOS", helpfulTitle: "NO ES OBLIGATORIO, PERO AYUDA", notesTitle: "OBSERVACIONES",
  freeNote: "La actualización es GRATUITA y se hace con un entrevistador, en el CRAS o en el puesto del Cadastro Único de su ciudad. Nadie puede cobrar una tasa para agendar o actualizar.",
  printTitle: "RESUMEN DE UNA PÁGINA — LLÉVELO AL CRAS",
  printNoDeadline: "Plazos: calcule los plazos arriba para incluir aquí las fechas de su familia.",
  printNoDocs: "Documentos: arme la lista de documentos arriba para incluir aquí los documentos de su familia."
}};

var CHECKLIST = {
pt: {
  memberDocs: "Para CADA pessoa da família, pelo menos UM destes documentos: CPF (de preferência), Certidão de Nascimento, Certidão de Casamento, Carteira de Identidade (RG), Carteira de Trabalho ou Título de Eleitor. Para indígenas que só tenham esse documento, vale a Certidão Administrativa de Nascimento do Indígena (RANI).",
  guardian1: "Responsável Legal: CPF e o documento que prova a guarda, a tutela ou a curatela da pessoa representada.",
  guardian2: "Da pessoa representada: CPF (de preferência) ou Título de Eleitor; documento de identificação com foto; comprovante de residência ou, se não tiver, declaração de residência assinada pelo Responsável Legal.",
  guardianBpc: "Se a pessoa representada recebe ou vai pedir o BPC, o cadastro dela precisa estar atualizado: o INSS pode notificar, bloquear e até suspender o BPC de cadastro desatualizado há mais de 24 meses (IN Conjunta nº 2/2026, Anexo I, item 5.4).",
  exempt: "Responsável Familiar de família indígena, quilombola ou em situação de rua: NÃO é obrigatório apresentar CPF/Título de Eleitor, documento com foto nem comprovante de residência — qualquer documento aceito pelo Cadastro Único pode ser apresentado.",
  head1: "Responsável Familiar: CPF (de preferência) ou Título de Eleitor.",
  head2: "Responsável Familiar: documento de identificação COM FOTO (RG, carteira de motorista ou carteira de trabalho, por exemplo).",
  head3: "Comprovante de residência (conta de luz, água ou telefone, por exemplo) OU, se não tiver, uma declaração de residência assinada pelo próprio Responsável Familiar — o modelo é gratuito e está no site do MDS.",
  single: "Família de uma pessoa só (unipessoal): o documento oficial com foto será incluído no sistema e é preciso assinar o Termo de Responsabilidade (Instrução Normativa Conjunta nº 4/2023), salvo se a família for indígena, quilombola ou estiver em situação de rua.",
  singleNote: "Para famílias unipessoais que recebem Bolsa Família ou BPC e estão na Revisão 2026: até 30 de junho de 2027, a atualização pode ser feita no posto de atendimento, sem esperar entrevista em casa (Portaria MDS nº 1.199/2026; IN Conjunta nº 2/2026, Anexo I, itens 4.5 e 4.19, edição de agosto/2026). A entrevista em casa volta a ser obrigatória a partir de 1º de julho de 2027, com exceções (área de violência, local de difícil acesso, calamidade, família indígena ou quilombola, situação de rua, entre outras). Pergunte no CRAS como fica no seu caso.",
  childrenNote: function (n) { return "Para " + (n > 1 ? "as " + n + " crianças/adolescentes" : "a " + n + " criança/adolescente") + ": vale o documento de cada um da lista acima — na prática, a Certidão de Nascimento ou o CPF da criança/adolescente."; },
  school: "Comprovante de matrícula escolar das crianças e jovens até 17 anos (NÃO é obrigatório, mas ajuda no atendimento).",
  elderlyNote: "Para as pessoas idosas da família: vale o documento de cada uma da lista acima (CPF, RG, Certidão de Casamento ou Carteira de Trabalho, por exemplo).",
  elderlyBpc: "Pessoa idosa ou com deficiência que recebe BPC: manter o cadastro atualizado é o que evita a notificação e o bloqueio do benefício pelo INSS.",
  singleParent: "Família com um só adulto responsável pelas crianças: a lista oficial NÃO pede nenhum documento extra por isso. Leve os seus documentos e os das crianças, da lista acima.",
  informal: "Trabalho informal: a lista oficial NÃO exige comprovante de renda. Se tiver Carteira de Trabalho (mesmo sem registro), ela serve como documento de identificação de membro da família.",
  addressHelp: "Comprovante de endereço, de preferência a conta de luz (ajuda também para a Tarifa Social de Energia Elétrica)."
},
en: {
  memberDocs: "For EACH person in the family, at least ONE of these documents: CPF (preferred), Birth Certificate, Marriage Certificate, Identity Card (RG), Work Card or Voter ID. For indigenous people who only have it, the Indigenous Birth Administrative Certificate (RANI) is accepted.",
  guardian1: "Legal Guardian: CPF and the document proving guardianship, tutelage or curatorship of the represented person.",
  guardian2: "For the represented person: CPF (preferred) or Voter ID; photo identification document; proof of residence or, if none, a residence declaration signed by the Legal Guardian.",
  guardianBpc: "If the represented person receives or will apply for the BPC, their registry must be up to date: the INSS may notify, block and even suspend the BPC of a registry outdated for more than 24 months (Joint Normative Instruction nº 2/2026, Annex I, item 5.4).",
  exempt: "Family Head of an indigenous, quilombola or street-situation family: it is NOT mandatory to present CPF/Voter ID, a photo document or proof of residence — any document accepted by the Cadastro Único may be presented.",
  head1: "Family Head: CPF (preferred) or Voter ID.",
  head2: "Family Head: identification document WITH PHOTO (RG, driver's licence or work card, for example).",
  head3: "Proof of residence (electricity, water or phone bill, for example) OR, if none, a residence declaration signed by the Family Head — the template is free on the MDS website.",
  single: "Single-person family: the official photo document will be entered into the system and the Term of Responsibility must be signed (Joint Normative Instruction nº 4/2023), unless the family is indigenous, quilombola or in a street situation.",
  singleNote: "For single-person families receiving Bolsa Família or BPC in the 2026 Review: until 30 June 2027, the update may be done at the service post, without waiting for a home interview (MDS Ordinance nº 1.199/2026; Joint Normative Instruction nº 2/2026, Annex I, items 4.5 and 4.19, August/2026 edition). The home interview becomes mandatory again from 1 July 2027, with exceptions. Ask at the CRAS office how this applies to you.",
  childrenNote: function (n) { return "For the " + n + (n > 1 ? " children/adolescents" : " child/adolescent") + ": each one's document from the list above counts — in practice, the child's Birth Certificate or CPF."; },
  school: "School enrolment proof for children and young people up to 17 (NOT mandatory, but it helps).",
  elderlyNote: "For the elderly members of the family: each one's document from the list above counts (CPF, RG, Marriage Certificate or Work Card, for example).",
  elderlyBpc: "An elderly person or person with a disability receiving the BPC: keeping the registry up to date is what avoids notification and blocking of the benefit by the INSS.",
  singleParent: "Family with a single adult responsible for the children: the official list asks for NO extra document for this. Take your documents and the children's, from the list above.",
  informal: "Informal work: the official list does NOT require proof of income. If you have a Work Card (even without a formal registration), it works as a family member's identification document.",
  addressHelp: "Proof of address, preferably the electricity bill (it also helps for the Social Electricity Tariff)."
},
es: {
  memberDocs: "Para CADA persona de la familia, al menos UNO de estos documentos: CPF (de preferencia), Certificado de Nacimiento, Certificado de Matrimonio, Documento de Identidad (RG), Libreta de Trabajo o Título de Elector. Para indígenas que solo tengan ese documento, vale el Certificado Administrativo de Nacimiento del Indígena (RANI).",
  guardian1: "Responsable Legal: CPF y el documento que prueba la guarda, la tutela o la curatela de la persona representada.",
  guardian2: "De la persona representada: CPF (de preferencia) o Título de Elector; documento de identificación con foto; comprobante de residencia o, si no tiene, declaración de residencia firmada por el Responsable Legal.",
  guardianBpc: "Si la persona representada recibe o va a pedir el BPC, su registro debe estar actualizado: el INSS puede notificar, bloquear e incluso suspender el BPC de un registro desactualizado hace más de 24 meses (Instrucción Normativa Conjunta nº 2/2026, Anexo I, ítem 5.4).",
  exempt: "Responsable Familiar de familia indígena, quilombola o en situación de calle: NO es obligatorio presentar CPF/Título de Elector, documento con foto ni comprobante de residencia — puede presentarse cualquier documento aceptado por el Cadastro Único.",
  head1: "Responsable Familiar: CPF (de preferencia) o Título de Elector.",
  head2: "Responsable Familiar: documento de identificación CON FOTO (RG, licencia de conducir o libreta de trabajo, por ejemplo).",
  head3: "Comprobante de residencia (cuenta de luz, agua o teléfono, por ejemplo) O, si no tiene, una declaración de residencia firmada por el propio Responsable Familiar — el modelo es gratuito y está en el sitio del MDS.",
  single: "Familia de una sola persona (unipersonal): el documento oficial con foto se incluirá en el sistema y hay que firmar el Término de Responsabilidad (Instrucción Normativa Conjunta nº 4/2023), salvo si la familia es indígena, quilombola o está en situación de calle.",
  singleNote: "Para familias unipersonales que reciben Bolsa Família o BPC y están en la Revisión 2026: hasta el 30 de junio de 2027, la actualización puede hacerse en el puesto de atención, sin esperar entrevista en casa (Ordenanza MDS nº 1.199/2026; Instrucción Normativa Conjunta nº 2/2026, Anexo I, ítems 4.5 y 4.19, edición de agosto/2026). La entrevista en casa vuelve a ser obligatoria desde el 1º de julio de 2027, con excepciones. Pregunte en el CRAS cómo queda en su caso.",
  childrenNote: function (n) { return "Para " + (n > 1 ? "los " + n + " niños/adolescentes" : "el " + n + " niño/adolescente") + ": vale el documento de cada uno de la lista de arriba — en la práctica, el Certificado de Nacimiento o el CPF del niño/adolescente."; },
  school: "Comprobante de matrícula escolar de los niños y jóvenes hasta 17 años (NO es obligatorio, pero ayuda en la atención).",
  elderlyNote: "Para las personas mayores de la familia: vale el documento de cada una de la lista de arriba (CPF, RG, Certificado de Matrimonio o Libreta de Trabajo, por ejemplo).",
  elderlyBpc: "Persona mayor o con discapacidad que recibe BPC: mantener el registro actualizado es lo que evita la notificación y el bloqueo del beneficio por el INSS.",
  singleParent: "Familia con un solo adulto responsable de los niños: la lista oficial NO pide ningún documento extra por eso. Lleve sus documentos y los de los niños, de la lista de arriba.",
  informal: "Trabajo informal: la lista oficial NO exige comprobante de ingresos. Si tiene Libreta de Trabajo (aunque sin registro), sirve como documento de identificación de miembro de la familia.",
  addressHelp: "Comprobante de dirección, de preferencia la cuenta de luz (ayuda también para la Tarifa Social de Energía Eléctrica)."
}};

function addMonths(y, m, n) {
  var t = (y * 12 + (m - 1)) + n;
  return [Math.floor(t / 12), (t % 12) + 1];
}
function cmpYM(a, b) { return (a[0] - b[0]) || (a[1] - b[1]); }
function monthLabel(lang, y, m) { return MONTHS[lang][m - 1] + (lang === "pt" ? " de " : lang === "es" ? " de " : " ") + y; }

function computeDeadline(input, DATA, lang) {
  var t = S[lang], y = input.year, m = input.month;
  if (!(m >= 1 && m <= 12)) throw new Error("month must be between 1 and 12");
  if (input.process === "averiguacao") {
    return { status: "unknown_cohort", publico: null, summary: t.aveSummary,
             steps: [], warnings: [t.aveWarn1(DATA), t.aveWarn2], rules_as_of: DATA.rulesAsOf };
  }
  if (input.beneficiary) {
    var cohort = null, i, c;
    for (i = 0; i < DATA.cohorts.length; i++) {
      c = DATA.cohorts[i];
      if (c.month && c.month[0] === y && c.month[1] === m) cohort = c;
    }
    if (!cohort && cmpYM([y, m], [2023, 11]) <= 0) cohort = DATA.cohorts[0];
    if (cohort) {
      var ex = addMonths(y, m, 48);
      if (cohort.publico === 1 && cmpYM(ex, [2027, 3]) < 0) ex = [2027, 3];
      var steps = [
        { title: t.blockTitle, when: cohort.block, rule: t.blockRule(cohort.publico, monthLabel(lang, y, m)), source: DATA.sourceIn2 },
        { title: t.cancelTitle, when: cohort.cancel, rule: t.cancelRule, source: DATA.sourceIn2 },
        { title: t.exclusionTitle, when: monthLabel(lang, ex[0], ex[1]), rule: t.exclusionRule(cohort.exclusionNote), source: DATA.source48 }
      ];
      var warnings = [t.regularFrom(DATA), t.blockWarn];
      if (cohort.blockMayChange || cohort.cancelMayChange) warnings.push(t.mayChangeWarn);
      return { status: "rev26", publico: cohort.publico, summary: t.revSummary(cohort.publico),
               steps: steps, warnings: warnings, rules_as_of: DATA.rulesAsOf };
    }
    var ny = addMonths(y, m, 24), cy = addMonths(y, m, 18);
    return { status: "not_called", publico: null, summary: t.notCalledBenSummary,
      steps: [
        { title: t.generalTitle, when: monthLabel(lang, ny[0], ny[1]), rule: t.generalRule, source: DATA.source24 },
        { title: t.summonsTitle, when: monthLabel(lang, cy[0], cy[1]), rule: t.summonsRule, source: DATA.source24 }
      ], warnings: [t.changeWarn], rules_as_of: DATA.rulesAsOf };
  }
  if (cmpYM([y, m], [2023, 12]) <= 0) {
    var ex2 = addMonths(y, m, 48), w = DATA.publico16Window;
    if (cmpYM(ex2, w[0]) < 0) ex2 = w[0];
    if (cmpYM(ex2, w[1]) > 0) ex2 = w[1];
    return { status: "publico16", publico: 16, summary: t.p16Summary,
      steps: [{ title: t.exclusionTitle, when: monthLabel(lang, ex2[0], ex2[1]), rule: t.p16Rule, source: DATA.sourceIn2 + "; " + DATA.source48 }],
      warnings: [t.regularFrom(DATA), t.p16Warn2], rules_as_of: DATA.rulesAsOf };
  }
  var ny2 = addMonths(y, m, 24);
  return { status: "not_called", publico: null, summary: t.notCalledSummary,
    steps: [{ title: t.generalTitle, when: monthLabel(lang, ny2[0], ny2[1]), rule: t.generalRule, source: DATA.source24 }],
    warnings: [t.notCalledWarn], rules_as_of: DATA.rulesAsOf };
}

function buildChecklistWeb(input, lang) {
  var c = CHECKLIST[lang], t = S[lang];
  var out = { mandatory: [], helpful: [], notes: [], source: null };
  var exempt = input.indigenousOrQuilombola || input.streetSituation;
  if (input.legalGuardian) {
    out.mandatory.push(c.guardian1, c.guardian2);
    if (input.disability) out.notes.push(c.guardianBpc);
  } else if (exempt) {
    out.mandatory.push(c.exempt);
  } else {
    out.mandatory.push(c.head1, c.head2, c.head3);
  }
  if (input.singlePerson) {
    out.mandatory.push(c.single);
    out.notes.push(c.singleNote);
  } else {
    out.mandatory.push(c.memberDocs);
  }
  if (input.children > 0) { out.notes.push(c.childrenNote(input.children)); out.helpful.push(c.school); }
  if (input.elderly > 0) { out.notes.push(c.elderlyNote); if (input.disability) out.notes.push(c.elderlyBpc); }
  if (input.singleParent) out.notes.push(c.singleParent);
  if (input.informalWork) out.helpful.push(c.informal);
  out.helpful.push(c.addressHelp);
  out.notes.push(t.freeNote);
  return out;
}


function buildPrintSummary(r, c, lang, sourceDocs) {
  var t = S[lang], lines = [t.printTitle, ""];
  if (r) {
    lines.push(r.summary);
    r.steps.forEach(function (st) {
      lines.push("", st.title + ": " + st.when,
                 t.ruleLabel + ": " + st.rule,
                 t.sourceLabel + ": " + st.source);
    });
    r.warnings.forEach(function (w) { lines.push("", t.warnLabel + ": " + w); });
    lines.push("", "Rules as of / Regras em / Reglas al: " + r.rules_as_of);
  } else {
    lines.push(t.printNoDeadline);
  }
  if (c) {
    lines.push("", t.mandatoryTitle);
    c.mandatory.forEach(function (x) { lines.push("- " + x); });
    if (c.helpful.length) {
      lines.push("", t.helpfulTitle);
      c.helpful.forEach(function (x) { lines.push("- " + x); });
    }
    if (c.notes.length) {
      lines.push("", t.notesTitle);
      c.notes.forEach(function (x) { lines.push("- " + x); });
    }
    lines.push("", t.sourceLabel + ": " + sourceDocs);
  } else {
    lines.push("", t.printNoDocs);
  }
  lines.push("", t.freeNote);
  return lines.join("\n");
}

/* ---------- browser wiring (skipped under Node) ---------- */
function esc(s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; }
function renderResult(el, r, lang) {
  var t = S[lang], h = "<p>" + esc(r.summary) + "</p>";
  r.steps.forEach(function (st) {
    h += "<div class='calc-step'><strong>" + esc(st.title) + ": " + esc(st.when) + "</strong><br>" +
         esc(t.ruleLabel) + ": " + esc(st.rule) + "<br>" + esc(t.sourceLabel) + ": " + esc(st.source) + "</div>";
  });
  r.warnings.forEach(function (w) { h += "<p class='calc-warn'>" + esc(t.warnLabel) + ": " + esc(w) + "</p>"; });
  h += "<p class='calc-stamp'>Rules as of / Regras em / Reglas al: " + esc(r.rules_as_of) + "</p>";
  el.innerHTML = h;
}
function renderChecklist(el, c, lang, source) {
  var t = S[lang], h = "<h4>" + esc(t.mandatoryTitle) + "</h4><ul>";
  c.mandatory.forEach(function (x) { h += "<li>" + esc(x) + "</li>"; });
  h += "</ul>";
  if (c.helpful.length) { h += "<h4>" + esc(t.helpfulTitle) + "</h4><ul>"; c.helpful.forEach(function (x) { h += "<li>" + esc(x) + "</li>"; }); h += "</ul>"; }
  if (c.notes.length) { h += "<h4>" + esc(t.notesTitle) + "</h4><ul>"; c.notes.forEach(function (x) { h += "<li>" + esc(x) + "</li>"; }); h += "</ul>"; }
  h += "<p class='calc-stamp'>" + esc(t.sourceLabel) + ": " + esc(source) + "</p>";
  el.innerHTML = h;
}
if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", function () {
    var dataEl = document.getElementById("cad-data");
    if (!dataEl) return;
    var DATA = JSON.parse(dataEl.textContent);
    var lang = document.documentElement.lang.indexOf("en") === 0 ? "en" :
               document.documentElement.lang.indexOf("es") === 0 ? "es" : "pt";
    var lastDeadline = null, lastChecklist = null;
    function updatePrint() {
      var el = document.getElementById("print-text");
      if (el) el.textContent = buildPrintSummary(lastDeadline, lastChecklist, lang, DATA.sourceDocs);
    }
    updatePrint();
    var pbtn = document.getElementById("print-button");
    if (pbtn) pbtn.addEventListener("click", function () { updatePrint(); window.print(); });
    var form = document.getElementById("calc-form");
    if (form) form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var mv = document.getElementById("calc-month").value; // YYYY-MM
      var parts = mv.split("-");
      var r = computeDeadline({
        year: parseInt(parts[0], 10), month: parseInt(parts[1], 10),
        beneficiary: document.getElementById("calc-benef").checked,
        process: document.getElementById("calc-process").value
      }, DATA, lang);
      lastDeadline = r;
      renderResult(document.getElementById("calc-result"), r, lang);
      updatePrint();
    });
    var dform = document.getElementById("docs-form");
    if (dform) dform.addEventListener("submit", function (ev) {
      ev.preventDefault();
      function n(id) { return parseInt(document.getElementById(id).value || "0", 10) || 0; }
      function b(id) { return document.getElementById(id).checked; }
      var c = buildChecklistWeb({
        children: n("docs-children"), elderly: n("docs-elderly"),
        singleParent: b("docs-single-parent"), singlePerson: b("docs-single-person"),
        legalGuardian: b("docs-guardian"), disability: b("docs-disability"),
        informalWork: b("docs-informal"), indigenousOrQuilombola: b("docs-indigenous"),
        streetSituation: b("docs-street")
      }, lang);
      lastChecklist = c;
      renderChecklist(document.getElementById("docs-result"), c, lang, DATA.sourceDocs);
      updatePrint();
    });
  });
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { computeDeadline: computeDeadline, buildChecklistWeb: buildChecklistWeb, addMonths: addMonths, buildPrintSummary: buildPrintSummary };
}
})();
