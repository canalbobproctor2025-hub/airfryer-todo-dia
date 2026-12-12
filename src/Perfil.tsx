import React from "react";
import { AbsoluteFill } from "remotion";
import { Airfryer } from "./cenas";
import { Sunburst } from "./componentes";
import { C, fonteTitulo, sombraPop } from "./tema";

// Foto de perfil 1080x1080. O Instagram corta em círculo: tudo importante fica no centro.
export const Perfil: React.FC = () => (
  <AbsoluteFill style={{ background: C.laranja, overflow: "hidden" }}>
    <Sunburst cor1={C.laranja} cor2={C.rosa} raios={16} velocidade={0} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ transform: "scale(0.82) translateY(-90px)" }}>
        <Airfryer temp={200} tempo="15 min" brilho={1} />
      </div>
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 215 }}>
      <div
        style={{
          fontFamily: fonteTitulo,
          fontSize: 118,
          lineHeight: 1,
          color: C.amarelo,
          background: C.roxo,
          padding: "14px 50px 22px",
          borderRadius: 40,
          border: `10px solid ${C.escuro}`,
          transform: "rotate(-4deg)",
          boxShadow: sombraPop(),
          WebkitTextStroke: `6px ${C.escuro}`,
          paintOrder: "stroke fill",
        }}
      >
        TODO DIA
      </div>
    </AbsoluteFill>
  </AbsoluteFill>
);
