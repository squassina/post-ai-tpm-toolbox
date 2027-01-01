# Configurar um projeto

[English](setup.md) · **Português (Brasil)**

O [kit inicial](../starter) é uma pasta que você copia para cada projeto de cliente. Ele contém modelos para os documentos das fases, comandos que elaboram esses documentos e configurações seguras por padrão. O [guia principal](../README.pt-BR.md) explica as fases.

Você precisa de Git, uma conta Claude e [Claude Code](https://code.claude.com/docs/en/setup) 2.1.277 ou posterior.

Sem IA, copie apenas `starter/tpm/templates/` e preencha os modelos manualmente.

## De uma pasta vazia ao primeiro rascunho

1. Confirme que o contrato com o cliente permite o uso de IA. Consulte as [regras de dados](tools.pt-BR.md#regras-de-dados).
2. Crie uma nova pasta para cada cliente, de uma das duas maneiras.

   **Com Node.js 22.20 ou posterior**, instale os comandos, inicie Claude Code e digite `/tpm-setup`. O comando copia o restante do kit, não substitui arquivos e pergunta quais [skills extras](tools.pt-BR.md#skills-extras) você quer. Depois, reinicie Claude Code para que ele carregue as configurações:

   ```bash
   mkdir meu-projeto && cd meu-projeto && git init
   npx skills add squassina/post-ai-tpm-toolbox --skill 'tpm-*' -a claude-code
   claude
   ```

   O instalador envia dados anônimos de uso. Para desativar isso, coloque `DISABLE_TELEMETRY=1` antes de `npx`. Mantenha a parte `--skill`, ou ele oferecerá apenas as ferramentas que este repositório usa internamente.

   **Sem Node.js**, use o script. Ele copia o kit e cria o primeiro commit Git:

   ```bash
   git clone https://github.com/squassina/post-ai-tpm-toolbox
   post-ai-tpm-toolbox/new-project.sh meu-projeto
   cd meu-projeto
   ```

3. Preencha “Project facts” em `AGENTS.md`. Os comandos param até que a linha sobre o acordo esteja marcada como “yes”.
4. Salve a solicitação do cliente como `request.md`. Para praticar, use este exemplo fictício:

   ```text
   Emprestamos ferramentas a 400 associados. Eles esquecem de devolvê-las,
   impedindo que outras pessoas as peguem emprestadas. Voluntários passam
   boa parte da manhã de sábado telefonando. Não podemos substituir nosso
   sistema de empréstimos neste ano, e alguns associados não têm e-mail.
   ```

5. Inicie Claude Code com `claude`. Leia a pergunta de confiança e escolha “Yes” se concordar. Depois, digite:

   ```text
   /tpm-game-plan request.md
   ```

6. Revise `tpm/game-plan.md`. Corrija-o, escolha uma opção com as pessoas citadas e altere o status para `Accepted`, adicionando os papéis e a data. A IA não executa essa etapa.

## Os comandos

| Fase | Comando | O que ele elabora |
| --- | --- | --- |
| Uma vez, no início | `/tpm-setup` | Nada. Adiciona os arquivos do kit à pasta |
| Após uma conversa | `/tpm-notes call.txt` | Notas com citações |
| Game Plan | `/tpm-game-plan request.md` | Três opções de design, riscos e perguntas em aberto |
| Shape | `/tpm-shape` e a necessidade | Um pitch |
| Bet | `/tpm-bet` | Comparação dos pitches aceitos |
| Refresh | `/tpm-refresh feedback.md` | Temas com citações e mudanças a experimentar |

Para um Spike, preencha `tpm/templates/spike.md`. Depois do Bet, consulte [Do Bet ao sprint](sprint-with-ai.pt-BR.md). Para o Build Sprint, `tpm/templates/sprint-board.md` mostra quem executa cada tarefa, inclusive quando [agentes de IA](build-with-agents.pt-BR.md) fazem parte do trabalho.

### Notas de uma conversa

1. Peça a todos os participantes que concordem antes de gravar. Se alguém não concordar, não use a transcrição.
2. Salve-a como `call.txt` na pasta do projeto e execute `/tpm-notes call.txt`. O comando pergunta se todos concordaram antes de abrir o arquivo.
3. Revise e aceite as notas em `tpm/notes/`. Os outros comandos poderão utilizá-las.

## Informações importantes

- **As configurações são uma rede de proteção, não uma barreira absoluta.** Elas impedem que as ferramentas de arquivos do Claude abram arquivos comuns de credenciais e pedem confirmação antes de enviar, compartilhar ou criar itens nas ferramentas listadas. Um script ainda pode ler qualquer arquivo que você consiga ler; portanto, mantenha segredos fora da pasta.
- **Todos os seus projetos compartilham** um login, suas configurações pessoais e extensões, além de um único local para o histórico de sessões, que pode conter material de clientes. Claude também pode acessar as outras pastas de projeto. Se um cliente precisar de separação real, use outra conta de usuário no computador ou outro computador. Quando um projeto terminar, execute `claude purge .` na pasta dele para excluir o histórico local.
- **Um `CLAUDE.md` ou `CLAUDE.local.md` existente** na pasta do projeto impede Claude Code de carregar `AGENTS.md`. Adicione a linha `@AGENTS.md` ao seu `CLAUDE.md`.

## Conexões

Opcional. Primeiro, leia [o que cada conexão pode acessar e enviar](tools.pt-BR.md#conexoes).

- **Fathom, Google Drive, Gmail e Google Calendar:** conecte ou desconecte em `claude.ai/customize/connectors` e reinicie Claude Code. `/mcp` desativa uma conexão apenas para este projeto.
- **GitHub Issues:** crie um [token de acesso granular](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) exclusivo para este repositório, com permissão “Issues: read and write”. Execute no diretório do projeto, cole o token e pressione Enter:

  ```bash
  bash -c 'read -rsp "Token: " T && claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer $T"'
  ```

  Para removê-lo, execute `claude mcp remove github`. Exclua o token no GitHub.
