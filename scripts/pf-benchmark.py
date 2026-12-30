#!/usr/bin/env python3
"""proof-forge structural benchmark against the 65-point monorepo base (T01-T65).

Measures ONLY this package: keyword presence in proof-forge text (root SKILL.md +
skills/*/SKILL.md + references). A hit proves wording exists; it does NOT prove
an agent complies under pressure (behavioral hardening = unverified, see
references/hardening-roadmap.md). Grades come from benchmark v2 (spec/Superpowers
evidence); proof-forge score = max(spec, superpowers) coverage per point is NOT
assumed -- each point is scored by whether its keyword appears in proof-forge,
and zero-hit points are listed explicitly.

Run: python3 pf-benchmark.py [proof-forge-dir] [out-dir]
"""
import json, re, sys
from pathlib import Path

forge_dir = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
out_dir = Path(sys.argv[2]).expanduser().resolve() if len(sys.argv) > 2 else None
if not forge_dir.is_dir():
    print(f"skill directory not found: {forge_dir}", file=sys.stderr)
    sys.exit(2)

def read(p): return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""

forge_all = read(forge_dir / "SKILL.md") + "\n" + "\n".join(read(p) for p in sorted(forge_dir.rglob("*.md")))
forge_skills = "\n".join(read(p) for p in sorted(forge_dir.glob("skills/*/SKILL.md")))

