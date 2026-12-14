"""Posta automaticamente o próximo Reel da fila no Instagram (@airfryertododia_).

Uso:
  python scripts/postar.py status            # mostra a fila: postados, próximos, quantos dias de conteúdo restam
  python scripts/postar.py configurar        # 1ª vez: transforma o token do Explorer em token da Página e acha o IG_USER_ID
  python scripts/postar.py verificar         # testa o token e a conta (não posta nada)
  python scripts/postar.py simular           # mostra o que seria postado agora (não posta nada)
  python scripts/postar.py postar            # posta o próximo Reel da fila (é isso que o agendador roda)
  python scripts/postar.py capas             # gera capa + arquivo de envio de toda a fila (adianta o trabalho)

Configuração em .env (na raiz do projeto, nunca vai para o git):
  IG_MODO=facebook          # facebook (padrão): envia o vídeo direto do PC (precisa Página do FB ligada ao IG)
                            # instagram: login do Instagram, exige os vídeos num link público (IG_URL_BASE)
  IG_USER_ID=1784...        # id da conta profissional do Instagram
  IG_TOKEN=EAAG...          # token de acesso (você cola aqui; o script nunca mostra ele)
  IG_URL_BASE=https://...   # só no modo instagram: endereço público onde está a pasta out/

Fila: todos os out/<lote>/NN-nome.mp4 em ordem (lote, depois número). Registro: postagem/postados.json.

Nuvem (GitHub Actions, .github/workflows/postar.yml): com IG_NUVEM=1 a fila vem de postagem/nuvem.json e cada
vídeo (já com capa e comprimido) é baixado do Release <lote> do repositório. Para mandar a fila para a nuvem:
  python scripts/postar.py nuvem             # prepara capas, sobe os vídeos no Release e atualiza nuvem.json
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
VERSAO = "v27.0"
PASTA = RAIZ / "postagem"
REGISTRO = PASTA / "postados.json"
LOG = PASTA / "log.txt"
TIMEOUT = 60
# O upload direto (rupload) recusa arquivos grandes com "ProcessingFailedError" (42 MB falhou, 19 MB passou).
# Acima deste tamanho, o vídeo é recomprimido (≈4,5 Mbps, yuv420p) em postagem/envio/ antes de subir.
LIMITE_UPLOAD = 25 * 1024 * 1024
NUVEM = os.environ.get("IG_NUVEM") == "1"
MANIFESTO = PASTA / "nuvem.json"  # {chave: {"thumb_ms": ...}} dos vídeos já enviados ao Release


# ------------------------------------------------------------------ utilidades
def limpar_segredo(k, v):
    """Segredos colados no GitHub às vezes vêm com espaços, quebras de linha ou 'IG_TOKEN=' junto."""
    import re
    padrao = {"IG_TOKEN": r"EA[A-Za-z0-9]{40,}", "IG_USER_ID": r"\d{5,}"}.get(k)
    m = re.search(padrao, v) if padrao else None
    return m.group(0) if m else v.strip()


def ler_env():
    env = {}
    arq = RAIZ / ".env"
    if arq.exists():
        for linha in arq.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha:
                k, v = linha.split("=", 1)
                env[k.strip()] = v.strip()
    for k in ("IG_MODO", "IG_USER_ID", "IG_TOKEN"):  # na nuvem vêm dos segredos do GitHub
        if os.environ.get(k, "").strip() and not env.get(k):
            env[k] = limpar_segredo(k, os.environ[k])
    return env


def log(msg):
    PASTA.mkdir(exist_ok=True)
    linha = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(linha)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(linha + "\n")


def ler_registro():
    return json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}


def salvar_registro(reg):
    PASTA.mkdir(exist_ok=True)
    tmp = REGISTRO.with_suffix(".tmp")
    tmp.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(REGISTRO)


def fila():
    """[(chave, mp4, json)] de todos os Reels prontos, na ordem de postagem"""
    itens = []
    if NUVEM:
        man = json.loads(MANIFESTO.read_text(encoding="utf-8")) if MANIFESTO.exists() else {}
        for chave in sorted(man):
            lote, nome = chave.split("/")
            itens.append((chave, PASTA / "envio" / lote / f"{nome}.mp4", RAIZ / "receitas" / lote / f"{nome}.json"))
        return itens
    for mp4 in sorted((RAIZ / "out").glob("lote*/[0-9][0-9]-*.mp4")):
        lote = mp4.parent.name
        js = RAIZ / "receitas" / lote / f"{mp4.stem}.json"
        if js.exists():
            itens.append((f"{lote}/{mp4.stem}", mp4, js))
    return itens


def pendentes(reg):
    return [i for i in fila() if reg.get(i[0], {}).get("status") != "publicado"]


SEM_JANELA = getattr(subprocess, "CREATE_NO_WINDOW", 0)
CAPA_S = 0.6  # duração do cartão de capa no fim do vídeo


def capa_de(js):
    """PNG da capa do Reel (composição Capa do Remotion), em postagem/capas/<lote>/<nome>.png.
    Gera se não existir ou se o roteiro mudou."""
    png = PASTA / "capas" / js.parent.name / f"{js.stem}.png"
    if png.exists() and png.stat().st_mtime >= js.stat().st_mtime:
        return png
    png.parent.mkdir(parents=True, exist_ok=True)
    v = json.loads(js.read_text(encoding="utf-8"))
    for k in ("narracao", "legenda", "audio", "duracoes"):
        v.pop(k, None)
    v["numero"] = int(js.stem[:2]) if js.stem[:2].isdigit() else 0
    props = png.with_suffix(".props.json")
    props.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
    npx = "npx.cmd" if sys.platform == "win32" else "npx"
    try:
        subprocess.run([npx, "remotion", "still", "src/index.ts", "Capa", str(png), f"--props={props}"],
                       cwd=RAIZ, check=True, capture_output=True, creationflags=SEM_JANELA)
    finally:
        props.unlink(missing_ok=True)
    return png


def duracao(mp4):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True, check=True, creationflags=SEM_JANELA)
    return float(r.stdout.strip())


def preparar_envio(mp4, js):
    """Arquivo pronto para o upload + thumb_offset (ms).
    Junta a capa como cartão final de 0,6 s (o Instagram usa esse quadro como capa) e recomprime a ≈4,5 Mbps,
    porque o rupload recusa arquivos grandes. Fica em postagem/envio/<lote>/."""
    if NUVEM:  # já vem pronto do Release do GitHub
        lote, nome = mp4.parent.name, mp4.stem
        if not mp4.exists():
            mp4.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["gh", "release", "download", lote, "-p", mp4.name, "-D", str(mp4.parent), "--clobber"],
                           cwd=RAIZ, check=True)
        man = json.loads(MANIFESTO.read_text(encoding="utf-8"))
        return mp4, man[f"{lote}/{nome}"]["thumb_ms"]
    capa = capa_de(js)
    dur = duracao(mp4)
    thumb_ms = int((dur + CAPA_S / 2) * 1000)
    destino = PASTA / "envio" / mp4.parent.name / mp4.name
    marca = destino.with_suffix(".capa")  # indica que este arquivo já tem a capa no fim
    if (destino.exists() and marca.exists() and destino.stat().st_size <= LIMITE_UPLOAD
            and destino.stat().st_mtime >= max(mp4.stat().st_mtime, capa.stat().st_mtime)):
        return destino, thumb_ms
    destino.parent.mkdir(parents=True, exist_ok=True)
    tmp = destino.with_suffix(".tmp.mp4")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(mp4),
         "-loop", "1", "-framerate", "30", "-t", str(CAPA_S), "-i", str(capa),
         "-f", "lavfi", "-t", str(CAPA_S), "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex",
         "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];"
         "[1:v]scale=1080:1920,setsar=1,format=yuv420p[v1];"
         "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];"
         "[v0][a0][v1][2:a]concat=n=2:v=1:a=1[v][a]",
         "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "4500k", "-bufsize", "9000k",
         "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", str(tmp)],
        check=True, creationflags=SEM_JANELA,
    )
    if tmp.stat().st_size > LIMITE_UPLOAD:
        tmp.unlink()
        raise RuntimeError(f"mesmo recomprimido o vídeo passou de {LIMITE_UPLOAD // 2**20} MB")
    tmp.replace(destino)
    marca.write_text("ok", encoding="utf-8")
    return destino, thumb_ms


def erro_api(r):
    try:
        e = r.json().get("error", {})
        return f"HTTP {r.status_code}: {e.get('message')} (code {e.get('code')}, subcode {e.get('error_subcode')})"
    except Exception:
        return f"HTTP {r.status_code}: {r.text[:300]}"


class Api:
    def __init__(self, env):
        self.modo = env.get("IG_MODO", "facebook").lower()
        self.ig = env.get("IG_USER_ID", "")
        self.token = env.get("IG_TOKEN", "")
        self.url_base = env.get("IG_URL_BASE", "").rstrip("/")
        if not self.ig or not self.token:
            raise RuntimeError("Falta IG_USER_ID e/ou IG_TOKEN no arquivo .env (veja POSTAGEM.md).")
        host = "graph.facebook.com" if self.modo == "facebook" else "graph.instagram.com"
        self.base = f"https://{host}/{VERSAO}"

    def _auth(self):
        return {"Authorization": f"Bearer {self.token}"}

    def get(self, caminho, **params):
        r = requests.get(f"{self.base}/{caminho}", params=params, headers=self._auth(), timeout=TIMEOUT)
        if not r.ok:
            raise RuntimeError(erro_api(r))
        return r.json()

    def post(self, caminho, **dados):
        r = requests.post(f"{self.base}/{caminho}", data=dados, headers=self._auth(), timeout=TIMEOUT)
        if not r.ok:
            raise RuntimeError(erro_api(r))
        return r.json()

    # --- etapas da publicação
    def criar_container(self, mp4, legenda, js):
        if self.modo == "facebook":
            mp4, thumb_ms = preparar_envio(mp4, js)
            resp = self.post(f"{self.ig}/media", media_type="REELS", upload_type="resumable",
                             caption=legenda, share_to_feed="true", thumb_offset=str(thumb_ms))
            # bytes já lidos (com o arquivo aberto como fluxo o rupload respondia ProcessingFailedError)
            conteudo = mp4.read_bytes()
            r = requests.post(resp["uri"], data=conteudo, timeout=600, headers={
                "Authorization": f"OAuth {self.token}", "offset": "0", "file_size": str(len(conteudo))})
            if not r.ok:
                raise RuntimeError("upload do vídeo falhou: " + erro_api(r))
            return resp["id"]
        if not self.url_base:
            raise RuntimeError("modo instagram precisa de IG_URL_BASE (link público da pasta out/)")
        url = f"{self.url_base}/{mp4.parent.name}/{mp4.name}"
        return self.post(f"{self.ig}/media", media_type="REELS", video_url=url, caption=legenda, share_to_feed="true")["id"]

    def esperar(self, container, limite_s=900):
        inicio = time.time()
        while time.time() - inicio < limite_s:
            st = self.get(container, fields="status_code,status")
            codigo = st.get("status_code")
            if codigo == "FINISHED":
                return
            if codigo in ("ERROR", "EXPIRED"):
                raise RuntimeError(f"o Instagram recusou o vídeo: {st.get('status')}")
            time.sleep(20)
        raise RuntimeError("o Instagram demorou demais para processar o vídeo")

    def publicar(self, container):
        return self.post(f"{self.ig}/media_publish", creation_id=container)["id"]

    def link(self, media_id):
        try:
            return self.get(media_id, fields="permalink").get("permalink", "")
        except RuntimeError:
            return ""

    def cota(self):
        d = self.get(f"{self.ig}/content_publishing_limit", fields="quota_usage,config")["data"][0]
        return d.get("quota_usage", 0), d.get("config", {}).get("quota_total", 50)


# ------------------------------------------------------------------ comandos
def status():
    reg = ler_registro()
    todos, pend = fila(), pendentes(reg)
    print(f"Reels prontos: {len(todos)} | publicados: {len(todos) - len(pend)} | na fila: {len(pend)} "
          f"(≈ {len(pend) / 5:.0f} dias a 5 por dia)")
    for chave, _, _ in pend[:5]:
        extra = reg.get(chave, {}).get("status")
        print(f"  próximo: {chave}" + (f"  [{extra}]" if extra else ""))
    falhas = [k for k, v in reg.items() if v.get("status") == "falhou"]
    if falhas:
        print(f"Com falha (serão tentados de novo): {', '.join(falhas)}")


def gravar_env(novos):
    arq = RAIZ / ".env"
    linhas = arq.read_text(encoding="utf-8").splitlines() if arq.exists() else []
    feitos = set()
    for i, l in enumerate(linhas):
        k = l.split("=", 1)[0].strip()
        if k in novos:
            linhas[i] = f"{k}={novos[k]}"
            feitos.add(k)
    linhas += [f"{k}={v}" for k, v in novos.items() if k not in feitos]
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def configurar():
    """Modo facebook: troca o token do usuário (Graph API Explorer) por um token da Página que não expira
    e descobre sozinho o IG_USER_ID. Nunca imprime tokens."""
    env = ler_env()
    token = env.get("IG_TOKEN")
    if not token:
        sys.exit("Cole o token do Graph API Explorer em .env como IG_TOKEN=... e rode de novo.")
    base = f"https://graph.facebook.com/{VERSAO}"
    if env.get("FB_APP_ID") and env.get("FB_APP_SECRET"):
        r = requests.get(f"{base}/oauth/access_token", timeout=TIMEOUT, params={
            "grant_type": "fb_exchange_token", "client_id": env["FB_APP_ID"],
            "client_secret": env["FB_APP_SECRET"], "fb_exchange_token": token})
        if not r.ok:
            sys.exit("Não consegui gerar o token de longa duração: " + erro_api(r))
        token = r.json()["access_token"]
        print("Token de usuário de longa duração gerado.")
    else:
        print("Aviso: sem FB_APP_ID/FB_APP_SECRET no .env o token da Página pode expirar em ~1 hora.")
    r = requests.get(f"{base}/me/accounts", timeout=TIMEOUT, headers={"Authorization": f"Bearer {token}"},
                     params={"fields": "name,access_token,instagram_business_account{username}"})
    if not r.ok:
        sys.exit("Não consegui listar as Páginas: " + erro_api(r))
    paginas = [p for p in r.json().get("data", []) if p.get("instagram_business_account")]
    if not paginas:
        sys.exit("Nenhuma Página do Facebook com Instagram profissional ligado foi encontrada para este token.")
    alvo = next((p for p in paginas if p["instagram_business_account"].get("username") == "airfryertododia_"), paginas[0])
    gravar_env({"IG_MODO": "facebook", "IG_USER_ID": alvo["instagram_business_account"]["id"], "IG_TOKEN": alvo["access_token"]})
    print(f"Configurado: Página '{alvo['name']}' → @{alvo['instagram_business_account'].get('username')}. "
          "Token da Página salvo no .env. Agora rode: python scripts/postar.py verificar")


def verificar():
    api = Api(ler_env())
    conta = api.get(api.ig, fields="username,name,followers_count,media_count")
    usado, total = api.cota()
    print(f"Conta OK: @{conta.get('username')} | seguidores {conta.get('followers_count')} | posts {conta.get('media_count')}")
    print(f"Token com {len(api.token)} caracteres")
    print(f"Modo: {api.modo} | cota de publicação nas últimas 24h: {usado}/{total}")


def capas():
    """Prepara capa + arquivo de envio de todos os Reels ainda não publicados (o agendador fica rápido)."""
    pend = pendentes(ler_registro())
    for i, (chave, mp4, js) in enumerate(pend, 1):
        arq, thumb = preparar_envio(mp4, js)
        print(f"[{i}/{len(pend)}] {chave}: {arq.stat().st_size / 1e6:.1f} MB, capa em {thumb / 1000:.1f}s")


def nuvem():
    """Prepara capa + vídeo final de toda a fila local, sobe no Release <lote> do GitHub e atualiza nuvem.json."""
    man = json.loads(MANIFESTO.read_text(encoding="utf-8")) if MANIFESTO.exists() else {}
    pend = pendentes(ler_registro())
    lotes = sorted({c.split("/")[0] for c, _, _ in pend})
    for lote in lotes:
        if subprocess.run(["gh", "release", "view", lote], cwd=RAIZ, capture_output=True).returncode != 0:
            subprocess.run(["gh", "release", "create", lote, "--title", f"Vídeos do {lote}",
                            "--notes", "Reels prontos para postar (com capa). Usados pelo postar.yml."],
                           cwd=RAIZ, check=True)
    for i, (chave, mp4, js) in enumerate(pend, 1):
        arq, thumb = preparar_envio(mp4, js)
        if chave not in man:
            subprocess.run(["gh", "release", "upload", chave.split("/")[0], str(arq), "--clobber"], cwd=RAIZ, check=True)
            man[chave] = {"thumb_ms": thumb}
            MANIFESTO.write_text(json.dumps(man, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
        print(f"[{i}/{len(pend)}] {chave} na nuvem")
    print("Pronto. Agora faça commit e push de postagem/nuvem.json e dos roteiros (receitas/).")


def simular():
    pend = pendentes(ler_registro())
    if not pend:
        print("Fila vazia.")
        return
    chave, mp4, js = pend[0]
    v = json.loads(js.read_text(encoding="utf-8"))
    if NUVEM:
        mp4, _ = preparar_envio(mp4, js)  # baixa do Release (confere que o vídeo está lá)
    print(f"Postaria agora: {chave}  ({mp4.stat().st_size / 1e6:.1f} MB)\n--- legenda ---\n{v.get('legenda', '(SEM LEGENDA)')}")


HORARIOS = ["08:00", "11:30", "14:00", "18:00", "21:00"]  # horário de Brasília (TZ do workflow)


def agendado():
    """Chamado pelos disparos agendados. O GitHub atrasa ou pula disparos, então o robô recupera:
    posta se hoje saíram menos posts do que horários já passados, com no mínimo 50 min entre posts."""
    agora = datetime.now()
    hoje = agora.strftime("%Y-%m-%d")
    devidos = sum(1 for h in HORARIOS if agora.strftime("%H:%M") >= h)
    datas = sorted(v["publicado_em"] for v in ler_registro().values() if v.get("publicado_em"))
    feitos = sum(1 for d in datas if d.startswith(hoje))
    if feitos >= devidos:
        return print(f"Em dia: {feitos} post(s) hoje para {devidos} horário(s) já passados.")
    if datas and (agora - datetime.fromisoformat(datas[-1])).total_seconds() < 50 * 60:
        return print("Último post há menos de 50 min: espero o próximo disparo.")
    print(f"Atrasado: {feitos} post(s) hoje para {devidos} horário(s). Postando.")
    postar()


def postar():
    reg = ler_registro()
    pend = pendentes(reg)
    if not pend:
        log("Fila vazia: nada para postar. Gere um novo lote.")
        return
    chave, mp4, js = pend[0]
    v = json.loads(js.read_text(encoding="utf-8"))
    if not v.get("legenda"):
        log(f"{chave}: sem legenda, rode scripts/legendas.py antes. Nada postado.")
        sys.exit(1)
    try:
        api = Api(ler_env())
    except RuntimeError as e:
        log(f"Não postei {chave}: {e}")
        sys.exit(1)
    item = reg.get(chave, {})
    try:
        usado, total = api.cota()
        if usado >= total:
            log(f"Cota do Instagram cheia ({usado}/{total}); tento no próximo horário.")
            return
        container = item.get("container")
        # um container criado há menos de 20h ainda pode ser publicado (expira em 24h): evita reenviar
        if not container or time.time() - item.get("container_em", 0) > 20 * 3600:
            log(f"{chave}: enviando vídeo...")
            container = api.criar_container(mp4, v["legenda"], js)
            item.update(status="enviado", container=container, container_em=time.time())
            reg[chave] = item
            salvar_registro(reg)
        api.esperar(container)
        media_id = api.publicar(container)
        item.update(status="publicado", media_id=media_id, link=api.link(media_id),
                    publicado_em=datetime.now().isoformat(timespec="seconds"))
        item.pop("erro", None)
        reg[chave] = item
        salvar_registro(reg)
        log(f"{chave}: PUBLICADO {item['link']}")
    except Exception as e:  # noqa: BLE001
        item.update(status="falhou", erro=str(e)[:500], tentativas=item.get("tentativas", 0) + 1)
        reg[chave] = item
        salvar_registro(reg)
        log(f"{chave}: FALHOU ({e}). Fica no topo da fila para o próximo horário.")
        sys.exit(1)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    try:
        {"status": status, "configurar": configurar, "verificar": verificar, "simular": simular, "postar": postar, "capas": capas, "nuvem": nuvem, "agendado": agendado}[cmd]()
    except RuntimeError as e:
        sys.exit(str(e))
