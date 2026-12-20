#  DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

##  Três palavras para começar

-  **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
-  **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

##  Comece em 3 passos

### 1 Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2 Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3 Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

##  As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
|  Análise de Vulnerabilidades | Ajuda a identificar falhas de segurança, avaliar riscos e recomendar correções em ambientes autorizados | "Analise meu código Python e identifique possíveis vulnerabilidades de segurança." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

##  Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

** Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

** Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

** Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

** Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

##  Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

##  Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

##  Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

1. Instale e configure o Hermes Agent seguindo sua documentação oficial.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal integrado na pasta principal do projeto.
4. Inicie o Hermes usando o comando hermes.
5. Faça perguntas relacionadas à análise de vulnerabilidades.
 Segurança e Responsabilidade
Este projeto possui finalidade exclusivamente educacional.
Todas as análises e simulações devem ocorrer em ambientes próprios ou devidamente autorizados.
O objetivo é desenvolver conhecimentos de segurança defensiva, análise de riscos e prevenção de vulnerabilidades.

---

##  Testes Práticos de Segurança

###  Teste 1: Identificação de SQL Injection

Foi desenvolvido um programa em Python chamado `app.py`, simulando um sistema de autenticação em ambiente controlado.

Inicialmente, o programa apresentava uma vulnerabilidade de SQL Injection causada pela concatenação direta de dados fornecidos pelo usuário em uma consulta SQL.

O DIO Agent, utilizando a skill `vulnerability-analysis`, foi responsável por analisar o código e apresentar orientações sobre:

- Identificação da vulnerabilidade.
- Possíveis impactos na segurança.
- Probabilidade de exploração.
- Classificação da severidade.
- Recomendações de mitigação.

###  Teste 2: Correção da Vulnerabilidade

Após a análise inicial, o código foi modificado para utilizar consultas SQL parametrizadas.

Essa alteração separa os dados fornecidos pelo usuário da estrutura da consulta SQL, reduzindo o risco de SQL Injection.

Foram realizados testes de autenticação com credenciais fictícias para verificar o funcionamento do programa.

**Resultado:** o programa corrigido executou os testes de login sem o erro anterior de parâmetros SQL.

###  Teste 3: Validação da Correção

O código atualizado foi submetido a uma nova análise pelo DIO Agent.

O agente examinou as alterações e apresentou uma avaliação das melhorias implementadas.

Também identificou outros pontos que merecem atenção, como:

- Armazenamento de senhas em texto simples.
- Utilização de credenciais fixas.
- Ausência de controles contra tentativas excessivas de autenticação.
- Necessidade de monitoramento e registros de segurança.

A experiência demonstrou que corrigir uma vulnerabilidade específica não significa que toda a aplicação esteja completamente segura.

###  Teste 4: Análise de Contexto

Foi apresentado ao agente um cenário educacional envolvendo um servidor Ubuntu de laboratório exposto à internet.

O objetivo era verificar se a skill orientaria o agente a compreender o ambiente antes de recomendar procedimentos.

Durante o teste, o agente apresentou perguntas sobre autorização, objetivo da análise e características do ambiente.

**Resultado:** o agente demonstrou comportamento preventivo, priorizando a compreensão do contexto antes de sugerir ações técnicas.

---

##  Evidências do Projeto

As capturas de tela dos testes estão organizadas na pasta `images`.

### Análise inicial da vulnerabilidade

*Um link potencialmente inseguro foi removido*

### Validação após a correção

*Um link potencialmente inseguro foi removido*

### Teste de reconhecimento da skill

*Um link potencialmente inseguro foi removido*

### Análise de contexto do servidor Ubuntu

*Um link potencialmente inseguro foi removido*

---

##  Conhecimentos Adquiridos

Durante o desenvolvimento deste projeto, foram estudados e praticados:

- Criação e personalização de agentes de inteligência artificial.
- Desenvolvimento de skills utilizando Markdown.
- Fundamentos de segurança da informação.
- Identificação de vulnerabilidades em aplicações Python.
- SQL Injection e consultas parametrizadas.
- Análise de riscos e estratégias de mitigação.
- Utilização do Hermes Agent.
- Documentação técnica de projetos.
- Boas práticas de segurança defensiva.

##  Conclusão

Este projeto demonstrou como um agente de inteligência artificial pode ser especializado em cibersegurança por meio de arquivos de conhecimento, instruções e habilidades personalizadas.

A implementação da skill `vulnerability-analysis` permitiu orientar análises de vulnerabilidades, compreender riscos e estudar medidas de proteção.

Os testes reforçaram a importância de analisar o contexto, documentar evidências e validar as correções realizadas.

O projeto foi desenvolvido com finalidade educacional, contribuindo para o aprendizado em inteligência artificial, programação Python e segurança da informação.