# Do Bet ao sprint com IA

[English](sprint-with-ai.md) · **Português (Brasil)**

Esta página mostra como o TPM e o Dev Lead transformam um Bet aprovado em um **pacote do sprint**: uma especificação, um plano e uma lista de tarefas. A IA elabora cada parte, e uma pessoa a aceita antes de a próxima começar.

Isso acontece nos dias 3 a 5 da semana do [Bet](../README.pt-BR.md#bet). As fases e os papéis estão definidos no [guia principal](../README.pt-BR.md).

## Antes de começar

- O cliente aprovou o Bet. Se você usa o [kit inicial](setup.pt-BR.md), esta é a parte “Decision” do arquivo em `tpm/bets/`, junto com o pitch escolhido.
- O contrato com o cliente permite compartilhar o Bet com sua ferramenta de IA.
- O projeto tem o [spec-kit](https://github.com/github/spec-kit), uma ferramenta que orienta um assistente de IA desde uma descrição até uma lista de tarefas. Siga as instruções próprias da ferramenta para instalá-la.

Sem spec-kit? Use o [prompt simples](#sem-spec-kit).

## Etapas

Digite cada comando no Claude Code. Não comece uma etapa até que a anterior seja aceita.

| Etapa | Comando | Resultado | Aceito por |
| --- | --- | --- | --- |
| 1. Descrever o Bet | `/speckit-specify` e o Bet | `spec.md`: o que construir e por quê | TPM, depois de o cliente confirmar o escopo |
| 2. Fechar perguntas em aberto | `/speckit-clarify` | Perguntas e respostas adicionadas a `spec.md` | TPM |
| 3. Planejar a solução | `/speckit-plan` e a tecnologia a utilizar | `plan.md`: como construir | Dev Lead |
| 4. Dividir o trabalho | `/speckit-tasks` | `tasks.md`: lista ordenada de tarefas | Dev Lead, com os desenvolvedores |
| 5. Verificar consistência | `/speckit-analyze` | Relatório. Não altera arquivos | Dev Lead |

Os comandos abaixo foram verificados com spec-kit CLI 1.4.7. A versão mais recente é a v1.5.1; este fluxo ainda não foi testado novamente com ela.

### O que verificar

1. **Especificação:** cada requisito aponta para uma frase do Bet. A lista de itens proibidos permanece intacta. O cliente reconhece seu problema.
2. **Perguntas:** as respostas vêm de alguém que sabe. Se apenas o cliente souber, pergunte a ele.
3. **Plano:** encaixa-se no sistema existente, não adiciona nada de que o Bet não precise e utiliza o que o Spike ensinou.
4. **Tarefas:** todo requisito tem uma tarefa, toda tarefa tem um requisito, e os desenvolvedores acreditam que a lista cabe em duas semanas. Use o julgamento deles, não uma estimativa da IA.
5. **Relatório:** cada achado foi corrigido ou o Dev Lead consegue explicar por que é seguro deixá-lo como está.

### Quando uma verificação falha

- **O rascunho vai além do Bet.** Remova a parte extra. Se for uma boa ideia, leve-a de volta ao [Shape](../README.pt-BR.md#shape).
- **O trabalho não cabe em duas semanas.** Reduza o escopo, começando pela história de menor prioridade. Não estenda o sprint. Se o corte mudar o que o cliente receberá, pergunte antes.
- **Uma etapa posterior mostra que uma anterior está errada.** Corrija o documento anterior e depois atualize o que foi construído a partir dele.

Quando as cinco etapas forem aceitas, o pacote estará pronto para construção. Se agentes de IA executarem algumas tarefas, consulte [Construir com agentes de desenvolvimento de IA](build-with-agents.pt-BR.md).

## Exemplo: uma biblioteca de ferramentas

A biblioteca, seus dados e os comentários de revisão são fictícios. Claude elaborou os documentos seguindo as instruções dos cinco comandos em um projeto de teste vazio.

### O Bet

> **Problema:** associados de uma biblioteca de ferramentas esquecem de devolver ferramentas. Voluntários procuram empréstimos atrasados e telefonam para os associados um por um.
>
> **Esboço:** enviar e-mail aos associados dois dias antes do vencimento de uma ferramenta. Fornecer aos voluntários uma lista de ferramentas atrasadas.
>
> **Riscos:** alguns associados não têm endereço de e-mail. Um associado pode receber o mesmo lembrete duas vezes.
>
> **Por que importa:** ferramentas atrasadas são o principal motivo pelo qual outros associados não conseguem pegar o que precisam.
>
> **Limite:** um Build Sprint de duas semanas. Sem mensagens de texto, multas ou reservas.

### 1. Especificação

O primeiro rascunho tinha três histórias de usuário. Esta é a terceira:

> **User Story 3 — Alterar o momento do lembrete (Prioridade: P3)**
>
> Um voluntário altera quantos dias antes do vencimento o lembrete é enviado.

**Revisão do TPM:** o Bet define dois dias. Ninguém pediu uma configuração. *História e requisito removidos; a configuração foi listada fora do escopo.*

Dois requisitos mantidos:

> - **FR-002:** o sistema DEVE enviar no máximo um lembrete por empréstimo.
> - **FR-005:** o sistema DEVE tentar novamente um e-mail que falhou na próxima execução diária, até a data de vencimento.

### 2. Perguntas

> - P: Como lembrar os associados que não têm endereço de e-mail? → R: Exibi-los na lista dos voluntários dois dias antes do vencimento, para que um voluntário possa telefonar.

**Revisão do TPM:** isso cobre o primeiro risco do Bet. *Aceito e adicionado como FR-006.*

### 3. Plano

> **Decisão de estrutura:** adicionar à aplicação existente. Um serviço de lembretes separado exigiria sua própria implantação para executar uma única tarefa diária.

**Revisão do Dev Lead:** simples e sem nova dependência. *Aceito.*

### 4. Tarefas

A lista após todas as correções, resumida com a omissão de títulos e caminhos de arquivos:

> - T001 Adicionar a coluna `reminder_sent_at` aos empréstimos
> - T002 Criar testes para empréstimos vencendo, já lembrados, devolvidos e com e-mail com falha
> - T003 Adicionar consulta para empréstimos que vencem em até dois dias e ainda não receberam lembrete
> - T004 Criar a tarefa diária que envia o e-mail e registra o envio
> - T005 Documentar a entrada diária do cron
> - T006 Criar testes para empréstimos atrasados, em dia e sem e-mail
> - T007 Adicionar consulta para empréstimos atrasados e empréstimos sobre os quais é preciso telefonar
> - T008 Criar a página de lista, apenas para voluntários autenticados
> - T009 Testar as duas histórias com uma cópia dos dados da biblioteca

**Revisão do Dev Lead e dos desenvolvedores:** cabe em duas semanas. Se deixar de caber, a página de lista sai primeiro, porque os lembretes resolvem a maior parte do problema. *Aceito.*

### 5. Consistência

A verificação encontrou dois problemas:

| Problema | Correção |
| --- | --- |
| T003 dizia inicialmente “vence em **exatamente** dois dias”. Se um e-mail falhasse, no dia seguinte o empréstimo venceria em um dia e nunca haveria nova tentativa. Isso viola FR-005. | T003 agora diz “**em até** dois dias”. |
| T008 restringe a lista a voluntários autenticados, mas nenhum requisito dizia isso. A lista mostra números de telefone. | Adicionado como FR-007. |

**Revisão do Dev Lead:** ambos corrigidos. *O pacote está pronto para ser construído.*

O primeiro problema mostra por que as revisões importam. Cada documento parecia correto isoladamente. O erro só apareceu quando foram comparados.

## Sem spec-kit

Use este prompt com qualquer assistente de IA. Ele mantém a mesma ordem e as mesmas revisões.

```text
Este é um Bet aprovado pelo nosso cliente: [cole o Bet]

Ajude-nos a preparar um sprint de duas semanas em quatro etapas. Pare após cada etapa e aguarde minha aprovação.

1. Especificação: histórias de usuário em ordem de prioridade, requisitos testáveis e o que está fora do escopo.
   Vincule cada requisito a uma frase do Bet. Liste perguntas em aberto em vez de adivinhar.
2. Plano: a maneira mais simples de construir no sistema existente: [descreva o sistema]
3. Tarefas: lista ordenada. Identifique o requisito atendido por cada tarefa.
4. Verificação: liste contradições, requisitos sem tarefa e tarefas sem requisito.

Não adicione nada que o Bet não solicite.
```

Salve cada resposta aceita no projeto para que os desenvolvedores e a próxima revisão utilizem a mesma versão.
