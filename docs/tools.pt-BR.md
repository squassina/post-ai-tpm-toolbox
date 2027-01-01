# Ferramentas e regras de dados

[English](tools.md) · **Português (Brasil)**

O [processo](../README.pt-BR.md) funciona com qualquer assistente de IA ou sem nenhum. Esta página aborda quatro ferramentas que utilizo, algumas skills extras opcionais, conexões com outros serviços, quando cada uma ajuda e o que você pode compartilhar com elas.

**Estes produtos são sugestões, não requisitos.** Com exceção das skills extras, são as ferramentas que utilizo. Use o que sua equipe e seu cliente já têm, como outro assistente, tracker, serviço de e-mail ou gravador de reuniões. O processo, os modelos e as regras de dados permanecem os mesmos. Se trocar uma ferramenta:

- Verifique o que a nova ferramenta consegue ler e enviar e se o contrato com o cliente permite seu uso.
- Configure por conta própria as perguntas de aprovação. As regras do kit inicial funcionam apenas para os produtos citados aqui.

Para outro assistente de IA, consulte [Se você utiliza outro assistente](#se-você-utiliza-outro-assistente).

## Qual ferramenta para cada trabalho

| Necessidade | Ferramenta |
| --- | --- |
| Elaborar um pitch, resumir feedback ou comparar documentos | Claude |
| Transformar um Bet aprovado em especificação, plano e tarefas | spec-kit |
| Obter respostas curtas durante o trabalho | caveman |
| Manter pequeno o código escrito por IA ou encontrar problemas em uma base de código | ponytail |
| Fazer uma pergunta ao cliente por escrito, testar uma ideia ou pitch ou criar um protótipo rápido | Uma [skill extra](#skills-extras) |
| Utilizar transcrição de reunião, documento compartilhado, e-mail, calendário ou tracker de issues | Uma [conexão](#conexões) |
| Negociar escopo, dar más notícias ou assumir compromisso | Nenhuma ferramenta. Converse com a pessoa. |

Comece apenas com Claude. Adicione outra ferramenta quando surgir o problema que ela resolve.

O kit inicial precisa somente do Claude Code. Se quiser, instale as demais a partir da fonte indicada em cada seção e confira essa fonte antes.

## Regras de dados

Leia estas regras antes de compartilhar qualquer conteúdo.

**Antes de iniciar um projeto**

1. Confirme que o contrato com o cliente permite ferramentas de IA em seus materiais. Se não disser, pergunte e mantenha a resposta por escrito.
2. Informe ao cliente quais ferramentas utiliza e o que compartilha com elas.
3. Verifique como sua conta trata os dados. No Claude Code, o uso para treinamento e o tempo de armazenamento dependem do plano. Consulte [Uso de dados](https://code.claude.com/docs/en/data-usage).

**Nunca compartilhe**

- Senhas, chaves, tokens ou outras credenciais.
- Dados pessoais, como nomes, contatos ou registros de saúde, a menos que o contrato permita claramente.
- Material de um cliente enquanto trabalha para outro.
- Qualquer conteúdo coberto por um acordo de confidencialidade que não permita esse compartilhamento.

Substitua nomes e números reais por fictícios quando a tarefa não precisar deles. Um assistente que trabalha em uma pasta de projeto pode ler os arquivos nela contidos; mantenha arquivos sensíveis fora dessa pasta.

**Extensões também podem enviar dados.** Verifique cada uma antes de instalar e novamente ao atualizar. As seções abaixo descrevem o que a documentação delas informa atualmente.

## Claude

Claude é um assistente de IA. Claude Code é a versão que trabalha dentro de uma pasta de projeto.

- **Problema que resolve:** primeiros rascunhos, resumos e comparações consomem tempo que poderia ser dedicado às pessoas.
- **Use quando:** você consegue conferir o resultado com uma fonte confiável.
- **Não use quando:** ninguém tem tempo para revisar o resultado ou as regras de dados não permitem.
- **Exemplo:** abra Claude Code na pasta do projeto e pergunte:

  ```text
  Leia README.md. Liste todos os pontos em que o texto, a tabela de papéis e o diagrama discordam.
  Cite os dois lados de cada diferença. Não altere nenhum arquivo.
  ```

- **Dados:** seus prompts e os arquivos lidos são enviados ao provedor de IA.
- **Verificado com:** Claude Code 2.1.358.
- **Fonte:** [documentação](https://code.claude.com/docs/en/overview).

### Escolher um modelo

Claude oferece vários modelos. Os menores são mais rápidos, e os maiores lidam com trabalhos mais difíceis e menos claros. Qual modelo se adapta a cada tarefa de TPM é minha opinião, não um resultado medido.

| Trabalho | Comece com | Troque quando |
| --- | --- | --- |
| Limpar notas e fazer resumos curtos | `haiku` | Deixar passar pontos presentes na fonte: use `sonnet` |
| Pitches, atualizações de status e temas de feedback | `sonnet` | Tiver os fatos, mas ainda raciocinar mal: use `opus` |
| Game Plan, comparação de pitches e pacote do sprint | `opus` | O trabalho se mostrar rotineiro: use `sonnet` |
| Problema longo e pouco claro que `opus` não resolveu | `fable` | O problema voltar a ser claro: retorne a `opus` |

- **Trocar:** digite `/model sonnet` no Claude Code. O modelo também passa a ser o padrão para novas sessões.
- **Quando uma resposta estiver errada, confira primeiro o que você forneceu.** Um modelo maior não corrige um arquivo ausente ou uma solicitação vaga.
- **Estes nomes seguem a versão mais recente.** Seu plano determina quais modelos você pode utilizar, e `fable` pode ser cobrado separadamente.
- **Fontes:** [configuração de modelos](https://code.claude.com/docs/en/model-config) e [orientações da Anthropic sobre escolha de modelo](https://claude.com/blog/claude-model-and-effort-level-in-claude-code).

## spec-kit

Conjunto de comandos que orienta um assistente de IA desde uma descrição até uma especificação, um plano e uma lista de tarefas.

- **Problema que resolve:** conversas longas com IA não deixam nada fixo para revisão. spec-kit gera arquivos.
- **Use quando:** um Bet foi aprovado e você está preparando um Build Sprint.
- **Não use quando:** o trabalho é uma pequena correção ou o Bet ainda está em discussão. Uma especificação detalhada faz uma ideia ainda não decidida parecer aprovada.
- **Exemplo:** no Claude Code, com um Bet pronto:

  ```text
  /speckit-specify Envie e-mail aos associados dois dias antes do vencimento de uma ferramenta emprestada. Sem mensagens de texto ou multas.
  ```

  Para todas as etapas, consulte [Do Bet ao sprint com IA](sprint-with-ai.pt-BR.md).
- **Dados:** funciona por meio do seu assistente de IA; portanto, os mesmos dados são enviados ao mesmo provedor.
- **Verificado com:** spec-kit 1.4.7 (CLI). A versão estável mais recente verificada em 01/01/2027 é a v1.5.1 (lançada em 15/12/2026); o fluxo descrito aqui ainda não foi testado novamente com a v1.5.1.
- **Fonte:** [repositório](https://github.com/github/spec-kit).

## caveman

Extensão do Claude Code que torna as respostas curtas e coloca a resposta primeiro.

- **Problema que resolve:** respostas longas escondem o que você precisa.
- **Use quando:** faz muitas perguntas rápidas e lê as respostas pessoalmente.
- **Não use quando:** escreve para um cliente ou alguém precisa do raciocínio completo. Depois de instalada, fica ativa em todas as sessões.
- **Exemplo:** depois de instalar, ative e desative no Claude Code:

  ```text
  /caveman
  stop caveman
  ```

- **Dados:** a documentação informa que a própria skill não envia nada, exceto `/caveman-compress`, que envia o arquivo escolhido ao provedor de IA. A ferramenta de linha de comando separada envia estatísticas de uso, a menos que você desative isso; os serviços opcionais Auto e Cloud enviam mais dados. Nenhum deles é necessário para respostas curtas.
- **Informação útil:** o autor relata uma economia mediana pequena em comparação a simplesmente pedir concisão à IA. Experimente isso primeiro.
- **Verificado com:** caveman 5.1.0, sua documentação e instalação/ativação/desativação.
- **Fonte:** [repositório](https://github.com/JuliusBrussee/caveman).

## ponytail

Extensão do Claude Code que orienta a IA a fazer a menor alteração que funcione por completo. Também pode revisar uma alteração ou um projeto inteiro.

- **Problema que resolve:** a IA escreve código facilmente, inclusive código desnecessário. Alguém terá de mantê-lo.
- **Use quando:** os desenvolvedores constroem com IA ou você quer uma lista de problemas em linguagem simples antes de um Game Plan ou Refresh.
- **Não use quando:** precisa de uma auditoria formal de segurança ou conformidade. Ela não substitui esse tipo de auditoria.
- **Exemplo:** depois de instalar, audite o projeto no Claude Code:

  ```text
  /ponytail-audit
  ```

  A auditoria não altera arquivos. Veja um resultado real em [history.md](../history.md), onde encontrou dez problemas na primeira versão deste toolbox. Desative a extensão com `stop ponytail`.
- **Dados:** por padrão, as estatísticas de tarefas permanecem no seu computador. Se alguém configurar um webhook (endereço web que recebe dados), elas serão enviadas após cada turno. Os nomes das tarefas são incluídos, a menos que isso seja desativado; um nome pode ser a primeira coisa que você digitou.
- **Verificado com:** ponytail 5.3.3.
- **Fonte:** [repositório](https://github.com/DietrichGebert/ponytail).

## Skills extras

Quatro skills de outras pessoas que preenchem lacunas do kit inicial. Todas são opcionais e não estão incluídas no kit. `/tpm-setup` pergunta quais você deseja. Para adicionar uma depois, execute a linha de instalação na pasta do projeto. É necessário Node.js 22.20 ou posterior. Para Claude Code, adicione `-a claude-code` ao final.

**Elas não conhecem as regras do kit.** Não verificam a linha de acordo em `AGENTS.md`, não utilizam os modelos nem marcam suas saídas como `Draft`. Confira você mesmo o acordo e copie para o documento da fase apenas o que aceitar. O instalador obtém a versão mais recente; leia uma skill antes de instalar ou atualizar.

### to-questionnaire

- **Problema que resolve:** apenas o cliente pode responder às perguntas em aberto e você não consegue se reunir em breve.
- **Use quando:** um Game Plan tem perguntas em aberto para uma pessoa.
- **Não use quando:** a resposta exige negociação. Converse com a pessoa.
- **Exemplo:** `npx skills add mattpocock/skills --skill to-questionnaire`, depois:

  ```text
  /to-questionnaire the open questions in tpm/game-plan.md
  ```

  A skill grava um arquivo e não envia nada. Use papéis em vez de nomes e leia o conteúdo antes de enviar.
- **Licença e fonte:** MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire).

### grill-me

- **Problema que resolve:** um pitch esconde suposições que ninguém declarou.
- **Use quando:** tem um rascunho de pitch e tempo para responder a várias rodadas de perguntas.
- **Não use quando:** o cliente precisa decidir. A skill recomenda uma resposta para cada pergunta, e “yes” a aceita.
- **Exemplo:** `npx skills add mattpocock/skills --skill grill-me grilling`, depois:

  ```text
  /grill-me tpm/pitches/reminders.md
  ```

  São necessárias as duas skills.
- **Licença e fonte:** MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me).

### pre-mortem

- **Problema que resolve:** um plano parece bom porque ninguém perguntou como poderia falhar.
- **Use quando:** prepara um Bet e quer comparar riscos reais com riscos exagerados.
- **Não use quando:** quer uma decisão. A skill também pressupõe o lançamento de um produto em 14 dias; explique que se trata de um Build Sprint de duas semanas.
- **Exemplo:** `npx skills add phuryn/pm-skills --skill pre-mortem`, depois:

  ```text
  /pre-mortem tpm/pitches/reminders.md. Este é um sprint de duas semanas, não um lançamento. Não pesquise na web.
  ```

  Sem a última frase, a skill pode pesquisar na web e enviar detalhes do cliente para uma busca.
- **Licença e fonte:** MIT, [skill](https://github.com/phuryn/pm-skills/tree/main/pm-execution/skills/pre-mortem).

### prototype

- **Problema que resolve:** uma discussão não consegue decidir como algo deve funcionar ou parecer.
- **Use quando:** os desenvolvedores executam um Spike com uma pergunta clara.
- **Não use quando:** precisa manter o código produzido. A skill não tem testes e possui pouco tratamento de erros intencionalmente.
- **Exemplo:** `npx skills add mattpocock/skills --skill prototype`, depois:

  ```text
  /prototype Um voluntário consegue renovar um empréstimo em duas etapas? Use dados fictícios.
  ```

- **Licença e fonte:** MIT, [skill](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype).

**Para as quatro**

- **Dados:** funcionam por meio do seu assistente de IA; portanto, os mesmos dados são enviados ao mesmo provedor. O instalador envia dados anônimos de uso. Para desativar, coloque `DISABLE_TELEMETRY=1` antes de `npx`.
- **Verificado com:** texto de cada skill, licença e instalação em 25/12/2026. Não testadas em uma tarefa real.
- **Remover uma:** `npx skills remove prototype`, substituindo pelo nome da skill.

## Conexões

Uma **conexão** permite que Claude utilize outro serviço em seu nome. Todas são opcionais, pois cada comando também aceita um arquivo local. [Configurar um projeto](setup.pt-BR.md#conexões) mostra como conectar e remover cada uma.

- **Podem acessar mais de um cliente.** Fathom e as conexões Google veem tudo o que sua conta consegue abrir, em todos os projetos em que você usa essa conta Claude. Identifique a reunião, o arquivo ou o cliente exato em cada solicitação.
- **Precisam de login no claude.ai**, exceto GitHub. As outras quatro não funcionam com uma chave de API.
- **O que sempre pede confirmação primeiro no kit inicial:** enviar, responder, encaminhar ou mover e-mails para a lixeira; criar filtros de e-mail; criar, alterar ou responder a eventos; salvar, alterar, compartilhar, comentar, solicitar acesso ou mover arquivos do Drive para a lixeira. No GitHub, toda ação de conexão que escreve, `git push` e todo comando da ferramenta `gh`, mesmo os que apenas leem.
- **O que ainda não tem essa regra:** criar rascunhos ou aplicar rótulos a e-mails, marcá-los como spam e excluir rascunhos. O Claude Code normalmente também pergunta antes dessas ações, mas pode não perguntar no modo automático ou depois que você autoriza a ferramenta.

### Fathom

- **Problema que resolve:** copiar manualmente uma transcrição de reunião para o projeto.
- **Pode ler:** gravações, resumos e transcrições que sua conta consegue acessar.
- **Pode enviar:** nada. Apenas lê.
- **Não use quando:** um participante não concordou com a gravação ou você já tem a transcrição em um arquivo.
- **Exemplo:** `/tpm-notes a reunião "Tool library kickoff" de 3 de dezembro`.
- **Verificado com:** documentação em 25/12/2026. Ainda não testado com uma conta real.
- **Fonte:** [documentação](https://developers.fathom.ai/mcp-docs/tools).

### Google Drive

- **Problema que resolve:** os documentos do cliente estão no Drive, que também é o local para compartilhar os documentos aceitos.
- **Pode ler:** todos os arquivos que sua conta consegue abrir.
- **Pode enviar:** arquivos novos e convites de compartilhamento. Também pode mover ou excluir arquivos, em geral os que criou.
- **Não use quando:** a pasta mistura clientes ou o documento ainda é um rascunho.
- **Exemplo:**

  ```text
  Leia apenas o documento do Drive "Tool library requirements". Liste as perguntas em aberto com citações.
  ```

- **Verificado com:** documentação e confirmação de que cada ação listada acima pede aprovação primeiro, em 25/12/2026. A ação em si ainda não foi testada.
- **Fonte:** [documentação](https://claude.com/docs/connectors/google/drive).

### Gmail

- **Problema que resolve:** escrever uma atualização de status com base em documentos já aceitos.
- **Pode ler:** todos os e-mails da conta.
- **Pode enviar:** novas mensagens, respostas e encaminhamentos. Também pode aplicar rótulos ou mover e-mails para a lixeira.
- **Não use quando:** a mensagem dá uma má notícia ou assume um compromisso. Converse com a pessoa.
- **Exemplo:**

  ```text
  Elabore um e-mail de status para o cliente com base em tpm/refresh/2026-12-18.md. Salve como rascunho. Não envie.
  ```

- **Verificado com:** documentação e confirmação de que cada ação listada acima pede aprovação primeiro, em 25/12/2026. A ação em si ainda não foi testada.
- **Fonte:** [documentação](https://claude.com/docs/connectors/google/gmail).

### Google Calendar

- **Problema que resolve:** preparar o Bet e a revisão do sprint com as pessoas e o texto corretos.
- **Pode ler:** eventos, convidados e disponibilidade nos calendários que sua conta consegue acessar.
- **Pode enviar:** eventos novos, alterados ou excluídos e respostas a convites. O Google pode enviar e-mails aos convidados a cada alteração.
- **Não use quando:** a data ainda não foi acordada. Pergunte às pessoas primeiro.
- **Exemplo:**

  ```text
  Prepare um evento de uma hora chamado "Bet" para terça-feira às 10h, sem convidados. Mostre-o antes de criar.
  ```

- **Verificado com:** documentação e confirmação de que cada ação listada acima pede aprovação primeiro, em 25/12/2026. A ação em si ainda não foi testada.
- **Fonte:** [documentação](https://claude.com/docs/connectors/google/calendar).

### GitHub Issues

- **Problema que resolve:** copiar manualmente uma lista de tarefas aceita para o tracker.
- **Pode ler:** issues do único repositório permitido pelo token.
- **Pode enviar:** novas issues, alterações e comentários, visíveis a todos com acesso ao repositório.
- **Não use quando:** o Dev Lead ainda não aceitou `tasks.md` ou o repositório é público e as tarefas descrevem trabalho de cliente.
- **Exemplo:** adicione o comando uma vez com `specify extension add github`. Depois de `/speckit-tasks`, em um projeto cujo Git remote seja esse repositório GitHub:

  ```text
  /speckit-github-taskstoissues
  ```

- **A partir do segundo sprint, continue a numeração das tarefas.** O comando ignora uma tarefa quando uma issue aberta ou fechada já possui seu número, mas toda nova lista de tarefas começa novamente em `T001`. Se a última issue for `T012`, altere a nova lista para começar em `T013` antes de executar o comando. Depois compare as issues com `tasks.md`.
- **Verificação de versão:** o manifesto da extensão GitHub no Spec Kit v1.5.1 declara a versão 1.0.9. O teste do fluxo abaixo foi executado com a extensão 1.0.7 em 25/12/2026; ele ainda não foi repetido com a versão 1.0.9.
- **Teste:** em um repositório privado de teste, em 25/12/2026, a primeira execução criou uma issue por tarefa e a segunda não criou nenhuma.
- **Fontes:** [extensão](https://github.com/github/spec-kit/tree/v1.4.7/extensions/github) e [servidor do GitHub](https://github.com/github/github-mcp-server).

## Se você utiliza outro assistente

O processo não depende do Claude. Ainda não testei o [kit inicial](setup.pt-BR.md) com outro assistente. Estas são as expectativas:

| Parte do kit | Com outro assistente |
| --- | --- |
| Modelos em `tpm/templates/` | Funcionam como estão. São texto simples |
| `AGENTS.md` | Alguns assistentes leem o arquivo. Se o seu não ler, cole seu conteúdo no chat primeiro |
| Comandos em `.claude/skills/` | Podem funcionar se o assistente oferecer suporte a [Agent Skills](https://agentskills.io). Caso contrário, cole as etapas |
| `.claude/settings.json` | Não funciona. **Você perde o bloqueio de arquivos e as perguntas de aprovação**; configure os mesmos limites no seu assistente |
| spec-kit | Oferece suporte a outros assistentes. As instruções próprias explicam como escolher o seu |

## Manter esta página atualizada

As ferramentas mudam mais rápido que o processo. Ao atualizar uma ferramenta, execute novamente seu exemplo, releia sua política de dados e atualize a versão aqui.
