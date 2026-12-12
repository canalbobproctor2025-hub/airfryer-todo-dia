import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { Confete, Faixa, Sunburst, TextoPop } from "./componentes";
import { C, ARROBA, fonteTexto, fonteTitulo, sombraPop } from "./tema";
import { Ingrediente, Receita } from "./tipos";

// Área segura dos Reels: evita a parte de baixo (legenda) e o topo (cabeçalho)
export const SEGURA: React.CSSProperties = {
  padding: "250px 80px 480px",
  display: "flex",
  flexDirection: "column",
  justifyContent: "center",
  gap: 40,
};

/** Zoom de entrada que toda cena usa */
export const useEntrada = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 14 } });
  return interpolate(s, [0, 1], [1.25, 1]);
};

// ---------------------------------------------------------------- GANCHO
export const CenaGancho: React.FC<{ emoji: string; texto: string; cores?: [string, string] }> = ({
  emoji,
  texto,
  cores = [C.laranja, C.amarelo],
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const sEmoji = spring({ frame: frame - 6, fps, config: { damping: 7, stiffness: 120 } });
  const pulo = Math.abs(Math.sin(frame / 6)) * -30;
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={cores[0]} cor2={cores[1]} velocidade={1.2} />
      <Confete emojis={[emoji, "🔥", "✨"]} seed="gancho" qtd={10} />
      <AbsoluteFill style={SEGURA}>
        <Faixa texto="AIRFRYER TODO DIA" cor={C.rosa} atraso={2} />
        <div
          style={{
            alignSelf: "center",
            fontSize: 300,
            transform: `scale(${sEmoji}) translateY(${pulo}px) rotate(${Math.sin(frame / 8) * 10}deg)`,
            filter: "drop-shadow(0 20px 0 rgba(26,11,46,0.6))",
          }}
        >
          {emoji}
        </div>
        <TextoPop texto={texto} tamanho={texto.length > 34 ? 104 : 128} atraso={10} porPalavra={texto.length > 34 ? 3 : 4} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- INGREDIENTES
const CORES_CARTAO = [C.rosa, C.roxo, C.laranja, C.ciano, C.lima, C.vermelho];

const Cartao: React.FC<{ ing: Ingrediente; i: number; atraso: number }> = ({ ing, i, atraso }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - atraso, fps, config: { damping: 11, stiffness: 140 } });
  const cor = CORES_CARTAO[i % CORES_CARTAO.length];
  const escuroTexto = cor === C.lima || cor === C.ciano;
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        gap: 28,
        background: cor,
        border: `6px solid ${C.escuro}`,
        borderRadius: 34,
        boxShadow: `0 12px 0 ${C.escuro}`,
        padding: "14px 30px 14px 16px",
        transform: `translateX(${interpolate(s, [0, 1], [i % 2 ? 1100 : -1100, 0])}px) rotate(${i % 2 ? 1.5 : -1.5}deg)`,
      }}
    >
      <div
        style={{
          width: 120,
          height: 120,
          borderRadius: 60,
          background: C.branco,
          border: `5px solid ${C.escuro}`,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontSize: 76,
          flexShrink: 0,
          transform: `rotate(${Math.sin((frame + i * 15) / 10) * 12}deg)`,
        }}
      >
        {ing.emoji}
      </div>
      <div style={{ display: "flex", flexDirection: "column", color: escuroTexto ? C.escuro : C.branco }}>
        <span style={{ fontFamily: fonteTitulo, fontSize: 66, lineHeight: 1 }}>{ing.nome}</span>
        <span style={{ fontFamily: fonteTexto, fontWeight: 900, fontSize: 42, opacity: 0.9 }}>{ing.qtd}</span>
      </div>
    </div>
  );
};

