import React from "react";
import { AbsoluteFill, Audio, interpolate, Series, staticFile } from "remotion";
import { BarraProgresso } from "./componentes";
import { Comum } from "./tipos";

/** Monta qualquer modelo: cenas em sequência + barra de progresso + narração + música */
export const Base: React.FC<{ v: Comum; dur: number[]; cenas: React.ReactNode[] }> = ({ v, dur, cenas }) => {
  const total = dur.reduce((a, b) => a + b, 0);
  const dFinal = dur[dur.length - 1];
  const inicioFinal = total - dFinal;
  const temVoz = Boolean(v.audio);

  // Música baixinha enquanto a voz fala, sobe no final e some no último segundo
  const volumeMusica = (f: number) => {
    const base = temVoz ? 0.1 : 0.35;
    const sobe = interpolate(f, [inicioFinal + dFinal * 0.6, inicioFinal + dFinal * 0.75], [base, 0.3], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const entra = interpolate(f, [0, 8], [0, 1], { extrapolateRight: "clamp" });
    const sai = interpolate(f, [total - 30, total], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    return (temVoz ? sobe : base) * entra * sai;
  };

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <Series>
        {cenas.map((c, i) => (
          <Series.Sequence key={i} durationInFrames={dur[i]}>
            {c}
          </Series.Sequence>
        ))}
      </Series>
      <BarraProgresso total={total} />
      {v.audio && <Audio src={staticFile(v.audio)} volume={1} />}
      <Audio src={staticFile(v.musica ?? "musica/trilha-01.mp3")} volume={volumeMusica} />
    </AbsoluteFill>
  );
};
