import React from "react";
import { AbsoluteFill, interpolate, random, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, fonteTitulo, sombraPop } from "./tema";

/** Fundo com raios girando (sunburst) em duas cores */
export const Sunburst: React.FC<{ cor1: string; cor2: string; raios?: number; velocidade?: number }> = ({
  cor1,
  cor2,
  raios = 18,
  velocidade = 0.5,
}) => {
  const frame = useCurrentFrame();
  const R = 2400;
  const fatias = Array.from({ length: raios }, (_, i) => {
    const a1 = (i / raios) * Math.PI * 2;
    const a2 = ((i + 0.5) / raios) * Math.PI * 2;
    return `M0,0 L${Math.cos(a1) * R},${Math.sin(a1) * R} L${Math.cos(a2) * R},${Math.sin(a2) * R} Z`;
  });
  return (
    <AbsoluteFill style={{ backgroundColor: cor1, overflow: "hidden" }}>
      <svg
        width={1080}
        height={1920}
        viewBox="-540 -960 1080 1920"
        style={{ position: "absolute", inset: 0 }}
      >
        <g transform={`rotate(${frame * velocidade})`}>
          {fatias.map((d, i) => (
            <path key={i} d={d} fill={cor2} />
          ))}
        </g>
      </svg>
      {/* vinheta para dar profundidade */}
      <AbsoluteFill
        style={{
          background: "radial-gradient(circle at 50% 45%, rgba(255,255,255,0.25) 0%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.35) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};

/** Emojis flutuando ao fundo, posição determinística via random(seed) */
export const Confete: React.FC<{ emojis: string[]; qtd?: number; seed?: string }> = ({ emojis, qtd = 14, seed = "c" }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {Array.from({ length: qtd }, (_, i) => {
        const x = random(`${seed}x${i}`) * 1080;
        const yBase = random(`${seed}y${i}`) * 2200;
        const vel = 1.5 + random(`${seed}v${i}`) * 3;
        const tam = 60 + random(`${seed}t${i}`) * 70;
        const y = ((yBase - frame * vel) % 2200 + 2200) % 2200 - 150;
        const rot = Math.sin((frame + i * 20) / 18) * 25;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x - tam / 2,
              top: y,
              fontSize: tam,
              opacity: 0.55,
              transform: `rotate(${rot}deg)`,
            }}
          >
            {emojis[i % emojis.length]}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/** Texto grande com contorno e sombra pop; cada palavra entra com mola */
export const TextoPop: React.FC<{
  texto: string;
  tamanho?: number;
  cor?: string;
  contorno?: string;
  atraso?: number;
  porPalavra?: number;
  style?: React.CSSProperties;
}> = ({ texto, tamanho = 120, cor = C.branco, contorno = C.escuro, atraso = 0, porPalavra = 4, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const palavras = texto.split(" ");
  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        justifyContent: "center",
        gap: `0 ${tamanho * 0.28}px`,
        fontFamily: fonteTitulo,
        fontSize: tamanho,
        lineHeight: 1.05,
        color: cor,
        textAlign: "center",
        WebkitTextStroke: `${Math.round(tamanho / 14)}px ${contorno}`,
        paintOrder: "stroke fill",
        textShadow: sombraPop(contorno, Math.round(tamanho / 12)),
        ...style,
      }}
    >
      {palavras.map((p, i) => {
        const s = spring({ frame: frame - atraso - i * porPalavra, fps, config: { damping: 9, stiffness: 160 } });
        const rot = interpolate(s, [0, 1], [-18, (i % 2 ? 3 : -3)]);
        return (
          <span
            key={i}
            style={{
              display: "inline-block",
              transform: `scale(${s}) rotate(${rot}deg)`,
              opacity: s > 0.01 ? 1 : 0,
            }}
          >
            {p}
          </span>
        );
      })}
    </div>
  );
};

/** Faixa/etiqueta inclinada (ex.: "AIRFRYER TODO DIA") */
export const Faixa: React.FC<{ texto: string; cor: string; corTexto?: string; atraso?: number; rot?: number; tamanho?: number }> = ({
  texto,
  cor,
  corTexto = C.branco,
  atraso = 0,
  rot = -4,
  tamanho = 54,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - atraso, fps, config: { damping: 12 } });
  return (
    <div
      style={{
        alignSelf: "center",
        background: cor,
        color: corTexto,
        fontFamily: fonteTitulo,
        fontSize: tamanho,
        padding: "14px 38px",
        borderRadius: 22,
        border: `6px solid ${C.escuro}`,
        boxShadow: `0 10px 0 ${C.escuro}`,
        transform: `translateX(${interpolate(s, [0, 1], [-1200, 0])}px) rotate(${rot}deg)`,
        letterSpacing: 1,
        whiteSpace: "nowrap",
      }}
    >
      {texto}
    </div>
  );
};

/** Barra de progresso no topo do vídeo */
export const BarraProgresso: React.FC<{ total: number }> = ({ total }) => {
  const frame = useCurrentFrame();
  const p = Math.min(1, frame / total);
  return (
    <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: 16, background: "rgba(0,0,0,0.35)" }}>
      <div
        style={{
          width: `${p * 100}%`,
          height: "100%",
          background: `linear-gradient(90deg, ${C.amarelo}, ${C.rosa}, ${C.ciano})`,
        }}
      />
    </div>
  );
};