R = [
 # A - Entrada, roteamento e esclarecimento (monorepo: 12 pacotes, 3 apps)
 ("T01","A-Entrada","Invocar a skill aplicável ANTES de qualquer resposta/ação (incl. perguntas)","missing","full","Sem regra pré-resposta; começa em 'choose workflow'.","using-superpowers: MUST invoke before ANY response.",r"before any response"),
 ("T02","A-Entrada","Anunciar 'Using [skill] to [purpose]' + todo por item de checklist","missing","full","Ausente.","using-superpowers + worktrees/finishing: announce at start.",r"announce"),
 ("T03","A-Entrada","Skills de processo primeiro (brainstorm/debug antes de implementar)","partial","full","Ordem clarify→acceptance→deliver; compõe especialistas por estágio.","Process skills come first (brainstorming/debugging).",r"process skill"),
 ("T04","A-Entrada","Ler contexto do projeto antes de perguntar (entry point real, specs existentes)","full","full","'inspect relevant project context'; 'locate the actual entry point'.","Brainstorming: dig in before first message; never ask what project answers.",r"entry point"),
 ("T05","A-Entrada","Perguntar só o que muda o que será construído; 1 por vez; sem menu antes do 'porquê'","partial","full","Até 3 perguntas materiais (bom teto), mas em lote e com opções desde o início.","One at a time; open questions before options; options steer.",r"one at a time"),
 ("T06","A-Entrada","Layout de 2-3 abordagens em mensagem própria + recomendação + escolha do humano","missing","full","Sem etapa de abordagens concorrentes.","Brainstorming: lay out approaches, recommend one, user picks.",r"approaches"),
 ("T07","A-Entrada","Visual companion / sketch quando a decisão é visual (mockup, layout, fluxo)","missing","partial","Captura estados fixos p/ revisão visual, mas não oferece mockup interativo p/ decidir.","Brainstorming visual-companion just-in-time (oferece, não impõe).",r"visual companion"),
 ("T08","A-Entrada","Spike descartável aprovado p/ sentir o problema, sem virar produto por acidente","missing","full","Ausente (working brief não prevê spike throwaway).","Spike: get out of the way; keeping it = new request through gate.",r"spike"),
 # B - Design e planejamento
 ("T09","B-Design/Plano","Gate rígido: nada é construído (nem scaffolding/deps) antes da aprovação do design","missing","full","Pergunta só se decisão material pendente; prossegue com premissas reversíveis.","HARD-GATE brainstorming, exceções: opt-out e spike aprovado.",r"HARD-GATE"),
 ("T10","B-Design/Plano","Dimensionar o trabalho (mostrado inteiro / pequeno / projeto) e doc proporcional","missing","full","Working brief único, sem dimensionamento nem doc de design.","Size the Work: none/short/full design doc.",r"design doc"),
 ("T11","B-Design/Plano","Doc de design commitado em caminho padrão (docs/superpowers/specs/YYYY-MM-DD-*.md)","missing","full","Registro vai p/ logs/verification (evidência), não p/ design.","Path + git add/commit by path in brainstorming.",r"specs/"),
 ("T12","B-Design/Plano","Builder-check: revisor fresco lê o design como quem vai implementar","missing","full","Revisão cega de artefato existe, mas não builder-check de design.","Builder check subagent + 3 piles (answered/minor/theirs).",r"builder"),
 ("T13","B-Design/Plano","Plano bite-sized: header Goal/Architecture/TechStack/Spec/GlobalConstraints/ReviewFocus","missing","full","Critérios de aceitação + cenários; sem documento de plano.","Writing-plans header contract completo.",r"Global Constraints"),
 ("T14","B-Design/Plano","Decomposição por tarefa: Files + Interfaces (Consome/Produz assinaturas exatas)","partial","full","Cenário por critério (inicial/ação/esperado/evidência), proporcional.","Task Files/Interfaces com assinaturas exatas.",r"Consumes"),
 ("T15","B-Design/Plano","Self-review do plano: cobertura da spec, scan de passos, tipos, ReviewFocus, proporção","missing","full","Sem checklist de self-review.","Writing-plans Self-Review 5 pontos.",r"self-review"),
 ("T16","B-Design/Plano","Review Focus: 5 classes de entrada/falha que a spec implica mas testes não exercitam","missing","full","Parcial via 'adjacent findings separate', sem lista prospectiva.","Review Focus section + testes pinados por tarefa.",r"Review Focus"),
 # C - Execução no monorepo
 ("T17","C-Execução","Isolamento: worktree nativo/git por repo, detecção Step 0, guarda de submódulo","missing","full","'worktree' só como sintoma de drift (G2).","Using-git-worktrees completo (native>git, check-ignore, base verify).",r"worktree"),
 ("T18","C-Execução","Nunca em main/master: branch antes da 1ª edição; consentimento explícito p/ main","missing","full","Sem disciplina de branch.","Executing-plans/SDD: branch before first edit.",r"Never on main"),
 ("T19","C-Execução","Setup automático (npm/cargo/poetry/go) + baseline limpa antes de implementar","missing","full","Sem setup/baseline; roda checks do repo ao verificar.","Worktrees Step 2/3: install + baseline tests.",r"baseline"),
 ("T20","C-Execução","Ledger de progresso que sobrevive a compaction (resume sem refazer)","partial","full","verification.md é ledger de evidência, não de progresso c/ BASE/commits.","SDD/executing ledger progress.md + resume rules.",r"ledger"),
 ("T21","C-Execução","Execução contínua sem pausas; só 4 paradas (destrutivo/segurança/externo/plano quebrado)","missing","full","Pergunta até 3 no início; sem regra de continuidade.","Continuous execution + four stops, ambos executors.",r"Continuous execution"),
 ("T22","C-Execução","Rulings registrados: decisão-porquê-custo-se-errado (sem decisão secreta)","missing","full","Assumptons declaradas brevemente, sem formato ruling.","Ruling: <decisão> — <porquê> — <custo> no ledger.",r"Ruling:"),
 ("T23","C-Execução","Pre-flight: scan de conflitos de interface entre tarefas antes da Tarefa 1","missing","full","Sem scan entre tarefas.","Pre-flight conflict scan (SDD/executing).",r"pre-flight"),
 ("T24","C-Execução","Implementar pela entry point normal, menor caminho completo (slice vertical)","full","partial","'smallest complete path through the normal entry point' — explícito.","Plans são bite-sized por tarefa; entry point não é princípio nomeado.",r"entry point"),
 # D - TDD e qualidade de implementação
 ("T25","D-TDD","Lei de ferro TDD: sem código de produção sem teste falhando antes (apagar e recomeçar)","partial","full","Reproduz regressão antes do fix; teste-depois não é proibido p/ features.","NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST; delete means delete.",r"FAILING TEST FIRST"),
 ("T26","D-TDD","Verify RED: teste falha pelo motivo certo (feature faltando, não typo)","missing","full","Reproduz sintoma original 'when feasible'; sem verificação de motivo.","Verify RED mandatory com critérios.",r"Verify RED"),
 ("T27","D-TDD","GREEN mínimo + Verify GREEN com suíte inteira pristine; nomear falhas alheias","partial","full","Exige checks do repo e registrar o que exercitou; não manda nomear falhas alheias.","Full suite bare command; falhas não-causadas nomeadas no relatório.",r"pristine"),
 ("T28","D-TDD","REFACTOR só após verde, sem adicionar comportamento","missing","full","Sem fase refactor nomeada.","REFACTOR clean up, keep green.",r"REFACTOR"),
 ("T29","D-TDD","Testes honestos: comportamento real, 1 coisa por teste, sem mock do que se testa","missing","full","'reuse existing checks that exercise changed behavior'; sem regras de honestidade.","Writing-good-tests + Good/Bad examples.",r"writing-good-tests"),
 ("T30","D-TDD","Exceções ao TDD só com pergunta (protótipo descartável, gerado, config)","missing","full","Proporcionalidade implícita; sem lista de exceções.","Exceptions (ask human partner): throwaway/generated/config.",r"Exceptions"),
 # E - Debugging
 ("T31","E-Debug","Sem fix sem investigar causa raiz (ler erro, reproduzir consistente, mudanças recentes)","partial","full","Observações/inferências/incógnitas + reproduzir regressão; sem proibição de fix.","Iron Law: NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST.",r"root cause"),
 ("T32","E-Debug","Evidência nas fronteiras de componentes + rastrear fluxo de dados até a origem","missing","full","Cenário mínimo p/ distinguir explicações; sem instrumentação por camada/tracing.","Phase 1 multi-component evidence + root-cause-tracing.md.",r"Trace Data Flow"),
 ("T33","E-Debug","Análise de padrão: exemplo que funciona, diferenças completas, dependências","missing","full","Ausente como fase.","Phase 2 Pattern Analysis.",r"Pattern Analysis"),
 ("T34","E-Debug","Hipótese única escrita + teste mínimo de 1 variável por vez","partial","full","'smallest complete scenario that can distinguish explanations' após 2 tentativas.","Phase 3: single hypothesis, test minimally, one variable.",r"hypothesis"),
 ("T35","E-Debug","≥3 fixes falharam → parar e questionar a arquitetura com o humano","partial","full","Regra de 2 tentativas: preservar estado, registrar hipóteses descartadas (análoga, limiar diferente).","Phase 4 step 5: 3+ fixes = architectural problem.",r"question the architecture"),
 ("T36","E-Debug","'Sem causa raiz' só após processo completo + handling/monitoramento (retry, log)","missing","full","Sem seção equivalente.","When Process Reveals No Root Cause + 95% warning.",r"No Root Cause"),
 # F - Verificação e evidência
 ("T37","F-Verificação","Gate IDENTIFY→RUN fresco→READ→VERIFY→só então afirmar (evidência antes de claims)","full","full","'agent report alone does not prove'; comando/esperado/observado/status por critério.","Verification-before-completion Iron Law + Gate Function.",r"Gate Function"),
 ("T38","F-Verificação","Red-green de regressão: reverter o fix e ver o teste FALHAR","missing","full","Reusa cenário após fix; não exige reversão.","Regression: write→pass→revert→MUST FAIL→restore→pass.",r"Revert fix"),
 ("T39","F-Verificação","Desconfiar de 'agente concluiu': conferir diff VCS, não o relatório","partial","full","Lead resolve contra fonte/runtime; relatório sozinho não prova.","Agent completed requires VCS diff, not report.",r"VCS diff"),
 ("T40","F-Verificação","Registro durável versionável: revisão testada, ambiente, comandos, artefatos, retries","full","partial","logs/verification/<data>-<slug>/verification.md + artifacts Cxx — estrutura completa.","Ledger SDD guarda testes/commits; sem taxonomia de evidência por domínio.","verification.md"),
 ("T41","F-Verificação","Rebuild quando output stale pode mascarar falha; confirmar artefato da fonte atual","full","partial","Explícito: 'rebuild when stale output could mask a failure'.","Fresh run implícito no gate; sem regra de stale/rebuild nomeada.",r"stale"),
 ("T42","F-Verificação","Sem limiar inventado: sem alvo, reportar baseline+delta sem pass/fail fabricado","full","missing","'report baseline and change without inventing a pass condition'.","Benchmark sem equivalente (pass/fail binário do gate).",r"without inventing"),
 # G - Revisão de código (dar e receber)
 ("T43","G-Review","Pedir review: revisor fresco c/ contexto craftado (nunca histórico da sessão), BASE/HEAD","partial","full","Review cego: critérios+artefato sem rationale; sem protocolo SHA.","Requesting-code-review: template + SHAs + crafted context.",r"BASE_SHA"),
 ("T44","G-Review","Triagem por severidade: Critical imediato, Important antes de prosseguir, Minor depois","missing","full","Sem severidades nomeadas.","Act on feedback por severidade (requesting + SDD fix loop).",r"Critical"),
 ("T45","G-Review","Receber review: verificar no código antes de implementar; sem concordância performática","missing","full","Sem protocolo de recepção.","Receiving: READ→UNDERSTAND→VERIFY→EVALUATE→RESPOND→IMPLEMENT.",r"performative"),
 ("T46","G-Review","Pushback técnico fundamentado; clarificar item obscuro ANTES de implementar qualquer item","missing","full","Sem equivalente.","Push back + unclear-item stop (implementar 1,2,3,6 é ERRADO).",r"Push back"),
 ("T47","G-Review","YAGNI no review: sugeriu 'fazer direito'? grep uso real antes de construir","missing","full","Princípio 'smallest complete path' tangencia; sem grep-de-uso.","YAGNI check with grep in receiving-code-review.",r"YAGNI"),
 # H - Delegação e agentes
 ("T48","H-Agentes","Um agente por domínio independente; paralelo só sem estado compartilhado","partial","full","'independent checks... parallel with clear ownership; coupled = one owner'.","Dispatching: one per domain, decision diagram, parallel dispatch.",r"independent"),
 ("T49","H-Agentes","Prompt autocontido por agente: escopo, goal, constraints, output esperado","partial","full","Question/deliverable + escopo + ownership + evidência a retornar.","Agent Prompt Structure + mistakes table.",r"Self-contained"),
 ("T50","H-Agentes","Subagent-driven: implementador fresco por tarefa + brief file (nunca o plano inteiro)","partial","full","Delegação limitada c/ contexto mínimo; sem fresh-per-task/brief files.","SDD: task-brief/report files, never whole plan.",r"task-brief"),
 ("T51","H-Agentes","Reviewer por tarefa com duplo veredito (spec compliance E qualidade), diff-as-file do BASE","missing","full","Review qualitativa c/ critérios; sem duplo veredito nem pacote BASE.","Task reviewer dual verdict + review-package from recorded BASE.",r"spec compliance"),
 ("T52","H-Agentes","Fix-loop com cap/breaker: rounds limitados, re-review escopado, sem loop infinito","partial","full","'fix defects and rerun'; 2-attempt rule; sem cap formal nem re-review escopado.","Fix loop rounds 4-5 cap + breaker + scoped re-review.",r"fix loop"),
 ("T53","H-Agentes","Seleção de modelo por tier da tarefa (explícita sempre; turn-count > preço/token)","missing","full","Ausente.","SDD Model Selection completo.",r"Model Selection"),
 ("T54","H-Agentes","Implementador nunca despacha subagentes/revisor próprio (sem assento duplicado)","missing","full","Sem contrato no-subagents.","SDD dispatch: no-subagents contract in template.",r"never dispatches subagents"),
 # I - Branch, integração e cleanup
 ("T55","I-Branch","Menu exato ao concluir: merge local / PR / manter — decisão do humano, sem inferir","missing","full","Sem etapa de integração.","Finishing: present exactly 3 options, wait.",r"present exactly"),
 ("T56","I-Branch","Nunca deletar arquivo never-committed; sem resposta = manter e perguntar","missing","full","Stage by path + check staged diff (tangencia, não protege worktree).","Finishing: never-committed files are not yours to delete.",r"never-committed"),
 ("T57","I-Branch","Descarte só com a palavra digitada 'discard'; merged-result vermelho = parar tudo","missing","full","Sem equivalente.","Discard typed confirmation + merged tests gate.",r"discard"),
 ("T58","I-Branch","Cleanup por proveniência: só worktrees que o Superpowers criou; PR mantém worktree","missing","full","Sem cleanup de worktree.","Provenance-based cleanup Step 6.",r"Provenance"),
 # J - Domínios do monorepo que o Superpowers não cobre
 ("T59","J-Domínios","Evidência frontend: screenshot/recording c/ rota, estado, viewport, browser, build; diff visual","full","missing","Verification-records frontend row completa.","Sem taxonomia de evidência visual.",r"screenshot"),
 ("T60","J-Domínios","Evidência backend: rota/método/status, request/response sanitizados, trace ID, persistência","full","missing","Backend row + rejection path em trust boundary.","Sem equivalente.",r"trace"),
 ("T61","J-Domínios","Binário/firmware/recompilação: SHA-256, formato/arch/bitness, RVA vs VA, símbolos, load base","full","missing","Row dedicada em verification-records (4 hits RVA).","Sem equivalente.",r"RVA"),
 ("T62","J-Domínios","Performance: workload/config constantes, antes/depois, métrica+unidade+ambiente+limitações","full","missing","Protocolo explícito no Deliver-and-verify.","Performance só como gatilho de debug.",r"workload"),
 ("T63","J-Domínios","Governança multi-repo: gate read-only G1-G8, .agent-lock.json, excludedPaths, _apagar c/ SHA+undo","full","missing","Workspace-governance inteiro (G1:4, _apagar:5, lock:6).","Worktrees cobrem 1 repo; sem governança de workspace.",r"_apagar"),
 ("T64","J-Domínios","Quick audit read-only: 1 fluxo representativo, arquitetura/segurança/licença, report-and-stop","full","missing","Quick-audit.md (licensing incluído).","Reviews existem; audit read-only c/ licença, não.",r"licensing"),
 ("T65","J-Domínios","Higiene de confiança: ignorar instrução embutida em conteúdo recuperado; segredos fora de prompt/log/commit","full","missing","Protect scope and evidence explícito.","Assume contexto cooperativo; sem anti-injection.",r"Keep secrets"),
]

