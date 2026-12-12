/** Campos que todo vídeo tem, de qualquer modelo */
export type Comum = {
  gancho: string; // frase de impacto dos 2 primeiros segundos
  emoji: string; // emoji principal
  narracao?: string[]; // 1 frase por cena, na ordem das cenas do modelo
  audio?: string; // caminho em public/, preenchido por scripts/narrar.py
  duracoes?: number[]; // frames por cena, preenchido por scripts/narrar.py
  musica?: string; // caminho em public/ (padrão: musica/trilha-01.mp3)
};

export type Ingrediente = { emoji: string; nome: string; qtd: string };

/** Receita Rápida — cenas: gancho, ingredientes, 1 por passo, airfryer, final */
export type Receita = Comum & {
  modelo?: "receita";
  titulo: string;
  ingredientes: Ingrediente[];
  passos: string[];
  temperatura: number; // °C
  minutos: number;
  dica?: string; // aparece na cena da airfryer
};

export type ItemTop = { emoji: string; nome: string; detalhe: string; temperatura: number; minutos: number };

/** Top 3 — cenas: gancho, 1 por item (do 3º ao 1º), final */
export type Top3 = Comum & {
  modelo: "top3";
  itens: ItemTop[]; // na ordem em que aparecem: #3, #2, #1
  pergunta: string; // chamada pra comentar, no final
};

/** Antes x Depois — cenas: gancho, antes, airfryer, depois, final */
export type AntesDepois = Comum & {
  modelo: "antesdepois";
  antes: string;
  depois: string;
  temperatura: number;
  minutos: number;
  dica?: string;
};

export type Erro = { emoji: string; errado: string; certo: string };

/** Erros x Acertos — cenas: gancho, 1 por erro, final */
export type Dica = Comum & {
  modelo: "dica";
  erros: Erro[];
};

export type Video = Receita | Top3 | AntesDepois | Dica;
