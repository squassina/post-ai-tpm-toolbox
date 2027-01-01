# Estudo de caso: o toolbox construído segundo suas próprias regras

[English](case-study.md) · **Português (Brasil)**

Este toolbox foi reescrito em dezembro de 2026 com IA, seguindo a regra que ensina: **a IA elabora rascunhos; pessoas decidem.** Esta página mostra o que os rascunhos erraram, como cada problema foi encontrado e o que decidi. Cada linha aponta para o registro público.

**Em resumo:** os rascunhos pareciam prontos. Os problemas sérios só apareceram quando algo foi testado ou auditado. A maior correção foi excluir trabalho.

## Ponto de partida

O primeiro toolbox, de 2022, era uma página e um diagrama. Uma auditoria em 03/12/2026 listou [10 problemas](../history.md#2026-12-03-audit-of-the-original-tpm-toolbox). Dois são especialmente importantes para quem planeja projetos:

- A tabela de alocação colocava os mesmos desenvolvedores em tempo integral em duas fases simultâneas.
- O cliente não participava da revisão do trabalho; assim, uma equipe poderia construir durante seis semanas sem feedback planejado.

Os 10 itens foram [corrigidos ou deixaram de ser relevantes](../history.md#what-happened-to-the-audit-findings).

## O que deu errado e o que mudou

| O rascunho dizia | O que revelou o problema | Decisão |
| --- | --- | --- |
| O kit roda em um contêiner | Ao utilizá-lo, um build de 2 GB e um segundo login vinham antes do primeiro rascunho | Remover o contêiner ([8](https://github.com/squassina/post-ai-tpm-toolbox/pull/8)) |
| A IA pede confirmação antes de publicar | Teste com conexões reais: entre 19 ferramentas GitHub que escrevem, as regras cobriam uma | Regras por padrão, não por nome ([6](https://github.com/squassina/post-ai-tpm-toolbox/pull/6)) |
| As verificações automáticas protegem as regras de segurança | Ao excluir uma regra de segurança, as verificações continuaram passando | As verificações agora exigem as regras principais ([9](https://github.com/squassina/post-ai-tpm-toolbox/pull/9)) |
| O próximo refresh lê todas as notas novas | Ao ler o comando, descobri que ele ignorava notas aceitas tardiamente | Ignorar apenas o que um documento aceito já utilizou ([3](https://github.com/squassina/post-ai-tpm-toolbox/pull/3)) |

## A decisão que teve um custo

Remover o contêiner tornou o kit mais fácil de iniciar e menos seguro. Dentro dele, os comandos não conseguiam acessar os logins e outros projetos no computador. Sem o contêiner, “use apenas o material deste cliente” é uma instrução, não uma barreira.

Escolhi o kit mais simples porque ele é um conjunto de arquivos de texto, e nenhum deles usa contêiner. A página de [configuração](setup.pt-BR.md#informacoes-importantes) explica o que foi perdido e o que fazer quando um cliente precisa de separação real. A IA pode listar opções como essas. Não pode decidir qual risco é aceitável nem responder por ele.

## O que eu diria a outra equipe

1. **Teste a promessa, não o documento.** O kit prometia que a IA pediria confirmação primeiro, mas isso não acontecia com a maioria das ferramentas do GitHub.
2. **Espere que o primeiro rascunho seja grande demais.** Agora é barato construir algo de que ninguém precisa.
3. **Quebre uma regra de propósito.** Uma verificação que nunca falhou ainda não foi testada.
4. **Registre quem decidiu.** As [notas de design](../specs/002-tpm-starter-kit/research.md) registram cada decisão, sua justificativa e as opções descartadas.

## O que isto não demonstra

- **Sem cliente e sem equipe.** Desempenhei todos os papéis; portanto, isto testa a regra e as ferramentas, não o ciclo de três semanas.
- **Nenhuma economia de tempo medida.** Não medi e não afirmo que houve economia.
- **Ainda sem leitor externo.** O teste com um TPM que não conhece o guia [continua pendente](../specs/001-post-ai-tpm-guide/tasks.md).

Se experimentar o processo em um projeto real, [conte o que deu errado](https://github.com/squassina/post-ai-tpm-toolbox/issues).
