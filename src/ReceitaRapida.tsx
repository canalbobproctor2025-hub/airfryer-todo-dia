import React from "react";
import { Base } from "./Base";
import { CenaAirfryer, CenaFinal, CenaGancho, CenaIngredientes, CenaPasso } from "./cenas";
import { duracoesCenas } from "./duracoes";
import { Receita } from "./tipos";

/** Modelo 1 — Receita Rápida: gancho, ingredientes, passos, airfryer, final */
export const ReceitaRapida: React.FC<Receita> = (r) => {
  const dur = duracoesCenas(r);
  const cenas = [
    <CenaGancho emoji={r.emoji} texto={r.gancho} />,
    <CenaIngredientes r={r} duracao={dur[1]} />,
    ...r.passos.map((p, i) => <CenaPasso texto={p} n={i + 1} />),
    <CenaAirfryer temperatura={r.temperatura} minutos={r.minutos} dica={r.dica} />,
    <CenaFinal emoji={r.emoji} />,
  ];
  return <Base v={r} dur={dur} cenas={cenas} />;
};
