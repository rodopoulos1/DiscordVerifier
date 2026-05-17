# 📖 Tutorial completo — Discord Verifier

Este guia cobre tudo do zero: desde criar o bot no Discord até configurar os cargos, as permissões dos canais e deixar o bot rodando 24 horas por dia.

> Algo deu errado? Consulte o [FAQ e solução de problemas](FAQ.md).

---

## 📋 Índice

0. [💻 Abrindo o terminal](#0-abrindo-o-terminal)
1. [🐍 Instalando o Python](#1-instalando-o-python)
2. [🌿 Instalando o Git](#2-instalando-o-git)
3. [📥 Clonando o repositório](#3-clonando-o-repositorio)
4. [🖥️ Instalando o VS Code](#4-instalando-o-vs-code)
5. [📦 Instalando as dependências](#5-instalando-as-dependencias)
6. [🤖 Criando o bot no Discord](#6-criando-o-bot-no-discord)
7. [📨 Convidando o bot para o servidor](#7-convidando-o-bot-para-o-servidor)
8. [🎭 Criando os cargos no servidor](#8-criando-os-cargos)
9. [📐 Configurando a hierarquia de cargos](#9-hierarquia-de-cargos)
10. [🔒 Configurando as permissões dos canais](#10-permissoes-dos-canais)
11. [🎨 Personalizando a mensagem de verificação (opcional)](#11-personalizando-o-embed)
12. [⚙️ Configurando o .env](#12-configurando-o-env)
13. [🛡️ Sistema de segurança — whitelist de servidores](#13-sistema-de-seguranca)
14. [🚀 Rodando o bot](#14-rodando-o-bot)
15. [☁️ Hospedando o bot 24/7](#15-hospedando-o-bot)
16. [✅ Considerações finais](#consideracoes-finais)

---

<a id="0-abrindo-o-terminal"></a>

## 💻 0. Abrindo o terminal

O terminal é onde você digita comandos para instalar e rodar o bot. Veja como abrir em cada sistema:

### 🖥️ Windows

**Opção 1 — Prompt de Comando:**
1. Pressione `Windows + R`
2. Digite `cmd` e pressione Enter

**Opção 2 — PowerShell (recomendado):**
1. Clique no menu Iniciar
2. Busque por `PowerShell`
3. Clique em **Windows PowerShell**

**Opção 3 — Pelo VS Code (mais prático, após a seção 4):**
1. Abra o VS Code na pasta do projeto
2. Pressione `` Ctrl+` `` (acento grave) para abrir o terminal integrado

### 🍎 macOS

1. Pressione `Command + Espaço` para abrir o Spotlight
2. Digite `Terminal` e pressione Enter

### 🐧 Linux

Pressione `Ctrl+Alt+T` — funciona na maioria das distribuições.

---

<a id="1-instalando-o-python"></a>

## 🐍 1. Instalando o Python

O bot é escrito em Python, então você precisa instalá-lo antes de tudo.

1. Acesse **https://www.python.org/downloads/release/python-3119/**
2. Baixe o instalador da versão **Python 3.11** (recomendada para este projeto)
3. Execute o instalador
4. **IMPORTANTE:** na primeira tela do instalador, marque a opção **“Add Python to PATH”** antes de clicar em Install Now

Para verificar se deu certo, abra o terminal e rode:
```bash
python --version
```
Deve aparecer algo como `Python 3.11.x`.

---

<a id="2-instalando-o-git"></a>

## 🌿 2. Instalando o Git

O Git é necessário para baixar o projeto do GitHub.

1. Acesse **https://git-scm.com/downloads**
2. Baixe a versão para seu sistema operacional
3. Execute o instalador com as opções padrão

Para verificar se deu certo:
```bash
git --version
```

---

<a id="3-clonando-o-repositorio"></a>

## 📥 3. Clonando o repositório

Agora que o Git está instalado, baixe o projeto. Abra o terminal, navegue até a pasta onde quer salvar e rode:

```bash
git clone https://github.com/rodopoulos1/DiscordVerifier.git
cd DiscordVerifier
```

---

<a id="4-instalando-o-vs-code"></a>

## 🖥️ 4. Instalando o VS Code

O VS Code é o editor recomendado para editar o `.env` e acompanhar o projeto.

1. Acesse **https://code.visualstudio.com/**
2. Clique em **Download for Windows** (ou seu sistema operacional)
3. Execute o instalador com as opções padrão

**Extensões recomendadas após instalar:**
- **Python** (Microsoft) — suporte completo a Python no VS Code
- **Python Indent** — indentação automática correta

Para instalar extensões: pressione `Ctrl+Shift+X`, busque pelo nome e clique em **Install**.

**Abrindo o projeto no VS Code:**
```bash
code .
```
Rode esse comando dentro da pasta `DiscordVerifier` para abrir o projeto diretamente.

---

<a id="5-instalando-as-dependencias"></a>

## 📦 5. Instalando as dependências

Com o projeto aberto, instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

> **O que é pip?** É o gerenciador de pacotes do Python — ele baixa e instala bibliotecas automaticamente. O arquivo `requirements.txt` lista tudo que o projeto precisa; esse comando instala tudo de uma vez.

---

<a id="6-criando-o-bot-no-discord"></a>

## 🤖 6. Criando o bot no Discord

### 📁 6.1 Criando a aplicação

1. Acesse **https://discord.com/developers/applications**
2. Faça login com sua conta Discord
3. Clique em **New Application** (canto superior direito)
4. Dê um nome para a sua aplicação (ex: `Verifier`) e clique em **Create**

### 🤖 6.2 Criando o bot

1. No menu lateral esquerdo, clique em **Bot**
2. Clique em **Add Bot** e confirme clicando em **Yes, do it!**

### 🔑 6.3 Copiando o token

O token é a senha do seu bot — **nunca compartilhe com ninguém**.

1. Na página do Bot, clique em **Reset Token**
2. Confirme a ação
3. Copie o token gerado — você vai precisar dele na seção 8

> ⚠️ Se alguém tiver o token do seu bot, ele tem controle total sobre ele. Nunca suba o `.env` para o GitHub.

### ⚙️ 6.4 Ativando os Intents

Os Intents são permissões que o bot precisa para acessar determinadas informações do servidor.

1. Ainda na página **Bot**, desca até **Privileged Gateway Intents**
2. Ative a opção **Server Members Intent**
3. Clique em **Save Changes**

---

<a id="7-convidando-o-bot-para-o-servidor"></a>

## 📨 7. Convidando o bot para o servidor

1. Acesse **https://discordapi.com/permissions.html**
2. No campo **Client ID**, cole o ID da sua aplicação
   - Para pegar o Client ID: no [Portal de Desenvolvedores](https://discord.com/developers/applications), abra sua aplicação e copie o **Application ID** na aba **General Information**
3. Marque as permissões: **Manage Roles**, **Send Messages**, **Embed Links**, **Attach Files**
4. O link de convite vai aparecer automaticamente na parte de baixo da página
5. Acesse o link, selecione seu servidor e clique em **Autorizar**

Aproveite agora para pegar os IDs que você vai precisar na seção 11:
1. No Discord, vá em **Configurações → Avançado** e ative o **Modo de Desenvolvedor**
2. Clique com o botão direito no canal de verificação → **Copiar ID do canal**
3. Clique com o botão direito no ícone do servidor → **Copiar ID do servidor**
4. Clique com o botão direito no cargo desejado → **Copiar ID do cargo**

---

<a id="8-criando-os-cargos"></a>

## 🎭 8. Criando os cargos no servidor

Antes de configurar o bot, você precisa criar os cargos que ele vai gerenciar. Cargos no Discord são como “rótulos” que você dá aos membros para controlar o que cada um pode ver e fazer.

Neste projeto você vai precisar de **três cargos**:

| Cargo | Para quê serve | Obrigatório? |
|---|---|---|
| **Cargo do bot** | Criado automaticamente quando o bot entra no servidor | Sim (automático) |
| **Cargo Verificado** | Dado ao membro após ele se verificar — libera acesso aos canais | Sim |
| **Cargo Inicial** | Dado ao membro assim que ele entra, antes de verificar — restringe acesso | Opcional |

> 💡 O **Cargo Inicial** é opcional mas fortemente recomendado. Sem ele, membros não verificados podem ver os canais normalmente enquanto não se verificam.

### 📝 Como criar um cargo

1. No Discord, clique no nome do servidor (canto superior esquerdo)
2. Clique em **Configurações do Servidor**
3. No menu lateral, clique em **Cargos**
4. Clique em **Criar Cargo** (botão azul ou o `+` ao lado de “Cargos”)
5. Dê um nome ao cargo e escolha uma cor se quiser
6. Clique em **Salvar alterações**

Repita esse processo para criar o **Cargo Verificado** e o **Cargo Inicial**.

**Sugestões de nomes:**
- Cargo Verificado: `Membro`, `Verificado`, `Member`
- Cargo Inicial: `Não verificado`, `Visitante`, `Unverified`

### 👀 O cargo do bot

Quando você convida o bot para o servidor (seção 7), o Discord cria automaticamente um cargo com o nome do bot. Você pode renomeá-lo se quiser — por exemplo, para `Verifier Bot` — mas isso não é obrigatório.

O que **é obrigatório** é posicioná-lo corretamente na hierarquia, o que veremos na próxima seção.

---

<a id="9-hierarquia-de-cargos"></a>

## 📐 9. Configurando a hierarquia de cargos

A hierarquia de cargos define quem pode gerenciar quem. No Discord, **um cargo só pode gerenciar cargos que estão abaixo dele na lista**.

Como o bot precisa dar e remover cargos dos membros, o cargo do bot precisa estar **acima** de todos os cargos que ele vai mexer.

### ✅ Ordem correta (de cima para baixo)

```
⬆️ TOPO
├─ [Seus cargos de admin / dono — se existirem]
├─ Verifier Bot        ← cargo do bot, deve estar ACIMA dos cargos abaixo
├─ Membro (Verificado) ← cargo dado após verificar
├─ Visitante (Inicial) ← cargo dado ao entrar (se usar)
└─ @everyone           ← sempre fica no fundo, não pode ser movido
↓ FUNDO
```

> ⚠️ Se o cargo do bot estiver **abaixo** do Cargo Verificado, o bot vai dar erro ao tentar atribuir o cargo. Esse é o problema mais comum.

### 🔄 Como reordenar os cargos

1. Vá em **Configurações do Servidor → Cargos**
2. Você vai ver a lista de todos os cargos
3. Clique e **arraste** cada cargo para a posição correta — cargos mais altos na lista têm mais prioridade
4. Coloque o cargo do bot **acima** do Cargo Verificado e do Cargo Inicial
5. Clique em **Salvar alterações**

---

<a id="10-permissoes-dos-canais"></a>

## 🔒 10. Configurando as permissões dos canais

Esta é a parte mais importante da configuração do servidor. Você vai restringir o acesso para que:

- **Membros não verificados** só consigam ver o canal de verificação
- **Membros verificados** tenham acesso a todos os outros canais
- **Ninguém sem o cargo certo** consiga ver os canais privatizados

### 📚 10.1 Entendendo as permissões do Discord

Cada canal no Discord tem uma lista de permissões para cada cargo. As permissões funcionam assim:

- **✅ Verde (Ativado)** — o cargo pode fazer isso
- **❌ Vermelho (Negado)** — o cargo não pode fazer isso, mesmo que tenha em outro cargo
- **▪️ Cinza (Padrão/Heródado)** — segue a permissão do servidor ou da categoria

> 💡 **Permissão negada (❌) sempre vence**. Se um cargo está vermelho em “Ver Canal”, ele não consegue ver aquele canal mesmo que outro cargo dele diga que pode.

### 🚧 10.2 Restringindo o servidor inteiro

O primeiro passo é tirar a permissão de “Ver Canal” do **@everyone** nos canais que você quer proteger. O @everyone representa todos no servidor, inclusive quem acabou de entrar.

A forma mais prática é usar **Categorias** — você configura a permissão uma vez na categoria e todos os canais dentro dela herdam automaticamente.

**Criando uma categoria para os canais de membros:**
1. Clique com o botão direito em qualquer lugar na lista de canais
2. Clique em **Criar Categoria**
3. Dê um nome (ex: `MEMBROS`, `SERVIDOR`)
4. Clique com o botão direito na categoria criada
5. Clique em **Editar Categoria**
6. Clique na aba **Permissões**
7. Clique em **@everyone**
8. Encontre **Ver Canal** e clique no ❌ (vermelho) para **negar**
9. Clique em **Salvar alterações**

Agora **nenhum canal dessa categoria** é visível para quem não tiver uma permissão específica.

**Liberando acesso para o Cargo Verificado:**
1. Ainda em **Editar Categoria → Permissões**
2. Clique no `+` ao lado de “Cargos/Membros”
3. Busque e selecione o **Cargo Verificado** (ex: `Membro`)
4. Encontre **Ver Canal** e clique no ✅ (verde) para **permitir**
5. Clique em **Salvar alterações**

Agora só membros com o Cargo Verificado conseguem ver os canais dessa categoria.

Mova todos os seus canais normais (geral, off-topic, anuncios, etc.) para dentro dessa categoria.

### ✅ 10.3 Configurando o canal de verificação

O canal de verificação é especial: ele precisa ser visível para quem **ainda não foi verificado**, mas ninguém deve poder enviar mensagens lá (apenas ver o embed com o botão).

**Não coloque esse canal dentro da categoria protegida.** Deixe-o fora, numa categoria separada ou sem categoria.

1. Clique com o botão direito no canal de verificação
2. Clique em **Editar Canal**
3. Clique na aba **Permissões**

**Configurando o @everyone:**
1. Clique em **@everyone**
2. **Negar** ❌: Enviar mensagens, Enviar mensagens em threads, Adicionar reações
3. **Permitir** ✅: Ver Canal
4. Clique em **Salvar alterações**

> Isso garante que qualquer pessoa que entrar no servidor consiga ver o canal e o botão, mas não consiga enviar nada.

**Se você estiver usando o Cargo Inicial:**

O Cargo Inicial já herda o “Ver Canal” do @everyone nesse canal. Não precisa configurar mais nada para ele aqui.

**Configurando o Cargo Verificado (para que ele não veja o canal de verificação após verificar — opcional):**

Se você quiser esconder o canal de verificação de quem já foi verificado:
1. Clique no `+` e adicione o **Cargo Verificado**
2. **Negar** ❌: Ver Canal
3. Salvar

Assim, o canal some automaticamente do Discord de quem já se verificou.

### 📋 10.4 Canal de logs (opcional)

Se você for usar o canal de logs (`CANAL_LOGS_ID`), crie um canal separado e restrinja da seguinte forma:

1. Edite o canal de logs
2. Vá em **Permissões → @everyone**
3. **Negar** ❌: Ver Canal
4. Adicione o cargo de **administradores** e **permita** Ver Canal
5. Salvar

Assim apenas os admins vêem os logs, não os membros comuns.

### 💡 10.5 Resumo visual da estrutura recomendada

```
SERVIDOR
├─ 📝 VERIFICAÇÃO (sem categoria ou categoria própria)
│   └─ # verificação
│       ├─ @everyone: Ver Canal ✅  |  Enviar mensagens ❌
│       └─ Membro (Verificado): Ver Canal ❌  (some do canal após verificar)
│
├─ 🔒 MEMBROS (categoria protegida)
│   ├─ @everyone: Ver Canal ❌
│   ├─ Membro (Verificado): Ver Canal ✅
│   ├─ # geral
│   ├─ # off-topic
│   └─ # anuncios
│
└─ 📄 LOGS (visivel so pra admins)
    └─ # logs-verificacao
        ├─ @everyone: Ver Canal ❌
        └─ Admin: Ver Canal ✅
```

---

<a id="11-personalizando-o-embed"></a>

## 🎨 11. Personalizando a mensagem de verificação (opcional)

Toda a aparência do embed de verificação — título, descrição, cor e botão — fica no arquivo `cogs/verificacao.py`. Você pode mudar tudo isso editando diretamente esse arquivo, sem precisar saber Python a fundo.

### 🖥️ Abrindo o arquivo no VS Code

1. Abra o VS Code
2. Se o projeto ainda não estiver aberto: **Arquivo → Abrir Pasta** e selecione a pasta `DiscordVerifier`
3. No painel lateral esquerdo (Explorer), clique em `cogs` → `verificacao.py`

### 🐍 Instalando a extensão Python

A extensão Python destaca erros, colore o código e facilita muito a edição.

1. Pressione `Ctrl+Shift+X` para abrir o painel de extensões
2. Busque por `Python`
3. Instale a extensão **Python** da Microsoft (primeira da lista, com mais de 100 milhões de downloads)
4. Busque também por `Python Indent` e instale — corrige a indentação automática ao pressionar Enter

Após instalar, feche e reabra o VS Code. O arquivo `.py` ficará com destaque de cores.

### 🔍 Encontrando a função do embed

Com o arquivo aberto, pressione `Ctrl+F` e busque por:

```
criar_embed_verificacao
```

Você vai encontrar uma função parecida com essa:

```python
def criar_embed_verificacao() -> discord.Embed:
    return discord.Embed(
        title="🔐 Verificação",
        description=(
            "Olá! Para ter acesso ao servidor você precisa **se verificar**. "
            "O processo é rápido e leva menos de **1 minuto**. ✅\n\n"
            "🔒 Seus dados não são armazenados\n"
            "📋 Basta resolver um captcha simples\n"
            "🎉 Após verificar, você terá acesso a todos os canais\n\n"
            "Clique no botão abaixo para começar."
        ),
        color=discord.Color.green(),
    )
```

### 📝 Mudando o título

O título é o texto em negrito no topo do embed. Edite o valor de `title=`:

```python
title="🔐 Verificação",             # com emoji
title="Acesso ao servidor",          # sem emoji
title="✅ Verificação — Bem-vindo!", # texto personalizado
```

> Emojis funcionam normalmente — basta copiar e colar direto no título.

### 📄 Mudando a descrição

A descrição é o texto principal do embed. Como pode ser longa, cada trecho fica em uma linha separada entre aspas, dentro de parênteses:

```python
description=(
    "Primeira linha\n"
    "Segunda linha\n"
    "Terceira linha"
),
```

**`\n` = pular uma linha.** Para um parágrafo (linha em branco entre blocos), use `\n\n`.

Quando duas linhas de aspas ficam lado a lado **sem** `\n` no final da primeira, o Python as junta automaticamente como se fossem uma frase só:

```python
description=(
    "Esta linha e "
    "esta linha formam uma frase só."
),
```

**Formatação Markdown (mesma do Discord):**

| O que escrever | Como aparece |
|---|---|
| `**texto**` | **negrito** |
| `*texto*` | *itálico* |
| `__texto__` | sublinhado |
| `~~texto~~` | ~~tachado~~ |
| `` `texto` `` | `código inline` |
| `> texto` | citação (barra azul à esquerda) |

**Exemplo de descrição personalizada:**

```python
description=(
    "Bem-vindo! 👋\n\n"
    "Para acessar o servidor você precisa passar pela verificação.\n"
    "O processo leva menos de **1 minuto**.\n\n"
    "> Clique no botão abaixo para começar."
),
```

### 🎨 Mudando a cor da barra lateral

A cor é a barrinha colorida no lado esquerdo do embed. Edite `color=`:

```python
color=discord.Color.green(),    # verde
color=discord.Color.red(),      # vermelho
color=discord.Color.blue(),     # azul
color=discord.Color.blurple(),  # roxo-azulado (cor padrão do Discord)
color=discord.Color.gold(),     # dourado
color=discord.Color.orange(),   # laranja
color=discord.Color.purple(),   # roxo
color=discord.Color.teal(),     # azul-petróleo
```

Para uma cor personalizada em RGB:

```python
color=discord.Color.from_rgb(30, 215, 96),
```

Ou diretamente em hexadecimal:

```python
color=discord.Color(0x1ED760),
```

> Você pode usar qualquer ferramenta de color picker online para pegar o código hex da cor que quiser.

### 🔘 Mudando o botão

O botão fica numa classe chamada `BotaoVerificar`. Pressione `Ctrl+F` e busque por `verificar_btn`. Você vai encontrar:

```python
@discord.ui.button(label="✅ Verificar", style=discord.ButtonStyle.success, custom_id="verificar_btn")
```

- `label=` → texto exibido no botão (pode incluir emoji)
- `style=` → cor do botão:
  - `ButtonStyle.success` → verde
  - `ButtonStyle.primary` → azul/roxo
  - `ButtonStyle.danger` → vermelho
  - `ButtonStyle.secondary` → cinza

> ⚠️ **Nunca altere o `custom_id="verificar_btn"`**. Esse ID é usado internamente para o botão continuar funcionando após reiniciar o bot. Se você mudar esse valor, o botão vai parar de funcionar.

### 💾 Salvando e aplicando as mudanças

1. Salve o arquivo: `Ctrl+S`
2. Reinicie o bot: no terminal, pressione `Ctrl+C` para parar e rode `python main.py` novamente
3. O embed no canal de verificação será **editado automaticamente** com as novas configurações — sem precisar deletar a mensagem antiga

---

<a id="12-configurando-o-env"></a>

## ⚙️ 12. Configurando o .env

Copie o arquivo de exemplo:

- **Windows:** `copy .env.example .env`
- **Linux/Mac:** `cp .env.example .env`

Abra o `.env` no VS Code e preencha as variáveis com os IDs que você copiou nas seções anteriores:

```env
DISCORD_TOKEN=token_copiado_na_secao_6
GUILD_ID=id_do_servidor_copiado_na_secao_7
CANAL_VERIFICACAO_ID=id_do_canal_de_verificacao
CARGO_VERIFICADO_ID=id_do_cargo_verificado_criado_na_secao_8
CARGO_INICIAL_ID=id_do_cargo_inicial_criado_na_secao_8   # deixe vazio se não quiser usar
CANAL_LOGS_ID=id_do_canal_de_logs                        # deixe vazio se não quiser usar
MIN_DIAS_CONTA=7
CAPTCHA_HABILITADO=true
TENTATIVAS_CAPTCHA=3
```

---

<a id="13-sistema-de-seguranca"></a>

## 🛡️ 13. Sistema de segurança — whitelist de servidores

O bot tem um sistema de proteção: ele só funciona no servidor cujo ID estiver em `GUILD_ID`. Se alguém convidar o bot para outro servidor, ele **sai automaticamente**.

**Por que isso importa?** Sem esse sistema, qualquer pessoa poderia convidar seu bot para um servidor qualquer e usar as funcionalidades de verificação sem a sua autorização.

Se quiser desativar essa proteção, basta deixar `GUILD_ID=` vazio no `.env`.

---

<a id="14-rodando-o-bot"></a>

## 🚀 14. Rodando o bot

```bash
python main.py
```

O bot vai:
1. Entrar online e sair de qualquer servidor que não seja o `GUILD_ID`
2. Enviar (ou atualizar) o embed de verificação no canal configurado
3. Aguardar usuários clicarem no botão para verificar

Para encerrar o bot, pressione `Ctrl+C` no terminal.

---

<a id="15-hospedando-o-bot"></a>

## ☁️ 15. Hospedando o bot 24/7

Rodar o bot no seu computador pessoal significa que ele para quando você desliga a máquina. Para deixá-lo online o tempo todo, você precisa de um servidor.

### 🖥️ MJSV Host (R$5/mês) — recomendado

A MJSV é uma hospedagem brasileira que oferece planos para bots Discord e servidores de jogos com ótimo custo-benefício.

- Suporta bots Discord
- Suporta servidores de jogos
- A partir de **R$5/mês**

Para contratar, entre em contato via Discord: **ascp**

---

<a id="consideracoes-finais"></a>

## ✅ 16. Considerações finais

- O arquivo `database/verificados.db` é criado automaticamente ao rodar o bot pela primeira vez — não delete essa pasta enquanto o bot estiver em uso
- O embed de verificação é sempre editado (não duplicado) ao reiniciar o bot
- Se o embed for apagado manualmente no Discord, o bot envia um novo automaticamente

---

🤝 Tem algum projeto em mente, independente do tamanho? Me chame no Discord: **Rodopoulos**


