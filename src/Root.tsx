import React from "react";
import { CalculateMetadataFunction, Composition } from "remotion";
import { duracaoTotal } from "./duracoes";
import { AntesDepoisVideo, DicaVideo, Top3Video } from "./modelos";
import { Capa } from "./Capa";
import { Perfil } from "./Perfil";
import { ReceitaRapida } from "./ReceitaRapida";
import { FPS } from "./tema";
import { AntesDepois, Dica, Receita, Top3, Video } from "./tipos";
import batataRustica from "../receitas/batata-rustica.json";
import top3 from "../receitas/top3-coisas-airfryer.json";
import asinha from "../receitas/asinha-frango.json";
import erros from "../receitas/3-erros-airfryer.json";

// A duração vem das cenas/narração. Ao renderizar com --props=receitas/outra.json, ela se ajusta sozinha.
const meta: CalculateMetadataFunction<any> = ({ props }) => ({ durationInFrames: duracaoTotal(props as Video) });

const comum = { width: 1080, height: 1920, fps: FPS, calculateMetadata: meta };

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="ReceitaRapida" component={ReceitaRapida} {...comum}
        durationInFrames={duracaoTotal(batataRustica as Receita)} defaultProps={batataRustica as Receita} />
      <Composition id="Top3" component={Top3Video} {...comum}
        durationInFrames={duracaoTotal(top3 as Top3)} defaultProps={top3 as Top3} />
      <Composition id="AntesDepois" component={AntesDepoisVideo} {...comum}
        durationInFrames={duracaoTotal(asinha as AntesDepois)} defaultProps={asinha as AntesDepois} />
      <Composition id="Dica" component={DicaVideo} {...comum}
        durationInFrames={duracaoTotal(erros as Dica)} defaultProps={erros as Dica} />
      <Composition id="Capa" component={Capa as any} width={1080} height={1920} fps={FPS} durationInFrames={1}
        defaultProps={{ ...(batataRustica as Receita), numero: 0 }} />
      <Composition id="Perfil" component={Perfil} width={1080} height={1080} fps={FPS} durationInFrames={1} />
    </>
  );
};