export const CenaIngredientes: React.FC<{ r: Receita; duracao: number }> = ({ r, duracao }) => {
  const zoom = useEntrada();
  // cartões entram acompanhando a fala: espalhados pelos primeiros ~70% da cena
  const passo = Math.max(7, Math.min(40, (duracao * 0.7 - 14) / r.ingredientes.length));
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.amarelo} cor2="#FFE866" velocidade={-0.6} />
      <AbsoluteFill style={{ ...SEGURA, gap: 26 }}>
        <TextoPop texto="VOCÊ VAI PRECISAR:" tamanho={96} cor={C.rosa} />
        {r.ingredientes.map((ing, i) => (
          <Cartao key={i} ing={ing} i={i} atraso={14 + i * passo} />
        ))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- PASSO
const FUNDOS_PASSO: [string, string][] = [
  [C.rosa, "#FF5CA3"],
  [C.roxo, "#9659FF"],
  [C.ciano, "#5CE5FF"],
  [C.lima, "#B0FF66"],
];

export const CenaPasso: React.FC<{ texto: string; n: number }> = ({ texto, n }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const [c1, c2] = FUNDOS_PASSO[(n - 1) % FUNDOS_PASSO.length];
  const sNum = spring({ frame: frame - 2, fps, config: { damping: 8, stiffness: 150 } });
  const sCaixa = spring({ frame: frame - 12, fps, config: { damping: 13 } });
  const claro = c1 === C.lima || c1 === C.ciano;
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={c1} cor2={c2} velocidade={n % 2 ? 0.8 : -0.8} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 60 }}>
        <TextoPop texto="PASSO" tamanho={110} cor={claro ? C.roxo : C.amarelo} />
        <div
          style={{
            width: 300,
            height: 300,
            borderRadius: 150,
            background: C.amarelo,
            border: `10px solid ${C.escuro}`,
            boxShadow: `0 18px 0 ${C.escuro}`,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: fonteTitulo,
            fontSize: 210,
            color: C.rosa,
            WebkitTextStroke: `8px ${C.escuro}`,
            paintOrder: "stroke fill",
            transform: `scale(${sNum}) rotate(${interpolate(sNum, [0, 1], [-180, 0])}deg)`,
          }}
        >
          {n}
        </div>
        <div
          style={{
            background: C.branco,
            border: `8px solid ${C.escuro}`,
            borderRadius: 40,
            boxShadow: `0 16px 0 ${C.escuro}`,
            padding: "36px 44px",
            fontFamily: fonteTexto,
            fontWeight: 900,
            fontSize: 70,
            lineHeight: 1.15,
            color: C.escuro,
            textAlign: "center",
            transform: `translateY(${interpolate(sCaixa, [0, 1], [900, 0])}px) rotate(-1.5deg)`,
          }}
        >
          {texto}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- AIRFRYER
export const Airfryer: React.FC<{ temp: number; tempo: string; brilho: number }> = ({ temp, tempo, brilho }) => {
  const frame = useCurrentFrame();
  const tremor = Math.sin(frame * 1.7) * 2;
  return (
    <div style={{ position: "relative", width: 560, height: 640, transform: `translateX(${tremor}px)` }}>
      {/* ondas de calor */}
      {[0, 1, 2].map((i) => {
        const y = ((frame * 4 + i * 60) % 180);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 150 + i * 110,
              top: -40 - y,
              fontSize: 90,
              opacity: interpolate(y, [0, 90, 180], [0, 1, 0]) * brilho,
              transform: `translateX(${Math.sin((frame + i * 10) / 6) * 14}px)`,
            }}
          >
            ♨️
          </div>
        );
      })}
      {/* corpo */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: `linear-gradient(160deg, #3A2257, ${C.escuro})`,
          borderRadius: "120px 120px 70px 70px",
          border: `10px solid ${C.escuro}`,
          boxShadow: `0 22px 0 ${C.escuro}, 0 0 ${80 * brilho}px ${C.laranja}`,
        }}
      />
      {/* visor */}
      <div
        style={{
          position: "absolute",
          top: 70,
          left: 90,
          right: 90,
          height: 200,
          background: "#0B0414",
          borderRadius: 34,
          border: `6px solid ${C.ciano}`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: fonteTitulo,
          color: C.lima,
          textShadow: `0 0 24px ${C.lima}`,
        }}
      >
        <span style={{ fontSize: 96, lineHeight: 1 }}>{temp}°C</span>
        <span style={{ fontSize: 60, lineHeight: 1, color: C.amarelo, textShadow: `0 0 20px ${C.amarelo}` }}>{tempo}</span>
      </div>
      {/* gaveta */}
      <div
        style={{
          position: "absolute",
          left: 40,
          right: 40,
          top: 320,
          bottom: 40,
          background: `linear-gradient(180deg, ${C.laranja}, ${C.rosa})`,
          borderRadius: "30px 30px 60px 60px",
          border: `8px solid ${C.escuro}`,
          boxShadow: `inset 0 0 ${60 * brilho}px rgba(255,212,0,0.9)`,
        }}
      />
      {/* puxador */}
      <div
        style={{
          position: "absolute",
          left: 170,
          right: 170,
          top: 420,
          height: 70,
          background: C.escuro,
          borderRadius: 35,
        }}
      />
    </div>
  );
};

