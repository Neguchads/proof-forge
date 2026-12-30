# proof-forge no Manus Desktop (adaptação local)

O Manus não tem hook `SessionStart` como o Claude Code. O equivalente aqui é esta
referência: ao ativar `using-superpowers`, siga o fluxo abaixo.

## Mapeamento de ferramentas

| Conceito proof-forge | No Manus |
| --- | --- |
| Invocar skill | Ler o `SKILL.md` na pasta de skills do usuário configurada pelo Manus (ou na lista de skills gerenciadas da sessão) e seguir o conteúdo |
| Subagente por tarefa | Ferramenta `agent` (create/send), um subagente dedicado por tarefa |
| Agentes paralelos | Vários `agent` com `background=true` + `job wait` |
| Todo/checklist | Criar uma lista curta de tarefas no início e marcar conforme conclui; para tarefas longas, usar subagente com escopo definido |
| Worktree | `git worktree add` na pasta do projeto; nunca editar a cópia principal sem necessidade |
| Revisão de código | Ler o diff (`git diff`) e confrontar com o plano; subagente revisor quando a tarefa for grande |

## Regras adaptadas

- Antes de responder a qualquer tarefa (incluindo perguntas de esclarecimento),
  verifique se alguma skill se aplica. Se sim, leia o `SKILL.md` dela primeiro.
- Instruções do usuário (AGENTS.md, pedidos diretos) têm precedência sobre as skills.
- Scripts `.sh` das skills foram copiados como referência; no Windows, traduza para
  PowerShell ou execute via Git Bash quando necessário.
- O checkout upstream completo é `obra/superpowers` (v7.1.0, MIT); mantenha-o em uma pasta local escolhida pelo usuário para atualizações
  para atualização via `git pull`.
