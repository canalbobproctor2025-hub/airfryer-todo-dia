import { D } from "./tema";
import { Video } from "./tipos";

/** Duração padrão de cada cena (sem narração). A quantidade de cenas é a que narrar.py espera. */
export const duracoesPadrao = (v: Video): number[] => {
  switch (v.modelo) {
    case "top3":
      return [D.gancho, ...v.itens.map(() => 120), D.final];
    case "antesdepois":
      return [D.gancho, 100, D.airfryer, 110, D.final];
    case "dica":
      return [D.gancho, ...v.erros.map(() => 160), D.final];
    default:
      return [
        D.gancho,
        D.ingredientesBase + v.ingredientes.length * D.ingredientePorItem,
        ...v.passos.map(() => D.passo),
        D.airfryer,
        D.final,
      ];
  }
};

/** Usa os tempos da narração quando existem; senão, o padrão */
export const duracoesCenas = (v: Video): number[] => {
  const p = duracoesPadrao(v);
  return v.duracoes && v.duracoes.length === p.length ? v.duracoes : p;
};

export const duracaoTotal = (v: Video) => duracoesCenas(v).reduce((a, b) => a + b, 0);
