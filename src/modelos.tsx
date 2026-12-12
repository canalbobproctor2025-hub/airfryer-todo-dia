import React from "react";
import { Base } from "./Base";
import { CenaAirfryer, CenaFinal, CenaGancho } from "./cenas";
import { CenaAntes, CenaDepois, CenaErroCerto, CenaRanking } from "./cenas2";
import { duracoesCenas } from "./duracoes";
import { C } from "./tema";
import { AntesDepois, Dica, Top3 } from "./tipos";

/** Modelo 2 — Top 3: gancho, #3, #2, #1, final (pergunta pra comentar) */
export const Top3Video: React.FC<Top3> = (v) => {
  const dur = duracoesCenas(v);
  const n = v.itens.length;
  const cenas = [
    <CenaGancho emoji={v.emoji} texto={v.gancho} cores={[C.roxo, C.rosa]} />,
    ...v.itens.map((item, i) => <CenaRanking item={item} posicao={n - i} />),
    <CenaFinal emoji={v.emoji} texto={v.pergunta} chamada={"COMENTA\nAQUI EMBAIXO!"} icone="💬" />,
  ];
  return <Base v={v} dur={dur} cenas={cenas} />;
};

/** Modelo 3 — Antes x Depois: gancho, antes (cru), airfryer, depois, final */
export const AntesDepoisVideo: React.FC<AntesDepois> = (v) => {
  const dur = duracoesCenas(v);
  const cenas = [
    <CenaGancho emoji={v.emoji} texto={v.gancho} cores={[C.ciano, C.lima]} />,
    <CenaAntes emoji={v.emoji} texto={v.antes} />,
    <CenaAirfryer temperatura={v.temperatura} minutos={v.minutos} dica={v.dica} />,
    <CenaDepois emoji={v.emoji} texto={v.depois} />,
    <CenaFinal emoji={v.emoji} />,
  ];
  return <Base v={v} dur={dur} cenas={cenas} />;
};

/** Modelo 4 — Erros x Acertos: gancho, 1 cena por erro, final */
export const DicaVideo: React.FC<Dica> = (v) => {
  const dur = duracoesCenas(v);
  const cenas = [
    <CenaGancho emoji={v.emoji} texto={v.gancho} cores={[C.vermelho, C.amarelo]} />,
    ...v.erros.map((e, i) => <CenaErroCerto erro={e} n={i + 1} duracao={dur[i + 1]} />),
    <CenaFinal emoji="✅" texto="AGORA VOCÊ SABE!" chamada={"SALVA E MANDA\nPRA QUEM TEM!"} icone="📲" />,
  ];
  return <Base v={v} dur={dur} cenas={cenas} />;
};
