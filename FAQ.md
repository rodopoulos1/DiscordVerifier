# ❓ FAQ — Perguntas frequentes e solução de problemas

---

## 📋 Índice

- [⚠️ Erros no console e reconexões automáticas](#erros-console)
- [🐍 Python / pip](#python-pip)
- [❌ Bot não conecta](#bot-nao-conecta)
- [💭 Bot conecta mas não envia o embed](#sem-embed)
- [🚶 Bot entrou no servidor e saiu imediatamente](#saiu-imediatamente)
- [🔘 Botão Verificar não faz nada](#botao-inativo)
- [🔒 Bot não consegue dar o cargo](#sem-permissao-cargo)
- [🧩 Captcha não aparece](#sem-captcha)
- [⏰ Recebi "Sessão expirada"](#sessao-expirada)
- [💻 Bot para quando fecho o terminal](#bot-para)

---

<a id="erros-console"></a>

## ⚠️ Erros no console e reconexões automáticas

### ❓ Vejo vários avisos no console, devo me preocupar?

Não necessariamente. O discord.py exibe avisos e mensagens de reconexão com frequência — isso é completamente normal.

### 🔄 O bot cai e se reconecta várias vezes por hora — é normal?

Sim. O Discord fecha conexões periodicamente e o discord.py se reconecta automaticamente. O embed de verificação **não é perdido** — quando o bot volta, ele edita a mesma mensagem no canal.

### ⚠️ Quando devo me preocupar de verdade?

Se o bot **parar de vez** e não se reconectar mais:
- Token invalidado (vazou ou você gerou um novo sem atualizar o `.env`)
- Servidor de hospedagem sem conexão com a internet
- Atualização quebrada no discord.py — rode `pip install --upgrade discord.py`

---

<a id="python-pip"></a>

## 🐍 Python / pip

### ❌ "python não é reconhecido como um comando interno"

Você instalou o Python mas esqueceu de marcar **“Add Python to PATH”** durante a instalação. Opções:

- **Opção 1 (mais fácil):** Desinstale o Python pelo Painel de Controle e reinstale marcando essa opção.
- **Opção 2:** Tente o comando `py` no lugar de `python`:
  ```bash
  py --version
  py -m pip install -r requirements.txt
  ```

### ❌ "pip não é reconhecido como um comando interno"

Mesma causa: Python não está no PATH. Use `py -m pip` no lugar de `pip`:
```bash
py -m pip install -r requirements.txt
```

### ❌ "ModuleNotFoundError: No module named 'discord'"

As dependências não foram instaladas. Rode dentro da pasta do projeto:
```bash
pip install -r requirements.txt
```

### ❌ "ModuleNotFoundError: No module named 'dotenv'"

Mesma solução — instale as dependências. O pacote correto é `python-dotenv`, não `dotenv`:
```bash
pip install python-dotenv
```

---

<a id="bot-nao-conecta"></a>

## ❌ Bot não conecta

### 🔑 "discord.errors.LoginFailure: Improper token has been passed"

O token no `.env` está errado. Causas comuns:
- Copiou o token errado (pegou o Client Secret em vez do Bot Token)
- Tem espaço antes ou depois do token
- O token foi invalidado (você clicou em "Reset Token" depois de copiar)

Para gerar um novo token: acesse o [Portal de Desenvolvedores](https://discord.com/developers/applications) → sua aplicação → **Bot** → **Reset Token**.

### 🔌 O bot não aparece online no servidor

Verifique:
1. O token no `.env` está correto
2. O bot foi convidado para o servidor (seção 7 do TUTORIAL.md)
3. Não há erro sendo exibido no terminal ao rodar `python main.py`

---

<a id="sem-embed"></a>

## 💭 Bot conecta mas não envia o embed

### 💭 Nada acontece no canal após rodar o bot

Verifique o `CANAL_VERIFICACAO_ID` no `.env`:
- O valor precisa ser **apenas números**, sem espaços ou aspas: `CANAL_VERIFICACAO_ID=1234567890123456789`
- Para pegar o ID correto: no Discord, ative o Modo de Desenvolvedor em **Configurações → Avançado**, depois clique com o botão direito no canal e escolha **Copiar ID do canal**

### 🔒 "discord.errors.Forbidden" no terminal

O bot não tem permissão para enviar mensagens no canal. Verifique:
- O bot foi convidado com as permissões **Enviar Mensagens**, **Incorporar Links** e **Anexar Arquivos** no canal
- O canal não tem restrições que bloqueiem o bot

---

<a id="saiu-imediatamente"></a>

## 🚶 Bot entrou no servidor e saiu imediatamente

Você preencheu `GUILD_ID` com o ID de um servidor diferente do que o bot está sendo adicionado, ou preencheu errado.

> Isso também pode acontecer ao **reiniciar o bot**: se ele já estava em um servidor não autorizado antes de `GUILD_ID` ser configurado, ele vai sair assim que subir.

Verifique:
- O `GUILD_ID` é o ID do **servidor** (guild), não do canal ou do cargo
- Para pegar: clique com o botão direito no **ícone do servidor** no Discord → **Copiar ID do servidor**
- Confirme que o valor no `.env` é exatamente esse número

Se não quiser usar a whitelist por enquanto, deixe `GUILD_ID=` vazio.

---

<a id="botao-inativo"></a>

## 🔘 Botão Verificar não faz nada

Se o bot foi reiniciado e o botão parou de funcionar, aguarde o bot carregar completamente — ele registra a view persistente no `on_ready`. O botão deve voltar a funcionar alguns segundos após o bot ficar online.

Se o problema persistir após o bot estar online, verifique os logs no terminal.

---

<a id="sem-permissao-cargo"></a>

## 🔒 Bot não consegue dar o cargo

O cargo do bot na hierarquia do servidor precisa estar **acima** de todos os cargos que ele gerencia. Acesse: **Configurações do Servidor → Cargos** e arraste o cargo do bot para cima dos cargos `CARGO_VERIFICADO_ID` e `CARGO_INICIAL_ID`.

---

<a id="sem-captcha"></a>

## 🧩 Captcha não aparece

Verifique se as fontes estão presentes na pasta `fontes/`. O bot funciona sem elas (usa fonte padrão), mas a imagem fica menos legível. Certifique-se também de que o Pillow foi instalado corretamente:
```bash
pip install Pillow
```

---

<a id="sessao-expirada"></a>

## ⏰ Recebi "Sessão expirada"

O captcha expira em 60 segundos sem resposta. Clique no botão **Verificar** novamente para iniciar uma nova sessão.

---

<a id="bot-para"></a>

## 💻 Bot para quando fecho o terminal

Isso é esperado — o processo encerra junto com o terminal. Para manter o bot rodando continuamente, você precisa de um servidor. Consulte a [seção 11 do TUTORIAL.md](TUTORIAL.md#11-hospedando-o-bot) para opções de hospedagem.

---

🤝 Tem algum projeto em mente, independente do tamanho? Me chame no Discord: **Rodopoulos**