export const CenaAirfryer: React.FC<{ temperatura: number; minutos: number; dica?: string; titulo?: string }> = ({
  temperatura,
  minutos,
  dica,
  titulo = "NA AIRFRYER!",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const sMaq = spring({ frame, fps, config: { damping: 10 } });
  const p = interpolate(frame, [12, 70], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const temp = Math.round(p * temperatura);
  const min = Math.round(p * minutos);
  const tempo = `${String(min).padStart(2, "0")}:00`;
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.vermelho} cor2={C.laranja} velocidade={2} />
      <Confete emojis={["🔥"]} seed="fogo" qtd={8} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 46 }}>
        <TextoPop texto={titulo} tamanho={120} cor={C.amarelo} />
        <div style={{ transform: `scale(${interpolate(sMaq, [0, 1], [0.2, 0.92])})`, margin: "-20px 0" }}>
          <Airfryer temp={temp} tempo={tempo} brilho={p} />
        </div>
        {dica && <Faixa texto={`💡 ${dica}`} cor={C.lima} corTexto={C.escuro} atraso={55} rot={2} tamanho={44} />}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- FINAL / CTA
export const CenaFinal: React.FC<{ emoji: string; texto?: string; chamada?: string; icone?: string }> = ({
  emoji,
  texto = "TÁ PRONTINHO!",
  chamada = "SALVA PRA\nFAZER DEPOIS!",
  icone = "🔖",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = useEntrada();
  const sMarca = spring({ frame: frame - 30, fps, config: { damping: 6, stiffness: 140 } });
  const sSiga = spring({ frame: frame - 48, fps, config: { damping: 12 } });
  const pulso = 1 + Math.sin(frame / 4) * 0.04;
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
      <Sunburst cor1={C.roxo} cor2={C.rosa} velocidade={1} raios={22} />
      <Confete emojis={["🤤", emoji, "⭐", "💛"]} seed="fim" qtd={16} />
      <AbsoluteFill style={{ ...SEGURA, alignItems: "center", gap: 44 }}>
        <TextoPop texto={texto} tamanho={110} cor={C.amarelo} porPalavra={3} />
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 26,
            background: C.amarelo,
            border: `8px solid ${C.escuro}`,
            borderRadius: 40,
            boxShadow: sombraPop(C.escuro, 16),
            padding: "26px 40px",
            transform: `scale(${sMarca * pulso}) rotate(-3deg)`,
          }}
        >
          <span style={{ fontSize: 110 }}>{icone}</span>
          <span style={{ fontFamily: fonteTitulo, fontSize: 78, lineHeight: 1, color: C.escuro, whiteSpace: "pre-line" }}>
            {chamada}
          </span>
        </div>
        <div
          style={{
            background: C.branco,
            color: C.rosa,
            fontFamily: fonteTitulo,
            fontSize: 62,
            padding: "16px 40px",
            borderRadius: 60,
            border: `6px solid ${C.escuro}`,
            boxShadow: `0 10px 0 ${C.escuro}`,
            transform: `translateY(${interpolate(sSiga, [0, 1], [600, 0])}px)`,
          }}
        >
          Siga {ARROBA}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
