# Airfryer Todo Dia

Instagram **@airfryertododia_**: Reels de receitas de airfryer, feitos em Remotion, cores vivas.

## Narração (Dark Planner)
- Voz: `74c1ba46-d1c8-4361-a960-f0b3341f30d7` "Alexa - Soft, Clear and Friendly" (pt-BR, jovem, social media).
- Gerar sempre por `python scripts/narrar.py receitas/<arquivo>.json` (1 áudio por vídeo, nunca de teste).
- A cota do Dark Planner (50/dia) é dividida com os outros canais do usuário.

## Modelos (campo `modelo` do JSON → composição)
| modelo | composição | cenas (= frases de `narracao`, nessa ordem) | exemplo |
|---|---|---|---|
| `receita` (padrão) | ReceitaRapida | gancho, ingredientes, 1 por passo, airfryer, final | receitas/batata-rustica.json |
| `top3` | Top3 | gancho, 1 por item (#3, #2, #1), final | receitas/top3-coisas-airfryer.json |
| `antesdepois` | AntesDepois | gancho, antes, airfryer, depois, final | receitas/asinha-frango.json |
| `dica` | Dica | gancho, 1 por erro, final | receitas/3-erros-airfryer.json |

- Cada vídeo = um JSON em `receitas/`. Números da narração por extenso ("duzentos graus").
- No modelo `dica`, cada frase de erro deve ter o formato "Erro número X: ... O certo é ..." (o cartão CERTO entra na metade da cena).
- Variar modelo e música (`musica`) ao longo do dia. Conferir temperaturas/tempos (frango sempre bem passado).
- Código: `src/cenas.tsx` (cenas compartilhadas), `src/cenas2.tsx` (cenas dos modelos 2–4), `src/modelos.tsx`, `src/duracoes.ts`.
- `narrar.py` grava `public/audio/<nome>.mp3` e preenche `audio` e `duracoes` (frames por cena) no JSON.

## Lote (vários Reels com 1 único áudio do Dark Planner) — forma padrão de produzir
1. Roteiros em `receitas/<lote>/_fonte/{receita,top3,antesdepois,dica}.json` (`{"modelo": ..., "videos": [{ "nome": ..., ... }]}`).
2. `python scripts/lote.py montar <lote>` → valida e cria `receitas/<lote>/NN-nome.json` (modelos intercalados, músicas em rodízio).
3. `python scripts/lote.py gerar <lote>` → 1 áudio só (pausa de 3s entre Reels). Nunca rodar `montar` de novo depois de gerar.
4. `python scripts/lote.py cortar <lote>` → corta nos silêncios conferindo pelo SRT; aborta se algo não bater. Salva `lote/<lote>/cortes.json`.
5. `python scripts/lote.py render <lote>` → `out/<lote>/NN-nome.mp4` (pula os já renderizados).
- lote01 (2026-12-10): 50 Reels, 25 receitas + 9 top3 + 8 antes/depois + 8 dicas, 27,9 min de áudio, conferido 50/50.
- lote02 (2026-12-17): 50 Reels, 16 receitas + 15 top3 + 13 dicas + 6 antes/depois, 30 min de áudio. Mais top3/dica porque
  no perfil esses tiveram bem mais visualizações que receita simples. Sem produto à venda (o usuário vai definir depois).
- Para o próximo lote, não repetir receitas/temas do lote01 nem do lote02 (ver nomes em `receitas/lote01/` e `receitas/lote02/`);
  antes de `gerar`, rodar `python scripts/conferir_lote.py <lote>` (tamanho dos textos e nomes repetidos).
- `montar` e `legendas.py` vêm antes de `gerar`; depois do `render`, conferir volume (-14 LUFS) e amostras de quadros.

## Postagem (ver POSTAGEM.md)
- `scripts/postar.py` (status | configurar | verificar | simular | postar). Fila = `out/lote*/NN-*.mp4` em ordem; registro em `postagem/postados.json`.
- Modo padrão `facebook`: Graph API v27.0, upload resumable direto do PC (rupload.facebook.com), precisa Página do FB ligada ao IG.
- O rupload recusa arquivos grandes ou enviados como fluxo ("ProcessingFailedError"): postar.py envia bytes e recomprime >25 MB para ≈4,5 Mbps em `postagem/envio/`; render.py já sai nesse bitrate.
- Legendas: `python scripts/legendas.py receitas/<lote>` (campo `legenda`; rodar depois de `montar`, antes de postar).
- App Meta: "Airfryer Todo Dia Publicador" (id 1667018381777844). Postagem ativa desde 2026-12-10 (token de Página que não expira no .env).
- **Postagem roda na NUVEM** (desde 2026-12-12): repo **público** (desde 2026-12-14, minutos grátis)
  canalbobproctor2025-hub/airfryer-todo-dia. O **relógio** `.github/workflows/relogio.yml` + `scripts/relogio.py` fica
  acordado e posta na hora exata 8h/11h30/14h/18h/21h (Brasília), se religa a cada ~5h30 e um cron de hora em hora o
  religa se parar (o cron do GitHub sozinho atrasava horas/pulava). `agendado` recupera horários perdidos no dia
  (≥50 min entre posts). `postar.yml` agora é só manual. Segredos IG_TOKEN e IG_USER_ID (nunca commitar segredo: repo público).
  Vídeos finais (com capa) ficam no Release `<lote>`; a fila da nuvem é `postagem/nuvem.json`; o registro
  (`postados.json`, `log.txt`) é commitado pelo robô → rode `git pull` antes de `postar.py status`.
- Lote novo: depois do `render`, rodar `python scripts/postar.py nuvem` (gera capas, sobe no Release, atualiza nuvem.json),
  depois `git add -A && git commit && git push`. Teste sem postar: `gh workflow run postar.yml -f acao=simular`.
- Capas: composição `Capa` (src/Capa.tsx), entram como cartão final de 0,6 s + `thumb_offset`.
- O agendador do Windows "Airfryer Todo Dia - Postagem" está DESABILITADO (não reativar, senão posta em dobro).
- Tokens só no `.env` (o usuário cola). Nunca imprimir nem pedir o token no chat.

## Render
- `python scripts/render.py receitas/<nome>.json` → `out/<nome>.mp4` (já normaliza o volume a -14 LUFS).
- Música: `public/musica/trilha-NN.mp3`, compostas por `python scripts/musica.py <semente> [bpm]`
  (originais, sem direitos de terceiros). Escolher pelo campo `musica` da receita; variar entre vídeos.
