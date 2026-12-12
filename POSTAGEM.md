# Postagem automática no Instagram — @airfryertododia_

O computador posta sozinho **5 Reels por dia** (8h, 11h30, 14h, 18h e 21h), sempre o próximo da fila
(`out/lote01/01-...`, `02-...`, ...). Cada post leva a legenda completa com ingredientes, modo de preparo e hashtags.

## O que você precisa fazer uma única vez (≈ 20 min)

> Tokens e senhas: **você** cola no arquivo `.env`. Ele fica só no seu PC e nunca é publicado.

### 1. Ligar o Instagram a uma Página do Facebook
1. Crie uma Página no Facebook chamada **Airfryer Todo Dia** (facebook.com/pages/create).
2. Na Página: **Configurações → Contas vinculadas → Instagram → Conectar conta** → entre com @airfryertododia_.

### 2. Criar o app da Meta (não precisa de revisão da Meta, porque só você vai usar)
1. Acesse **developers.facebook.com** → *Meus apps* → **Criar app**.
2. Caso de uso: **"Gerenciar mensagens e conteúdo no Instagram"** → tipo **Empresa** → crie.
3. No painel do app, em *Configuração da API com login do Facebook*, deixe as permissões disponíveis.
4. Em **Configurações do app → Básico**, copie o **ID do app** e a **Chave secreta do app**.

### 3. Gerar o token
1. Abra o **Graph API Explorer** (developers.facebook.com/tools/explorer).
2. Escolha o seu app e clique em **Adicionar permissões**:
   `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`, `business_management`.
3. Clique em **Generate Access Token**, entre com o Facebook e autorize a Página e o Instagram.
4. Copie o token gerado.

### 4. Colar no `.env` e configurar
Crie o arquivo `.env` na pasta do projeto com:
```
FB_APP_ID=cole_o_id_do_app
FB_APP_SECRET=cole_a_chave_secreta
IG_TOKEN=cole_o_token_do_explorer
```
Depois rode (ele troca o token por um **token da Página que não expira** e acha o id do Instagram sozinho):
```
python scripts/postar.py configurar
python scripts/postar.py verificar
```

## Comandos do dia a dia
| comando | o que faz |
|---|---|
| `python scripts/postar.py status` | quantos já foram, quais são os próximos, quantos dias de conteúdo restam |
| `python scripts/postar.py simular` | mostra o próximo post e a legenda, **sem postar** |
| `python scripts/postar.py postar` | posta o próximo agora (o agendador roda isso 5x por dia) |
| `powershell -ExecutionPolicy Bypass -File scripts\agendar.ps1` | cria/atualiza o agendamento do Windows |

- Registro do que foi postado: `postagem/postados.json`. Log com os links: `postagem/log.txt`.
- Se um post falhar, ele fica no topo da fila e é tentado de novo no próximo horário (sem reenviar o vídeo se já subiu).
- O PC precisa estar ligado (ou dormindo, se a energia permitir acordar). Se estiver desligado no horário, posta quando ligar.
- O lote01 tem 50 Reels = **10 dias**. Faça o próximo lote antes de acabar (`python scripts/postar.py status`).