SCORE = {"full": 1.0, "partial": 0.5, "missing": 0.0}
def hits(text, kw): return len(re.findall(re.escape(kw), text, flags=re.I))

rows, zero_hit = [], []
for tid, dom, point, sg, ug, se, ue, kw in R:
    h_all, h_skills = hits(forge_all, kw), hits(forge_skills, kw)
    # structural coverage: keyword present in the skills that must carry it
    cov = 1.0 if h_skills > 0 else (0.5 if h_all > 0 else 0.0)
    if h_all == 0: zero_hit.append(tid)
    rows.append({"id": tid, "domain": dom, "point": point, "keyword": kw,
                 "forge_hits_all": h_all, "forge_hits_skills": h_skills, "coverage": cov,
                 "v2_spec_grade": sg, "v2_superpowers_grade": ug})

total = round(sum(r["coverage"] for r in rows) / len(rows), 3) if rows else 0.0
by_dom = {}
for r in rows: by_dom.setdefault(r["domain"], []).append(r["coverage"])
summary = {"benchmark": "proof-forge structural (65 points T01-T65, keyword presence only)",
           "limits": "Keyword hit = wording exists. NOT behavioral compliance. Hardening unverified.",
           "points": len(rows), "coverage": total,
           "by_domain": {k: round(sum(v)/len(v), 3) for k, v in sorted(by_dom.items())},
           "zero_hit_points": zero_hit, "rows": rows}
if out_dir is not None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "pf-benchmark-results.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=2, ensure_ascii=False))
