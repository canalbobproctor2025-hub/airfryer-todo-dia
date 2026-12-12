# Airfryer Todo Dia — Plano do projeto

Página de Instagram de receitas para airfryer. 5 Reels por dia, todos os dias,
feitos 100% pelo Claude Code com Remotion (animação em código), cores vivas e chamativas.

## Como vai funcionar (fluxo diário)

1. **Roteiro** — Claude escreve 5 receitas (JSON: título, ingredientes, passos, temperatura, tempo, legenda, hashtags).
2. **Narração (opcional)** — Dark Planner gera a locução de cada Reel (5 de 50 áudios/dia da cota).
3. **Render** — Remotion monta o vídeo 1080x1920, 30fps, 20–40s, a partir do JSON.
4. **Hospedagem** — o MP4 vai para uma URL pública (a API do Instagram exige isso).
5. **Postagem** — script publica via Instagram Graph API nos horários do dia.

## Próximos passos

### Fase 1 — Contas (você faz, ~1h)
- [ ] Criar o Instagram **@airfryertododia** (ou variação livre) e mudar para conta **Profissional (Criador ou Empresa)**.
- [ ] Criar uma **Página do Facebook** e vincular ao Instagram (obrigatório para postar pela API).
- [ ] Criar um app em developers.facebook.com com a permissão `instagram_content_publish` e gerar o token de longa duração.
      Senhas e tokens você mesmo digita/cola num arquivo `.env` — o Claude não insere credenciais.
- [ ] Escolher onde hospedar os vídeos (sugestão: Cloudflare R2, tem plano gratuito generoso).

### Fase 2 — Máquina (Claude faz)
- [ ] Instalar Node.js LTS e criar o projeto Remotion nesta pasta.
- [ ] Definir identidade visual: paleta (ex.: laranja #FF6B00, rosa #FF2E88, amarelo #FFD400, verde-limão #7CFF00, roxo #7B2FFF), fontes grossas, logo animado.

### Fase 3 — Templates de vídeo (Claude faz, você aprova)
Ter 3–4 formatos para não ficar repetitivo:
- **Receita rápida** — gancho em 2s → ingredientes pulando na tela → passos → "180°C · 15 min" gigante → CTA "Salva pra fazer depois!".
- **Top 3 / Lista** — "3 coisas que você não sabia que dava pra fazer na airfryer".
- **Antes x Depois / Desafio** — cru → pronto com contador de tempo.
- **Dica rápida** — limpeza, erros comuns, temperatura certa.

### Fase 4 — Piloto (1 semana)
- [ ] Gerar 5 Reels, você revisa, ajustamos estilo.
- [ ] Postar manualmente os primeiros dias para validar alcance antes de automatizar.

### Fase 5 — Automação
- [ ] Script `publicar` (Graph API) + agendador do Windows (ou tarefa agendada do Claude).
- [ ] Renderizar em lote (ex.: 35 vídeos = 1 semana) para não depender do PC ligado o dia todo.
- [ ] Horários sugeridos: 8h, 11h30, 14h, 18h, 21h.

## Cuidados
- **Limite da API**: até 50 posts por 24h por conta — 5/dia está tranquilo.
- **Alcance**: Instagram pode reduzir alcance de conteúdo muito repetitivo. Variar templates, ganchos e músicas.
- **Receitas reais**: conferir temperaturas e tempos (segurança alimentar — frango e carnes bem passados).
- **Música**: usar só trilhas livres de direitos (ou sem música + narração).
- **Imagens de comida**: ilustrações vetoriais animadas no próprio Remotion, ou imagens geradas por IA (Darkvi).
- **Remotion** é gratuito para pessoa física/empresas de até 3 pessoas.
