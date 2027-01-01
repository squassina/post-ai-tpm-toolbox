# Post-AI TPM Toolbox

[English](README.md) · **Português (Brasil)**

[![Check](https://github.com/squassina/post-ai-tpm-toolbox/actions/workflows/check.yml/badge.svg)](https://github.com/squassina/post-ai-tpm-toolbox/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**A IA elabora rascunhos; pessoas decidem.** Uma forma de entregar projetos para clientes quando produzir rascunhos é barato, mas chegar a um acordo continua sendo trabalho humano.

A IA torna barato produzir rascunhos: uma opção de design, uma especificação ou uma lista de tarefas pode ficar pronta para revisão pouco depois de ser solicitada. Decidir o que vale a pena construir e chegar a um acordo com o cliente continua sendo trabalho das pessoas. Este guia ajuda Technical Project Managers (TPMs) que trabalham com equipes pequenas de desenvolvimento a conduzir projetos com essa divisão:

- **[O ciclo](#o-ciclo)**: seis fases, cada uma com responsável, critério de saída e prompt.
- **[Kit inicial](docs/setup.pt-BR.md)**: modelos e comandos que aguardam sua confirmação de que o cliente permite o uso de IA.
- **[Estudo de caso](docs/case-study.pt-BR.md)**: o que deu errado quando construí este toolbox seguindo suas próprias regras e quais decisões tomei.

O processo combina ideias de três fontes:

- [Shape Up](https://basecamp.com/shapeup): shaping, betting e tempo fixo com escopo flexível.
- [Playbook de engenharia da Microsoft](https://microsoft.github.io/code-with-engineering-playbook/): game plans (designs de alto nível) e spikes (experimentos curtos).
- [Manifesto Ágil](https://agilemanifesto.org/): colaboração próxima com o cliente e adaptação a mudanças.

O ciclo de três semanas é uma proposta minha, assim como minha opinião sobre a economia de tempo com IA. Nenhum dos dois é um resultado medido. Experimente o processo e ajuste-o ao seu projeto.

## Instalar os comandos

Execute no diretório do seu projeto. É necessário Node.js 22.20 ou posterior:

```bash
npx skills add squassina/post-ai-tpm-toolbox --skill 'tpm-*'
```

Depois, abra seu assistente de IA nesse diretório e digite `/tpm-setup`. O comando adiciona os modelos, as regras de dados e as configurações de aprovação necessárias aos demais comandos. Para detalhes ou configuração sem Node.js, consulte [Configurar um projeto](docs/setup.pt-BR.md).

## O ciclo

```mermaid
flowchart TB
    subgraph start["Uma vez, no início"]
        GP["Game Plan"] --> S1["Primeiro Shape<br/>2 semanas"]
        S1 --> B1["Primeiro Bet<br/>1 semana"]
        SP["Spike<br/>do Game Plan<br/>ao primeiro Build Sprint"] -->|respostas| B1
    end
    subgraph cycle["Repete a cada três semanas"]
        BS["Build Sprint<br/>semanas 1–2"] --> R["Refresh<br/>semana 3"]
        SH["Shape<br/>semanas 1–2"] --> B["Bet<br/>semana 3"]
    end
    B1 --> BS
    SP -->|equipe pronta| BS
    B1 --> SH
    B -->|próximo ciclo| BS
    R -->|feedback| SH
```

**No início**, a duração do Game Plan depende do projeto. O primeiro Shape leva duas semanas e o primeiro Bet, uma. O Spike começa durante o Game Plan e vai até o primeiro Build Sprint, para que os desenvolvedores aprendam a tecnologia antes de construir com ela.

**Depois, o ciclo de três semanas se repete:**

- **Semanas 1–2:** os desenvolvedores constroem o que foi acordado no Bet anterior. Ao mesmo tempo, o TPM, o Dev Lead e o cliente definem o que poderá vir a seguir.
- **Semana 3, dias 1–2:** cliente e equipe concordam com o próximo Bet.
- **Semana 3, dias 3–5:** a IA prepara o pacote do sprint a partir do Bet, e as pessoas o revisam.
- **Toda a semana 3:** os desenvolvedores fazem o Refresh: corrigem, aprendem e se preparam.

Um **Bet** é um conjunto de trabalho que cliente e equipe concordam em entregar em um Build Sprint. O **pacote do sprint** contém sua especificação, plano e lista de tarefas.

## Quem participa

- **Cliente:** pessoa, área ou organização que tem a necessidade. Aprova os Bets e aceita o resultado.
- **TPM:** conecta cliente e equipe e questiona o design e o processo.
- **Dev Lead:** desenvolvedor sênior e referência técnica da equipe. É um par, não o gestor da equipe, porque as pessoas questionam ideias de um par com mais abertura.
- **Dev:** constrói e testa a solução.
- **SME (Subject Matter Expert):** conhece profundamente uma tecnologia e ajuda quando a equipe fica bloqueada.

| Fase | Cliente | TPM | Dev Lead | Dev | SME |
| --- | :---: | :---: | :---: | :---: | :---: |
| Game Plan | P | F | F | S | S |
| Spike | - | S | P | F | S |
| Shape | P | F | P | - | S |
| Bet | P | F | F | P | - |
| Build Sprint | P | S | P | F | S |
| Refresh | P | P | P | F | S |

**F**: dedicação integral. **P**: dedicação parcial. **S**: apoio quando solicitado. **-**: não participa.

Ninguém trabalha em tempo integral em duas fases que acontecem ao mesmo tempo.

## As fases

Cada fase termina com um prompt que você pode adaptar para qualquer assistente de IA. Forneça ao assistente as entradas da fase junto com o prompt. Primeiro, confirme que o acordo com o cliente permite compartilhar materiais do projeto. Consulte [Ferramentas e regras de dados](docs/tools.pt-BR.md) para saber o que nunca compartilhar e quais ferramentas podem ajudar. Para começar com modelos e comandos prontos, consulte [Configurar um projeto](docs/setup.pt-BR.md).

### Game Plan

Acorde o objetivo e o design de alto nível. Consulte a [receita de design](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/high-level-design-recipe/) do playbook.

- **Entradas:** solicitação do cliente.
- **Etapas:** esclarecer objetivo e limites, comparar opções de design, escolher uma e listar o que ainda é desconhecido.
- **Saídas:** design de alto nível e objetivos.
- **Responsável:** TPM.
- **Concluído quando:** o cliente aprovar.
- **Rascunhos da IA:** opções de design, riscos e perguntas em aberto.
- **Aceito por:** TPM e Dev Lead; depois, cliente.

> Leia esta solicitação do cliente. Apresente três opções de design com a principal troca de cada uma, os maiores riscos e as perguntas que precisamos fazer ao cliente. Identifique todas as suposições que fizer.

### Spike

Aprenda a tecnologia e responda às perguntas em aberto antes do Build Sprint. Consulte o [spike técnico](https://microsoft.github.io/code-with-engineering-playbook/design/design-reviews/recipes/technical-spike/) do playbook.

- **Entradas:** tecnologia definida no Game Plan e incógnitas técnicas.
- **Etapas:** permitir que os desenvolvedores pratiquem com a tecnologia, transformar cada incógnita em uma pergunta, executar o menor experimento capaz de respondê-la e registrar a resposta. Respostas das quais um Bet depende devem chegar antes desse Bet.
- **Saídas:** descobertas e desenvolvedores que já utilizaram a tecnologia.
- **Responsável:** Dev Lead.
- **Concluído quando:** cada incógnita tiver resposta ou virar um risco declarado, e os desenvolvedores tiverem experimentado a tecnologia que utilizarão.
- **Rascunhos da IA:** experimentos e resumo dos resultados.
- **Aceito por:** Dev Lead.

> Precisamos saber se [tecnologia] consegue atender a [necessidade]. Proponha o menor experimento que provaria que não consegue. Liste o que medir e qual resultado significa “não”.

### Shape

Transforme uma necessidade em um **pitch**: o problema, um esboço de solução, os riscos e por que isso importa. Não inclua designs detalhados nem tarefas. Consulte [Shaping](https://basecamp.com/shapeup/1.1-chapter-02).

- **Entradas:** Game Plan e feedback de ciclos anteriores.
- **Etapas:** descrever o problema, esboçar uma solução que caiba em duas semanas, procurar riscos e cortar o que não for necessário.
- **Saídas:** pitches.
- **Responsável:** TPM.
- **Concluído quando:** cada pitch consegue explicar por que importa.
- **Rascunhos da IA:** pitches e questionamentos às suposições.
- **Aceito por:** TPM.

> Atue como um cliente cético. Leia este pitch e diga qual parte não resolve o problema declarado, o que pode levar mais de duas semanas e o que poderíamos remover.

### Bet

Decida o que construir a seguir pelo valor para o cliente, não pelo esforço. Consulte [Betting](https://basecamp.com/shapeup/2.1-chapter-07).

- **Entradas:** pitches.
- **Etapas:** comparar pitches, acordar um Bet, elaborar o pacote do sprint e revisar cada parte antes de elaborar a seguinte.
- **Saídas:** Bet aprovado e seu pacote do sprint.
- **Responsável:** TPM.
- **Concluído quando:** o cliente aprovar o Bet e os revisores aceitarem o pacote.
- **Rascunhos da IA:** comparação dos pitches; depois, especificação, plano e lista de tarefas.
- **Aceito por:** cliente para o Bet, TPM para a especificação e Dev Lead para o plano e as tarefas.

> Compare estes pitches pelo valor para o cliente, risco e aprendizado. Não escolha um. Mostre o que deixamos de ganhar com cada escolha.

Para ver as etapas e um exemplo completo, consulte [Do Bet ao sprint com IA](docs/sprint-with-ai.pt-BR.md).

Um pitch que perde não vai para um backlog. Se for importante, alguém o trará de volta.

### Build Sprint

Entregue o Bet sem interrupções. Consulte [Building](https://basecamp.com/shapeup/3.1-chapter-10).

- **Entradas:** pacote do sprint.
- **Etapas:** os desenvolvedores organizam o trabalho, constroem e testam em pequenas partes, fazem alinhamentos diários e mostram o resultado ao cliente antes do fim do sprint.
- **Saídas:** incremento funcional, ou seja, uma parte utilizável da solução.
- **Responsável:** Dev Lead.
- **Concluído quando:** o cliente viu o trabalho e aceitou ou rejeitou o resultado.
- **Rascunhos da IA:** código, testes e resumos de status.
- **Aceito por:** Dev Lead para o código, TPM para o status e cliente para o resultado.

> Compare o trabalho concluído com a especificação. Liste o que foi feito, o que falta e o que foi adicionado sem solicitação. Aponte a evidência de cada item.

Agentes de IA podem executar algumas tarefas junto aos desenvolvedores. Cada tarefa de agente tem um Dev responsável, e uma pessoa revisa e integra toda mudança. Consulte [Construir com agentes de desenvolvimento de IA](docs/build-with-agents.pt-BR.md).

### Refresh

Reduza o ritmo, corrija e aprenda. Consulte [Cool-down](https://basecamp.com/shapeup/2.2-chapter-08#cool-down).

- **Entradas:** incremento e feedback do cliente.
- **Etapas:** corrigir o que precisa, discutir o que mudar e executar pequenos spikes para trabalhos futuros.
- **Saídas:** correções, lições e respostas de pequenos spikes.
- **Responsável:** Dev Lead.
- **Concluído quando:** as lições estão registradas e a equipe está pronta para o próximo sprint.
- **Rascunhos da IA:** temas do feedback e propostas de melhorias.
- **Aceito por:** Dev Lead.

> Agrupe este feedback em temas. Para cada um, cite os comentários que o sustentam e sugira uma mudança que poderíamos experimentar no próximo ciclo.

## Como o trabalho do TPM muda

Você passa menos tempo produzindo documentos e mais tempo revisando-os e conversando com pessoas.

| Delegar à IA | Revisar pessoalmente | Continuar fazendo pessoalmente |
| --- | --- | --- |
| Primeiros rascunhos de pitches, especificações e relatórios de status | Corresponde ao que o cliente pediu? | Construir confiança com o cliente |
| Resumos de notas e feedback | Há algo inventado, ausente ou desatualizado? | Negociar escopo e dizer não |
| Listas de riscos e perguntas em aberto | O que importa neste projeto? | Perceber quando alguém está preocupado ou bloqueado |
| Comparação do resultado com sua especificação | A evidência é real? | Assumir compromissos e responder por eles |

Um rascunho bem escrito não é necessariamente correto. Antes de aceitar um rascunho:

1. Rastreie cada afirmação importante até sua fonte.
2. Pergunte o que está faltando, não apenas o que está errado.
3. Corte tudo o que ninguém pediu.
4. Esteja preparado para responder pelo conteúdo. Se não estiver, ele ainda não está pronto.

## Quando as coisas não saem como planejado

- **O cliente não permite IA em seus materiais.** Execute as mesmas fases e peça às pessoas que escrevam os rascunhos. Responsáveis, revisões e critérios de saída permanecem iguais. Espere encaixar menos trabalho em cada Bet.
- **Um rascunho está errado, mas é convincente.** Use as quatro verificações acima. Se um erro passar, corrija o rascunho de origem e tudo o que foi construído a partir dele.
- **O cliente não pode participar do Bet.** Remarque a reunião. Sem Bet aprovado, nenhum Build Sprint começa.
- **O Shape não está pronto quando a construção termina.** Não preencha a lacuna com trabalho sem shaping. Faça um Bet menor que esteja pronto ou estenda o Refresh.
- **A equipe não conhece uma tecnologia.** Execute um spike primeiro. O trabalho que depende da resposta aguarda um Bet posterior.
- **O trabalho não cabe em duas semanas.** Reduza o escopo. Não estenda o sprint.

## Origem deste guia

Este guia evoluiu do primeiro TPM Toolbox, escrito antes de ferramentas de IA fazerem parte do trabalho. Consulte o [histórico](../history.md) para ver o texto original, a auditoria e o que mudou e por quê.
