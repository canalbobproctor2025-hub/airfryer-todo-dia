import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { SEGURA, useEntrada } from "./cenas";
import { Confete, Faixa, Sunburst, TextoPop } from "./componentes";
import { C, fonteTexto, fonteTitulo } from "./tema";
import { Erro, ItemTop } from "./tipos";

const caixaBranca: React.CSSProperties = {
  background: C.branco,
  border: `8px solid ${C.escuro}`,
  borderRadius: 40,
  boxShadow: `0 16px 0 ${C.escuro}`,
  padding: "30px 40px",
  fontFamily: fonteTexto,
  fontWeight: 900,
  fontSize: 60,
  lineHeight: 1.15,
  color: C.escuro,
  textAlign: "center",
};

const pilula: React.CSSProperties = {
  background: C.escuro,
  color: C.amarelo,
  fontFamily: fonteTitulo,
  fontSize: 60,
  padding: "12px 36px",
  borderRadius: 60,
  border: `5px solid ${C.branco}`,
  alignSelf: "center",
  whiteSpace: "nowrap",
};

// ---------------------------------------------------------------- TOP 3: posição do ranking
const CORES_RANK: Record<number, [string, string, string]> = {
  3: [C.ciano, "#5CE5FF", C.roxo],
  2: [C.rosa, "#FF5CA3", C.amarelo],
  1: [C.amarelo, C.laranja, C.rosa],
};

export const CenaRanking: React.FC<{ item: ItemTop; posicao: number }> = ({ item, posicao }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const [c1, c2, destaque] = CORES_RANK[posicao] ?? CORES_RANK[3];
  const sBadge = spring({ frame, fps, config: { damping: 9, stiffness: 180 } });
  const sEmoji = spring({ frame: frame - 8, fps, config: { damping: 7 } });
  const sInfo = spring({ frame: frame - 22, fps, config: { damping: 13 } });
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={c1} cor2={c2} velocidade={posicao % 2 ? 1 : -1} />
      {posicao === 1 && <Confete emojis={["👑", "⭐", "✨"]} seed="rank1" qtd={12} />}
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 30 }}>
        <div
          style={{
            fontFamily: fonteTitulo,
            fontSize: 190,
            lineHeight: 1,
            color: destaque,
            WebkitTextStroke: `12px ${C.escuro}`,
            paintOrder: "stroke fill",
            textShadow: `0 16px 0 ${C.escuro}`,
            transform: `scale(${interpolate(sBadge, [0, 1], [3, 1])}) rotate(${interpolate(sBadge, [0, 1], [-30, -6])}deg)`,
            opacity: Math.min(1, sBadge * 3),
          }}
        >
          {posicao === 1 ? "👑 #1" : `#${posicao}`}
        </div>
        <div
          style={{
            fontSize: 250,
            lineHeight: 1.1,
            transform: `scale(${sEmoji}) translateY(${Math.abs(Math.sin(frame / 7)) * -24}px)`,
            filter: "drop-shadow(0 18px 0 rgba(26,11,46,0.55))",
          }}
        >
          {item.emoji}
        </div>
        <TextoPop texto={item.nome.toUpperCase()} tamanho={104} atraso={14} porPalavra={3} />
        <div style={{ ...pilula, transform: `scale(${sInfo})` }}>
          🌡️ {item.temperatura}°C · ⏱️ {item.minutos} min
        </div>
        <div style={{ ...caixaBranca, fontSize: 52, transform: `translateY(${interpolate(sInfo, [0, 1], [700, 0])}px) rotate(1.5deg)` }}>
          {item.detalhe}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- ANTES
export const CenaAntes: React.FC<{ emoji: string; texto: string }> = ({ emoji, texto }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const sEmoji = spring({ frame: frame - 4, fps, config: { damping: 12 } });
  const sCarimbo = spring({ frame: frame - 22, fps, config: { damping: 8, stiffness: 200 } });
  const sCaixa = spring({ frame: frame - 14, fps, config: { damping: 13 } });
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.ciano} cor2="#7AEBFF" velocidade={-0.5} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 40 }}>
        <Faixa texto="ANTES" cor={C.roxo} tamanho={96} />
        <div style={{ position: "relative" }}>
          <div
            style={{
              fontSize: 380,
              lineHeight: 1.1,
              filter: "grayscale(0.65) brightness(1.2) saturate(0.6)",
              transform: `scale(${sEmoji}) rotate(${Math.sin(frame / 12) * 4}deg)`,
            }}
          >
            {emoji}
          </div>
          <div
            style={{
              position: "absolute",
              right: -60,
              top: 40,
              fontFamily: fonteTitulo,
              fontSize: 110,
              color: C.vermelho,
              border: `12px solid ${C.vermelho}`,
              borderRadius: 24,
              padding: "0 26px",
              background: "rgba(255,255,255,0.85)",
              transform: `scale(${interpolate(sCarimbo, [0, 1], [3, 1])}) rotate(-16deg)`,
              opacity: Math.min(1, sCarimbo * 3),
            }}
          >
            CRU
          </div>
        </div>
        <div style={{ ...caixaBranca, transform: `translateY(${interpolate(sCaixa, [0, 1], [800, 0])}px) rotate(-1.5deg)` }}>
          {texto}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- DEPOIS
