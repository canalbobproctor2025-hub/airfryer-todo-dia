import React from "react";
import { AbsoluteFill } from "remotion";
import { Sunburst } from "./componentes";
import { C, fonteTexto, fonteTitulo, sombraPop } from "./tema";
import { Video } from "./tipos";

// Capa dos Reels (1080x1920). O grid do perfil mostra só o miolo 3:4 (y 240–1680): tudo importante fica nele.
export type CapaProps = Video & { numero?: number; minutosCapa?: number };

const ROTULO: Record<string, string> = {
  receita: "RECEITA FÁCIL",
  top3: "TOP 3",
  antesdepois: "ANTES x DEPOIS",
  dica: "NÃO ERRE MAIS!",
};

// [fundo1, fundo2, cor do rótulo, cor do texto do rótulo]
const PALETAS: Record<string, [string, string, string, string][]> = {
  receita: [
    [C.laranja, C.amarelo, C.roxo, C.amarelo],
    [C.rosa, C.laranja, C.escuro, C.lima],
    [C.amarelo, C.lima, C.rosa, "#fff"],
  ],
  top3: [[C.roxo, C.rosa, C.amarelo, C.escuro]],
  antesdepois: [[C.ciano, C.lima, C.rosa, "#fff"]],
  dica: [[C.vermelho, C.amarelo, C.escuro, C.amarelo]],
};

// a palavra mais longa também limita o tamanho, para não encostar nas bordas
const tamanhoTitulo = (t: string) =>
  Math.min(
    t.length <= 24 ? 140 : t.length <= 34 ? 124 : t.length <= 44 ? 110 : 100,
    1270 / Math.max(...t.split(/\s+/).map((p) => p.length)),
  );

export const Capa: React.FC<CapaProps> = (v) => {
  const modelo = v.modelo ?? "receita";
  const opcoes = PALETAS[modelo];
  const [f1, f2, corRotulo, corTextoRotulo] = opcoes[(v.numero ?? 0) % opcoes.length];
  const titulo = v.gancho.replace(/[!.]+$/, "");
  const temQuente = (modelo === "receita" || modelo === "antesdepois") && "temperatura" in v && v.temperatura;
  const pilula = temQuente
    ? `🔥 ${(v as { temperatura: number }).temperatura}°C  •  ${v.minutosCapa ?? (v as { minutos: number }).minutos} MIN`
    : "🔥 NA AIRFRYER";

  return (
    <AbsoluteFill style={{ background: f1, overflow: "hidden" }}>
      <Sunburst cor1={f1} cor2={f2} raios={20} velocidade={0} />
      {/* escurece o fundo atrás do título para o texto saltar */}
      <AbsoluteFill
        style={{ background: "radial-gradient(ellipse 80% 45% at 50% 66%, rgba(26,11,46,0.55), rgba(26,11,46,0) 70%)" }}
      />

      {/* rótulo do formato */}
      <div style={{ position: "absolute", top: 290, width: "100%", display: "flex", justifyContent: "center" }}>
        <div
          style={{
            fontFamily: fonteTitulo,
            fontSize: 84,
            lineHeight: 1,
            color: corTextoRotulo,
            background: corRotulo,
            padding: "18px 48px 24px",
            borderRadius: 30,
            border: `8px solid ${C.escuro}`,
            transform: "rotate(-4deg)",
            boxShadow: sombraPop(),
          }}
        >
          {ROTULO[modelo]}
        </div>
      </div>

      {/* emoji gigante num "prato" */}
      <div style={{ position: "absolute", top: 450, width: "100%", display: "flex", justifyContent: "center" }}>
        <div
          style={{
            width: 500,
            height: 500,
            borderRadius: "50%",
            background: "#fff",
            border: `14px solid ${C.escuro}`,
            boxShadow: `0 18px 0 ${C.escuro}, 0 0 80px rgba(255,255,255,0.8)`,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontSize: 330,
            lineHeight: 1,
          }}
        >
          {v.emoji}
        </div>
      </div>

      {/* título */}
      <div
        style={{
          position: "absolute",
          top: 1010,
          left: 60,
          right: 60,
          height: 470,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <div
          style={{
            fontFamily: fonteTitulo,
            fontSize: tamanhoTitulo(titulo),
            lineHeight: 1.02,
            textAlign: "center",
            color: "#fff",
            WebkitTextStroke: `10px ${C.escuro}`,
            paintOrder: "stroke fill",
            textShadow: `0 10px 0 ${C.escuro}`,
          }}
        >
          {titulo}
        </div>
      </div>

      {/* temperatura e tempo */}
      <div style={{ position: "absolute", top: 1510, width: "100%", display: "flex", justifyContent: "center" }}>
        <div
          style={{
            fontFamily: fonteTexto,
            fontWeight: 900,
            fontSize: 62,
            color: C.escuro,
            background: C.amarelo,
            padding: "12px 44px",
            borderRadius: 60,
            border: `7px solid ${C.escuro}`,
            boxShadow: sombraPop(C.escuro, 8),
          }}
        >
          {pilula}
        </div>
      </div>
    </AbsoluteFill>
  );
};
