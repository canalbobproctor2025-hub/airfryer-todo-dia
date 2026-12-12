import { loadFont as loadLilita } from "@remotion/google-fonts/LilitaOne";
import { loadFont as loadNunito } from "@remotion/google-fonts/Nunito";

export const fonteTitulo = loadLilita().fontFamily;
export const fonteTexto = loadNunito("normal", { weights: ["800", "900"] }).fontFamily;

// Paleta "Airfryer Todo Dia": cores vivas e chamativas
export const C = {
  laranja: "#FF6B00",
  rosa: "#FF2E88",
  amarelo: "#FFD400",
  lima: "#7CFF00",
  roxo: "#7B2FFF",
  ciano: "#00D4FF",
  vermelho: "#FF3B3B",
  escuro: "#1A0B2E",
  branco: "#FFFFFF",
};

export const ARROBA = "@airfryertododia_";

export const FPS = 30;
// Duração de cada cena, em frames
export const D = {
  gancho: 75,
  ingredientesBase: 70,
  ingredientePorItem: 14,
  passo: 90,
  airfryer: 135,
  final: 110,
};

// Sombra "dura" estilo pop-art usada em todos os textos
export const sombraPop = (cor = C.escuro, px = 10) =>
  `0 ${px}px 0 ${cor}, 0 ${px + 4}px 24px rgba(0,0,0,0.35)`;