export const CenaDepois: React.FC<{ emoji: string; texto: string }> = ({ emoji, texto }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const sEmoji = spring({ frame: frame - 4, fps, config: { damping: 6, stiffness: 120 } });
  const pulso = 1 + Math.sin(frame / 5) * 0.04;
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.laranja} cor2={C.amarelo} velocidade={1.6} raios={24} />
      <Confete emojis={["✨", "🤤", "🔥"]} seed="depois" qtd={12} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 40 }}>
        <Faixa texto="DEPOIS" cor={C.rosa} tamanho={96} rot={3} />
        <div style={{ position: "relative", width: 520, height: 460, display: "flex", alignItems: "center", justifyContent: "center" }}>
          {/* brilhos girando em volta */}
          {Array.from({ length: 6 }, (_, i) => {
            const a = (i / 6) * Math.PI * 2 + frame / 15;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: 260 + Math.cos(a) * 250 - 40,
                  top: 230 + Math.sin(a) * 210 - 40,
                  fontSize: 80,
                  transform: `scale(${0.7 + Math.sin(frame / 4 + i) * 0.3})`,
                }}
              >
                ✨
              </div>
            );
          })}
          <div
            style={{
              fontSize: 380,
              lineHeight: 1,
              filter: `drop-shadow(0 0 50px ${C.amarelo}) drop-shadow(0 18px 0 rgba(26,11,46,0.5))`,
              transform: `scale(${sEmoji * pulso})`,
            }}
          >
            {emoji}
          </div>
        </div>
        <TextoPop texto={texto.toUpperCase()} tamanho={100} atraso={12} porPalavra={3} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- ERRO x CERTO
export const CenaErroCerto: React.FC<{ erro: Erro; n: number; duracao: number }> = ({ erro, n, duracao }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const tRisco = Math.round(duracao * 0.42);
  const tCerto = Math.round(duracao * 0.5);
  const sErro = spring({ frame: frame - 8, fps, config: { damping: 12 } });
  const risco = interpolate(frame, [tRisco, tRisco + 10], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const sCerto = spring({ frame: frame - tCerto, fps, config: { damping: 11 } });
  const tremor = frame > tRisco && frame < tRisco + 10 ? Math.sin(frame * 3) * 8 : 0;
  const cartao = (cor: string): React.CSSProperties => ({
    background: cor,
    border: `8px solid ${C.escuro}`,
    borderRadius: 40,
    boxShadow: `0 16px 0 ${C.escuro}`,
    padding: "32px 40px",
    display: "flex",
    flexDirection: "column",
    gap: 8,
    width: "100%",
  });
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.roxo} cor2="#9659FF" velocidade={n % 2 ? 0.7 : -0.7} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 48 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          <span style={{ fontSize: 140 }}>{erro.emoji}</span>
          <TextoPop texto={`ERRO Nº${n}`} tamanho={120} cor={C.amarelo} />
        </div>
        <div
          style={{
            ...cartao(C.vermelho),
            transform: `translateX(${interpolate(sErro, [0, 1], [-1100, tremor])}px) rotate(-2deg)`,
            opacity: interpolate(sCerto, [0, 1], [1, 0.75]),
          }}
        >
          <span style={{ fontFamily: fonteTitulo, fontSize: 72, color: C.amarelo }}>❌ ERRADO</span>
          <span style={{ position: "relative", fontFamily: fonteTexto, fontWeight: 900, fontSize: 66, color: C.branco, lineHeight: 1.15 }}>
            {erro.errado}
            <span
              style={{
                position: "absolute",
                left: 0,
                top: "50%",
                height: 10,
                width: `${risco}%`,
                background: C.escuro,
                borderRadius: 5,
                transform: "rotate(-3deg)",
              }}
            />
          </span>
        </div>
        <div
          style={{
            ...cartao(C.lima),
            transform: `translateX(${interpolate(sCerto, [0, 1], [1100, 0])}px) rotate(2deg) scale(${interpolate(sCerto, [0, 1], [0.8, 1.04])})`,
          }}
        >
          <span style={{ fontFamily: fonteTitulo, fontSize: 72, color: C.escuro }}>✅ CERTO</span>
          <span style={{ fontFamily: fonteTexto, fontWeight: 900, fontSize: 66, color: C.escuro, lineHeight: 1.15 }}>{erro.certo}</span>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
