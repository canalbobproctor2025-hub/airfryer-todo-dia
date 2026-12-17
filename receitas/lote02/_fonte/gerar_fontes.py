"""Roteiros do lote02 (temas e tipos de gancho inspirados nos virais do nicho; textos próprios).
Uso: python receitas/lote02/_fonte/gerar_fontes.py  -> receita.json, top3.json, antesdepois.json, dica.json"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
S = "segue o Airfryer Todo Dia!"
R, T, A, D = [], [], [], []


def r(nome, gancho, titulo, emoji, ings, passos, t, m, dica, narr):
    R.append(dict(nome=nome, gancho=gancho, titulo=titulo, emoji=emoji,
                  ingredientes=[dict(emoji=a, nome=b, qtd=c) for a, b, c in ings], passos=passos,
                  temperatura=t, minutos=m, dica=dica, narracao=narr))


def top(nome, gancho, emoji, pergunta, itens, narr):
    T.append(dict(nome=nome, gancho=gancho, emoji=emoji, pergunta=pergunta,
                  itens=[dict(emoji=a, nome=b, detalhe=c, temperatura=t, minutos=m) for a, b, c, t, m in itens],
                  narracao=narr))


def ad(nome, gancho, emoji, antes, depois, t, m, dica, narr):
    A.append(dict(nome=nome, gancho=gancho, emoji=emoji, antes=antes, depois=depois,
                  temperatura=t, minutos=m, dica=dica, narracao=narr))


def erro(nome, gancho, emoji, erros, narr):
    D.append(dict(nome=nome, gancho=gancho, emoji=emoji,
                  erros=[dict(emoji=a, errado=b, certo=c) for a, b, c in erros], narracao=narr))


def n3(g, a, b, c, f):
    return [g, "Número três: " + a, "Número dois: " + b, "E o número um: " + c, f]


def e3(g, a, b, c, f):
    return [g, "Erro número um: " + a, "Erro número dois: " + b, "Erro número três: " + c, f]


# ---------------------------------------------------------------- RECEITAS (16)
r("rabanada", "RABANADA SEM FRITURA NENHUMA!", "Rabanada", "🍞",
  [("🍞", "Pão amanhecido", "6 fatias"), ("🥛", "Leite", "1 xícara"), ("🥚", "Ovos", "2 unidades"), ("🍚", "Açúcar", "meia xícara"), ("🟤", "Canela", "1 colher")],
  ["Passe as fatias de pão no leite", "Depois passe no ovo batido", "Arrume no cesto untado, sem encostar"], 180, 10, "Vire na metade do tempo!",
  ["Rabanada sem uma gota de fritura? Esse Natal vai ser diferente!",
   "Separe seis fatias de pão amanhecido, uma xícara de leite, dois ovos, açúcar e canela.",
   "Passe as fatias de pão rapidinho no leite.", "Depois, passe no ovo batido.", "Arrume no cesto untado, sem encostar uma na outra.",
   "Cento e oitenta graus por dez minutos, virando na metade do tempo.",
   "Agora é só passar no açúcar com canela! Salva pra fazer no Natal e " + S])
r("pao-com-ovo", "ESSE PÃO COM OVO VAI TE VICIAR!", "Pão com Ovo", "🍳",
  [("🥖", "Pão francês", "2 unidades"), ("🥚", "Ovos", "2 unidades"), ("🧀", "Mussarela", "4 fatias"), ("🌿", "Orégano", "a gosto"), ("🧂", "Sal", "1 pitada")],
  ["Abra o pão por cima e tire um pouco do miolo", "Forre com queijo e quebre o ovo dentro", "Tempere e cubra com mais queijo"], 170, 10, "Asse até a clara ficar firme!",
  ["Esse pão com ovo vai te viciar, já vou avisando!",
   "Você precisa de dois pães franceses, dois ovos, quatro fatias de mussarela, orégano e sal.",
   "Abra o pão por cima e tire um pouco do miolo.", "Forre com queijo e quebre um ovo lá dentro.", "Tempere e cubra com mais queijo.",
   "Cento e setenta graus por dez minutos, até a clara ficar bem firme.",
   "Pão crocante e queijo derretendo! Salva pro café de amanhã e " + S])
r("frango-molho-agridoce", "FAÇA ISSO COM O FRANGO HOJE!", "Frango Agridoce", "🍗",
  [("🍗", "Frango em cubos", "500 g"), ("🌽", "Amido de milho", "3 colheres"), ("🥢", "Shoyu", "3 colheres"), ("🍯", "Mel", "2 colheres"), ("🧄", "Alho", "2 dentes")],
  ["Passe o frango no amido até cobrir tudo", "Coloque no cesto com um fio de azeite", "Ferva o shoyu, o mel e o alho na panela"], 200, 18, "Junte o molho só na hora de servir!",
  ["Faça isso com o frango hoje e me agradeça depois!",
   "Meio quilo de frango em cubos, três colheres de amido, três de shoyu, duas de mel e dois dentes de alho.",
   "Passe o frango no amido até cobrir tudo.", "Coloque no cesto com um fio de azeite.", "Enquanto assa, ferva o shoyu, o mel e o alho até engrossar.",
   "Duzentos graus por dezoito minutos, agitando na metade do tempo.",
   "Misture no molho e sirva na hora, crocante e brilhando! Salva essa receita e " + S])
r("batata-recheada", "PEGUE UMA BATATA E FAÇA ISSO!", "Batata Recheada", "🥔",
  [("🥔", "Batatas grandes", "2 unidades"), ("🥛", "Requeijão", "4 colheres"), ("🍗", "Frango desfiado", "1 xícara"), ("🧀", "Mussarela", "100 g"), ("🌿", "Cebolinha", "a gosto")],
  ["Fure a batata e embrulhe no papel alumínio", "Asse a 200°C por 45 min e abra no meio", "Recheie com requeijão, frango e queijo"], 200, 5, "Só pra gratinar o queijo!",
  ["Pegue uma batata e faça isso na airfryer!",
   "Você vai usar duas batatas grandes, requeijão, frango desfiado já cozido, mussarela e cebolinha.",
   "Fure a batata com um garfo e embrulhe no papel alumínio.", "Asse a duzentos graus por quarenta e cinco minutos e abra no meio.", "Recheie com requeijão, frango e muito queijo.",
   "Volte sem o papel, duzentos graus por cinco minutos, só pra gratinar.",
   "Batata macia e queijo puxando! Manda pra quem ama batata e " + S])
r("lombo-natal", "LOMBO DE NATAL QUE NÃO RESSECA!", "Lombo de Natal", "🍖",
  [("🍖", "Lombo suíno", "1 kg"), ("🍯", "Mel", "2 colheres"), ("🟡", "Mostarda", "2 colheres"), ("🧄", "Alho", "3 dentes"), ("🧂", "Sal", "a gosto")],
  ["Misture o mel, a mostarda, o alho e o sal", "Passe na carne e deixe 2 horas na geladeira", "Coloque no cesto com a gordura pra cima"], 180, 50, "Descanse 10 min antes de fatiar!",
  ["Lombo de Natal que não resseca? É na airfryer!",
   "Você precisa de um quilo de lombo suíno, duas colheres de mel, duas de mostarda, alho e sal.",
   "Misture o mel, a mostarda, o alho e o sal.", "Passe em toda a carne e deixe duas horas na geladeira.", "Coloque no cesto com a gordura pra cima.",
   "Cento e oitenta graus por cinquenta minutos. Confira se o centro está cozido e espere dez minutos pra fatiar.",
   "Dourado por fora e suculento por dentro! Salva pra sua ceia e " + S])
r("refeicao-completa", "ALMOÇO COMPLETO NUM CESTO SÓ!", "Almoço Completo", "🍽️",
  [("🍗", "Sobrecoxa sem osso", "4 unidades"), ("🥔", "Batata em cubos", "3 unidades"), ("🥕", "Cenoura", "1 unidade"), ("🧅", "Cebola", "1 unidade"), ("🌶️", "Páprica e sal", "a gosto")],
  ["Corte os legumes em cubos pequenos", "Tempere tudo com azeite, páprica e sal", "Legumes embaixo e o frango por cima"], 200, 30, "Mexa os legumes na metade!",
  ["Almoço completo num cesto só, e quase sem louça!",
   "Quatro sobrecoxas sem osso, três batatas, uma cenoura, uma cebola, páprica e sal.",
   "Corte os legumes em cubos pequenos.", "Tempere tudo com azeite, páprica e sal.", "Coloque os legumes embaixo e o frango por cima.",
   "Duzentos graus por trinta minutos, mexendo os legumes na metade do tempo.",
   "O caldinho do frango tempera os legumes! Salva pro almoço de amanhã e " + S])
r("pudim", "PUDIM NA AIRFRYER? DÁ CERTO SIM!", "Pudim", "🍮",
  [("🥫", "Leite condensado", "1 lata"), ("🥛", "Leite", "1 lata"), ("🥚", "Ovos", "3 unidades"), ("🍯", "Calda de caramelo", "meia xícara")],
  ["Bata o leite condensado, o leite e os ovos", "Despeje na forma já com o caramelo", "Cubra bem com papel alumínio"], 160, 45, "Gele 4 horas antes de virar!",
  ["Pudim na airfryer? Dá certo sim, e fica lisinho!",
   "Uma lata de leite condensado, a mesma medida de leite, três ovos e calda de caramelo.",
   "Bata o leite condensado, o leite e os ovos.", "Despeje numa forma pequena já com o caramelo.", "Cubra bem com papel alumínio.",
   "Cento e sessenta graus por quarenta e cinco minutos. Depois, quatro horas na geladeira.",
   "Desenforma e olha esse brilho! Manda pra quem ama pudim e " + S])
r("coxinha-sem-massa", "COXINHA SEM MASSA E SEM FRITURA!", "Coxinha sem Massa", "🍗",
  [("🍗", "Frango desfiado", "500 g"), ("🥛", "Requeijão", "3 colheres"), ("🥚", "Ovo batido", "1 unidade"), ("🍞", "Farinha de rosca", "1 xícara"), ("🧂", "Sal e cheiro-verde", "a gosto")],
  ["Misture o frango e o requeijão até dar liga", "Modele as coxinhas com as mãos", "Passe no ovo e na farinha de rosca"], 200, 12, "Borrife azeite pra dourar!",
  ["Coxinha sem massa e sem fritura, você precisa provar!",
   "Meio quilo de frango cozido e desfiado, três colheres de requeijão, um ovo, farinha de rosca e temperos.",
   "Misture o frango e o requeijão até dar liga.", "Modele as coxinhas com as mãos.", "Passe no ovo e depois na farinha de rosca.",
   "Duzentos graus por doze minutos, com um pouquinho de azeite por cima.",
   "É só recheio, do começo ao fim! Salva pra fazer depois e " + S])
r("pao-que-puxa-queijo", "O PÃO QUE PUXA QUEIJO!", "Pão Recheado", "🥖",
  [("🥖", "Pão italiano", "1 pequeno"), ("🧀", "Mussarela", "200 g"), ("🧈", "Manteiga", "2 colheres"), ("🥓", "Bacon frito", "meia xícara"), ("🌿", "Salsinha", "a gosto")],
  ["Corte o pão em xadrez sem ir até o fundo", "Encaixe o queijo e o bacon nos cortes", "Pincele a manteiga com a salsinha"], 170, 10, "Sirva na hora, bem quentinho!",
  ["Esse pão que puxa queijo some da mesa em dois minutos!",
   "Um pão italiano pequeno, duzentos gramas de mussarela, manteiga, bacon já frito e salsinha.",
   "Corte o pão em xadrez, sem ir até o fundo.", "Encaixe o queijo e o bacon nos cortes.", "Pincele a manteiga com a salsinha.",
   "Cento e setenta graus por dez minutos, até o queijo derreter todo.",
   "Puxa um pedaço e vem queijo junto! Marca quem vai dividir com você e " + S])
r("nuggets-caseiros", "NUNCA MAIS COMPRE NUGGETS!", "Nuggets Caseiros", "🍗",
  [("🍗", "Peito de frango", "500 g"), ("🥚", "Ovo", "1 unidade"), ("🍞", "Farinha de rosca", "1 xícara"), ("🧂", "Sal e alho", "a gosto")],
  ["Triture o frango com o sal e o alho", "Modele os nuggets com a mão molhada", "Passe no ovo e na farinha de rosca"], 200, 15, "Vire na metade do tempo!",
  ["Depois dessa receita, você nunca mais compra nuggets!",
   "Só quatro coisas: meio quilo de peito de frango, um ovo, farinha de rosca e temperos.",
   "Triture o frango com o sal e o alho.", "Modele os nuggets com a mão molhada, que não gruda.", "Passe no ovo e na farinha de rosca.",
   "Duzentos graus por quinze minutos, virando na metade do tempo.",
   "Crocante, e você sabe tudo que tem dentro! Salva pro lanche das crianças e " + S])
r("brownie", "BROWNIE MOLHADINHO NA AIRFRYER!", "Brownie", "🍫",
  [("🥚", "Ovos", "2 unidades"), ("🍫", "Chocolate em pó", "meia xícara"), ("🍚", "Açúcar", "meia xícara"), ("🧈", "Manteiga derretida", "100 g"), ("🌾", "Farinha de trigo", "meia xícara")],
  ["Misture os ovos, o açúcar e a manteiga", "Junte o chocolate e a farinha, sem bater", "Despeje numa forma pequena untada"], 160, 22, "O meio deve ficar úmido!",
  ["Brownie molhadinho na airfryer, com a casquinha perfeita!",
   "Dois ovos, meia xícara de chocolate em pó, meia de açúcar, cem gramas de manteiga e meia xícara de farinha.",
   "Misture os ovos, o açúcar e a manteiga derretida.", "Junte o chocolate e a farinha, sem bater muito.", "Despeje numa forma pequena untada.",
   "Cento e sessenta graus por vinte e dois minutos. O meio tem que ficar úmido.",
   "Espere esfriar um pouquinho e se joga! Manda pra quem é chocólatra e " + S])
r("espetinho-carne-moida", "ESPETINHO SEM CHURRASQUEIRA!", "Espetinho", "🍢",
  [("🥩", "Carne moída", "500 g"), ("🧅", "Cebola ralada", "1 unidade"), ("🌿", "Salsinha picada", "meia xícara"), ("🌶️", "Cominho", "1 colherzinha"), ("🧂", "Sal", "a gosto")],
  ["Misture a carne com todos os temperos", "Aperte a carne em volta dos palitos", "Arrume no cesto sem encostar"], 200, 15, "Molhe os palitos antes de usar!",
  ["Espetinho de carne moída, sem acender a churrasqueira!",
   "Meio quilo de carne moída, uma cebola ralada, salsinha picada, cominho e sal.",
   "Misture a carne com todos os temperos.", "Aperte bem a carne em volta dos palitos molhados.", "Arrume no cesto, sem encostar um no outro.",
   "Duzentos graus por quinze minutos, virando na metade, até cozinhar por dentro.",
   "Com limão por cima fica demais! Salva pro fim de semana e " + S])
r("bolinha-de-queijo", "BOLINHA DE QUEIJO QUE NÃO VAZA!", "Bolinha de Queijo", "🧀",
  [("🧀", "Mussarela ralada", "300 g"), ("🥚", "Ovos", "2 unidades"), ("🌾", "Farinha de trigo", "4 colheres"), ("🍞", "Farinha de rosca", "1 xícara")],
  ["Misture o queijo, um ovo e o trigo", "Faça bolinhas e passe no ovo e na farinha", "Deixe 30 minutos no congelador"], 200, 8, "O congelador evita que vaze!",
  ["Bolinha de queijo sem óleo, e com um truque pra não vazar!",
   "Trezentos gramas de mussarela ralada, dois ovos, quatro colheres de trigo e farinha de rosca.",
   "Misture o queijo, um ovo e a farinha de trigo.", "Faça bolinhas e passe no outro ovo e na farinha de rosca.", "Agora o truque: trinta minutos no congelador.",
   "Duzentos graus por oito minutos, direto do congelador.",
   "Crocante por fora e derretendo por dentro! Salva pra próxima festa e " + S])
r("torta-liquidificador", "TORTA DE LIQUIDIFICADOR NA AIRFRYER!", "Torta de Frango", "🥧",
  [("🥚", "Ovos", "3 unidades"), ("🥛", "Leite", "1 xícara"), ("🫒", "Óleo", "meia xícara"), ("🌾", "Farinha c/ fermento", "1 xíc. e meia"), ("🍗", "Frango refogado", "2 xícaras")],
  ["Bata os ovos, o leite, o óleo e a farinha", "Coloque metade da massa na forma untada", "Espalhe o frango e cubra com o resto"], 160, 35, "O palito tem que sair seco!",
  ["Torta de liquidificador na airfryer, e sem ligar o forno!",
   "Três ovos, uma xícara de leite, meia de óleo, uma xícara e meia de farinha com fermento e frango refogado.",
   "Bata os ovos, o leite, o óleo e a farinha.", "Coloque metade da massa numa forma untada.", "Espalhe o frango e cubra com o resto da massa.",
   "Cento e sessenta graus por trinta e cinco minutos, até o palito sair seco.",
   "Fofinha e bem recheada! Salva pro lanche da tarde e " + S])
r("camarao-alho", "CAMARÃO PRONTO EM 8 MINUTOS!", "Camarão ao Alho", "🍤",
  [("🍤", "Camarão limpo", "500 g"), ("🧄", "Alho picado", "4 dentes"), ("🫒", "Azeite", "2 colheres"), ("🍋", "Limão", "1 unidade"), ("🧂", "Sal", "a gosto")],
  ["Seque bem o camarão com papel", "Misture com o alho, o azeite e o sal", "Espalhe no cesto numa camada só"], 200, 8, "Passou do tempo, fica borrachudo!",
  ["Camarão pronto em oito minutos, com cara de restaurante!",
   "Meio quilo de camarão limpo, quatro dentes de alho, duas colheres de azeite, limão e sal.",
   "Seque bem o camarão com papel.", "Misture com o alho, o azeite e o sal.", "Espalhe no cesto, numa camada só.",
   "Duzentos graus por oito minutos. Se passar do tempo, fica borrachudo!",
   "Finaliza com limão e serve na hora! Salva pra virada do ano e " + S])
r("cookie", "COOKIE QUENTINHO EM 10 MINUTOS!", "Cookie", "🍪",
  [("🧈", "Manteiga mole", "100 g"), ("🟤", "Açúcar mascavo", "meia xícara"), ("🥚", "Ovo", "1 unidade"), ("🌾", "Farinha c/ fermento", "1 xíc. e meia"), ("🍫", "Gotas de chocolate", "1 xícara")],
  ["Misture a manteiga, o açúcar e o ovo", "Junte a farinha e o chocolate", "Faça bolinhas e coloque no papel manteiga"], 160, 10, "Sai mole e firma quando esfria!",
  ["Cookie quentinho em dez minutos, a qualquer hora!",
   "Cem gramas de manteiga, meia xícara de açúcar mascavo, um ovo, uma xícara e meia de farinha com fermento e gotas de chocolate.",
   "Misture a manteiga, o açúcar e o ovo.", "Junte a farinha e as gotas de chocolate.", "Faça bolinhas e coloque no papel manteiga, com espaço entre elas.",
   "Cento e sessenta graus por dez minutos. Ele sai mole e firma quando esfria.",
   "Casquinha por fora e macio por dentro! Manda pra quem faria agora e " + S])

# ---------------------------------------------------------------- TOP 3 (15)
top("top3-ceia", "3 ACOMPANHAMENTOS PRA CEIA DE NATAL", "🎄", "QUAL VAI PRA SUA CEIA?",
    [("🍍", "Abacaxi com canela", "Combina com as carnes", 200, 10), ("🫛", "Vagem com alho", "Verdinha e crocante", 190, 10), ("🥔", "Batata ao alecrim", "Cortada ao meio, com azeite", 200, 25)],
    n3("Três acompanhamentos pra ceia de Natal, todos na airfryer!",
       "abacaxi com canela. Duzentos graus por dez minutos, e combina com qualquer carne.",
       "vagem com alho. Cento e noventa graus por dez minutos, verdinha e crocante.",
       "batata ao alecrim! Cortada ao meio, duzentos graus por vinte e cinco minutos.",
       "Qual deles vai pra sua ceia? Comenta aqui embaixo e " + S))
top("top3-voce-nao-sabia", "3 COISAS QUE VOCÊ NÃO SABIA QUE A AIRFRYER FAZ", "🤯", "QUAL TE SURPREENDEU?",
    [("🧄", "Alho assado", "No alumínio, vira um creme", 180, 25), ("🥚", "Ovo cozido", "Sem água e sem panela", 140, 15), ("🍰", "Bolo fofinho", "Numa forma pequena", 160, 30)],
    n3("Três coisas que você não sabia que a airfryer faz!",
       "alho assado no papel alumínio. Cento e oitenta graus por vinte e cinco minutos, e vira um creme.",
       "ovo cozido sem água! Cento e quarenta graus por quinze minutos, e depois água gelada.",
       "bolo fofinho! Numa forma pequena, cento e sessenta graus por trinta minutos.",
       "Qual delas te surpreendeu? Comenta aqui embaixo e " + S))
top("top3-pao-velho", "NÃO JOGUE FORA O PÃO VELHO!", "🍞", "QUAL VOCÊ VAI TESTAR?",
    [("🥗", "Croutons", "Cubinhos com azeite e ervas", 180, 6), ("🧄", "Torradinha de alho", "Fatias finas com manteiga", 170, 6), ("🍕", "Pão pizza", "Molho, queijo e orégano", 180, 6)],
    n3("Não jogue fora o pão velho! Olha o que dá pra fazer.",
       "croutons com azeite e ervas. Cento e oitenta graus por seis minutos.",
       "torradinha de alho, em fatias finas. Cento e setenta graus por seis minutos.",
       "pão pizza! Molho, queijo e orégano, cento e oitenta graus por seis minutos.",
       "Qual você vai testar primeiro? Comenta aqui embaixo e " + S))
top("top3-doces-natal", "3 DOCES DE NATAL NA AIRFRYER", "🎅", "QUAL É O SEU PREFERIDO?",
    [("🍞", "Panetone tostado", "Fatia quente e crocante", 160, 4), ("🍌", "Banana com canela", "Cortada ao meio, com mel", 180, 8), ("🍪", "Biscoito de canela", "Perfuma a casa inteira", 160, 10)],
    n3("Três doces de Natal pra fazer na airfryer!",
       "panetone tostado. Cento e sessenta graus por quatro minutos, e ele vira outra coisa!",
       "banana com mel e canela. Cento e oitenta graus por oito minutos.",
       "biscoito de canela! Cento e sessenta graus por dez minutos, e perfuma a casa inteira.",
       "Qual é o seu preferido? Comenta aqui embaixo e " + S))
top("top3-jantar-sem-tempo", "SÓ TEM 15 MINUTOS PRO JANTAR?", "⏰", "QUAL VAI SER HOJE?",
    [("🐟", "Tilápia com limão", "Filés finos, bem secos", 200, 12), ("🍗", "Frango em cubos", "Com páprica e alho", 200, 15), ("🥟", "Pastel assado", "Massa pronta e recheio a gosto", 190, 10)],
    n3("Só tem quinze minutos pro jantar? Essas três resolvem!",
       "tilápia com limão. Duzentos graus por doze minutos.",
       "frango em cubos com páprica e alho. Duzentos graus por quinze minutos.",
       "pastel assado com massa pronta! Cento e noventa graus por dez minutos.",
       "Qual vai ser o jantar de hoje? Comenta aqui embaixo e " + S))
top("top3-proteina", "3 JANTARES CHEIOS DE PROTEÍNA", "💪", "QUAL ENTRA NA SUA DIETA?",
    [("🐟", "Bolinho de atum", "Atum, ovo e aveia", 200, 12), ("🍗", "Tirinhas de frango", "Com limão e páprica", 200, 14), ("🍔", "Hambúrguer magro", "De patinho, bem passado", 200, 14)],
    n3("Três jantares cheios de proteína e sem fritura!",
       "bolinho de atum, com ovo e aveia. Duzentos graus por doze minutos.",
       "tirinhas de frango com limão. Duzentos graus por catorze minutos.",
       "hambúrguer de patinho! Duzentos graus por catorze minutos, virando na metade.",
       "Qual entra na sua dieta? Comenta aqui embaixo e " + S))
top("top3-tres-ingredientes", "3 RECEITAS COM SÓ 3 INGREDIENTES", "🤩", "QUAL VOCÊ FAZ HOJE?",
    [("🍌", "Biscoito de banana", "Banana, aveia e canela", 170, 12), ("🍗", "Croquete de frango", "Frango, requeijão e farinha", 200, 12), ("🥯", "Pãozinho de iogurte", "Farinha c/ fermento, iogurte, sal", 180, 12)],
    n3("Três receitas com só três ingredientes cada!",
       "biscoito de banana, aveia e canela. Cento e setenta graus por doze minutos.",
       "croquete de frango, requeijão e farinha de rosca. Duzentos graus por doze minutos.",
       "pãozinho de iogurte! Farinha com fermento, iogurte e sal, cento e oitenta graus por doze minutos.",
       "Qual você faz hoje? Comenta aqui embaixo e " + S))
top("top3-batatas", "3 BATATAS MELHORES QUE A FRITA", "🥔", "QUAL GANHOU DA FRITA?",
    [("🍘", "Chips de batata", "Fatias bem fininhas e secas", 160, 18), ("🥔", "Batata em gomos", "Com casca e páprica", 200, 22), ("🧀", "Batata esmagada", "Cozida, amassada e com queijo", 200, 15)],
    n3("Três batatas melhores que a batata frita!",
       "chips, em fatias bem fininhas. Cento e sessenta graus por dezoito minutos.",
       "batata em gomos, com casca e páprica. Duzentos graus por vinte e dois minutos.",
       "batata esmagada! Cozinha, amassa, cobre com queijo, e duzentos graus por quinze minutos.",
       "Qual delas ganha da batata frita? Comenta aqui embaixo e " + S))
top("top3-cafe-da-manha", "3 CAFÉS DA MANHÃ SEM SUJAR PANELA", "☕", "QUAL É PRA AMANHÃ?",
    [("🥣", "Granola caseira", "Aveia, mel e castanhas", 150, 12), ("🍞", "Pão na chapa", "Com manteiga, sem chapa!", 180, 4), ("🧀", "Pão gratinado", "Queijo dourado por cima", 180, 6)],
    n3("Três cafés da manhã sem sujar nenhuma panela!",
       "granola caseira. Cento e cinquenta graus por doze minutos, mexendo na metade.",
       "pão na chapa, sem chapa! Com manteiga, cento e oitenta graus por quatro minutos.",
       "pão gratinado com queijo! Cento e oitenta graus por seis minutos.",
       "Qual você vai fazer amanhã? Comenta aqui embaixo e " + S))
top("top3-frango", "ENJOOU DE FRANGO? VEJA ISSO!", "🍗", "QUAL VOCÊ COMERIA AGORA?",
    [("🍋", "Com mel e limão", "Sobrecoxa sem osso", 200, 20), ("🌽", "Com flocos de milho", "Tirinhas supercrocantes", 200, 14), ("🔥", "Asinha barbecue", "Molho só nos 5 min finais", 200, 25)],
    n3("Enjoou de frango? Então veja essas três ideias!",
       "sobrecoxa sem osso com mel e limão. Duzentos graus por vinte minutos.",
       "tirinhas com flocos de milho. Duzentos graus por catorze minutos, muito crocantes!",
       "asinha com barbecue! Duzentos graus por vinte e cinco minutos, com o molho só no final.",
       "Qual você comeria agora? Comenta aqui embaixo e " + S))
top("top3-truques", "3 TRUQUES DE AIRFRYER QUE POUCA GENTE USA", "🤫", "VOCÊ JÁ CONHECIA?",
    [("🍞", "Farinha de rosca", "Seque o pão e triture", 150, 10), ("🍟", "Batata murcha", "Volta a ficar crocante", 200, 4), ("🥖", "Pão de ontem", "Borrife água antes", 180, 3)],
    n3("Três truques de airfryer que pouca gente usa!",
       "seque pão velho e faça farinha de rosca. Cento e cinquenta graus por dez minutos, e tritura.",
       "recupere a batata murcha do delivery. Duzentos graus por quatro minutos.",
       "pão de ontem com cara de novo! Borrife água, e cento e oitenta graus por três minutos.",
       "Você já conhecia algum? Comenta aqui embaixo e " + S))
top("top3-baratas", "GOSTOSO, RÁPIDO E BARATO!", "💰", "QUAL VOCÊ FARIA EM CASA?",
    [("🥔", "Casca de batata", "Bem lavada, vira petisco", 180, 10), ("🍅", "Ovo no tomate", "Asse até a clara firmar", 170, 14), ("🐟", "Sardinha empanada", "Com farinha de milho", 200, 14)],
    n3("Três receitas gostosas, rápidas e baratas!",
       "casca de batata bem lavada, que vira petisco. Cento e oitenta graus por dez minutos.",
       "ovo dentro do tomate. Cento e setenta graus por catorze minutos, até a clara firmar.",
       "sardinha empanada na farinha de milho! Duzentos graus por catorze minutos.",
       "Qual você faria aí na sua casa? Comenta aqui embaixo e " + S))
top("top3-queijo", "SE VOCÊ AMA QUEIJO, VEJA ISSO!", "🧀", "QUAL VOCÊ DEVORAVA?",
    [("🍅", "Tomate com queijo", "Recheado e gratinado", 180, 8), ("🍘", "Chips de parmesão", "Montinhos no papel manteiga", 180, 5), ("🧀", "Provolone empanado", "Congele 30 min antes", 200, 6)],
    n3("Se você ama queijo, não veja esse vídeo com fome!",
       "tomate recheado com queijo. Cento e oitenta graus por oito minutos.",
       "chips de parmesão, no papel manteiga. Cento e oitenta graus por cinco minutos.",
       "provolone empanado! Congele trinta minutos, e depois duzentos graus por seis minutos.",
       "Qual você devorava agora? Comenta aqui embaixo e " + S))
top("top3-virada", "3 PETISCOS PRA VIRADA DO ANO", "🎆", "QUAL VAI PRA SUA FESTA?",
    [("🐟", "Bolinho de bacalhau", "Com um fio de azeite", 200, 14), ("🍤", "Camarão empanado", "Vire na metade do tempo", 200, 9), ("🧀", "Dadinho de tapioca", "Com geleia de pimenta", 200, 15)],
    n3("Três petiscos pra virada do ano, sem passar a festa no fogão!",
       "bolinho de bacalhau. Duzentos graus por catorze minutos, com um fio de azeite.",
       "camarão empanado. Duzentos graus por nove minutos, virando na metade.",
       "dadinho de tapioca com geleia de pimenta! Duzentos graus por quinze minutos.",
       "Qual vai pra sua festa? Comenta aqui embaixo e " + S))
top("top3-ano-leve", "COMECE O ANO COMENDO MELHOR!", "🥗", "QUAL VOCÊ FAZ PRIMEIRO?",
    [("🥬", "Chips de couve", "Folhas bem secas", 150, 6), ("🥒", "Palitos de abobrinha", "Com parmesão e farinha", 200, 12), ("🍗", "Frango com legumes", "Tudo junto no cesto", 200, 20)],
    n3("Comece o ano comendo melhor, com essas três ideias!",
       "chips de couve. Cento e cinquenta graus por seis minutos, com as folhas bem secas.",
       "palitos de abobrinha com parmesão. Duzentos graus por doze minutos.",
       "frango em cubos com legumes, tudo junto! Duzentos graus por vinte minutos.",
       "Qual você faz primeiro no ano novo? Comenta aqui embaixo e " + S))

# ---------------------------------------------------------------- ANTES x DEPOIS (6)
ad("antes-depois-frango-inteiro", "FRANGO INTEIRO DOURADO!", "🍗", "Frango pequeno, seco e temperado", "Pele dourada e crocante!", 180, 60, "Comece com o peito pra baixo!",
   ["Frango inteiro na airfryer? Olha como ele fica!",
    "Antes: um frango pequeno, bem seco, com azeite, alho e páprica.",
    "Cento e oitenta graus por sessenta minutos, virando na metade. Só sirva sem nenhuma parte rosada.",
    "Depois: pele dourada e crocante, e carne suculenta!", "Salva pra ceia e " + S])
ad("antes-depois-milho", "MILHO ASSADO COM GOSTO DE PRAIA!", "🌽", "Espiga com manteiga e sal", "Tostadinho e macio!", 200, 15, "Vire as espigas na metade!",
   ["Milho assado com gosto de praia, sem sair de casa!",
    "Antes: a espiga crua, com manteiga e sal.",
    "Duzentos graus por quinze minutos, virando na metade do tempo.",
    "Depois: tostadinho por fora e macio por dentro!", "Manda pra quem ama milho e " + S])
ad("antes-depois-panceta", "PANCETA QUE FAZ CREC!", "🥓", "Panceta em cubos, seca e com sal", "Pele super crocante!", 200, 40, "Escorra a gordura na metade!",
   ["Panceta na airfryer, daquelas que fazem crec!",
    "Antes: panceta crua em cubos, bem seca e temperada com sal.",
    "Duzentos graus por quarenta minutos, escorrendo a gordura na metade do tempo.",
    "Depois: a pele estoura e fica super crocante!", "Salva pro churrasco e " + S])
ad("antes-depois-queijo-coalho", "QUEIJO COALHO SEM CHURRASQUEIRA!", "🧀", "Espetinho direto da geladeira", "Dourado, sem derreter!", 200, 8, "Finalize com mel e orégano!",
   ["Queijo coalho sem churrasqueira? Olha isso!",
    "Antes: o espetinho de queijo coalho, direto da geladeira.",
    "Duzentos graus por oito minutos, virando na metade do tempo.",
    "Depois: dourado por fora e macio por dentro, sem derreter!", "Salva pro fim de semana e " + S])
ad("antes-depois-amendoim", "AMENDOIM TORRADO SEM PANELA!", "🥜", "Amendoim cru, azeite e sal", "Torradinho e crocante!", 160, 12, "Agite o cesto a cada 4 minutos!",
   ["Amendoim torrado sem ficar mexendo panela!",
    "Antes: amendoim cru, com um fio de azeite e sal.",
    "Cento e sessenta graus por doze minutos, agitando o cesto a cada quatro minutos.",
    "Depois: torradinho, e fica ainda mais crocante quando esfria!", "Salva pro próximo filme e " + S])
ad("antes-depois-nhoque", "NÃO COZINHE O NHOQUE, FAÇA ISSO!", "🥔", "Nhoque pronto, azeite e queijo", "Crocante e macio dentro!", 200, 14, "Sirva com molho de tomate!",
   ["Não cozinhe o nhoque! Faça isso na airfryer.",
    "Antes: nhoque pronto de pacote, com azeite e queijo ralado.",
    "Duzentos graus por catorze minutos, agitando na metade do tempo.",
    "Depois: crocante por fora e macio por dentro, perfeito pra petiscar!", "Salva essa ideia e " + S])

# ---------------------------------------------------------------- ERROS (13)
erro("erros-ceia", "3 ERROS QUE ESTRAGAM SUA CEIA", "🎄",
     [("⏰", "Deixar tudo pra última hora", "Adiante e só aqueça na hora"), ("🧺", "Lotar o cesto pra ir rápido", "Asse em duas levas"), ("🍗", "Servir a ave sem conferir", "Corte e veja: nada rosado")],
     e3("Três erros que estragam a sua ceia na airfryer!",
        "deixar tudo pra última hora. O certo é adiantar e só aquecer na hora de servir.",
        "lotar o cesto pra ir mais rápido. O certo é assar em duas levas.",
        "servir a ave sem conferir. O certo é cortar e ver se não tem nada rosado por dentro.",
        "Salva antes do Natal e manda pra quem vai cozinhar! E " + S))
erro("erros-papel", "CUIDADO COM O PAPEL NA AIRFRYER!", "📄",
     [("💨", "Papel solto no cesto vazio", "Só com comida em cima"), ("🧺", "Tampar todos os furos", "Deixe o ar passar dos lados"), ("📰", "Usar qualquer papel", "Papel manteiga pra forno")],
     e3("Cuidado com o papel na airfryer! Veja esses três erros.",
        "colocar o papel solto no cesto vazio. O certo é só usar com comida em cima, porque ele voa.",
        "tampar todos os furos do cesto. O certo é deixar o ar passar dos lados.",
        "usar qualquer papel. O certo é papel manteiga próprio pra forno.",
        "Manda pra alguém que usa papel na airfryer! E " + S))
erro("erros-so-batata", "PARE DE USAR A AIRFRYER SÓ PRA BATATA!", "🛑",
     [("🍟", "Achar que é só pra batata", "Faça pão, carne e legumes"), ("🔥", "Ligar o forno pra pouca coisa", "Use a airfryer: aquece rápido"), ("🍰", "Nunca testar um doce", "Comece por cookie ou bolo")],
     e3("Pare de usar a airfryer só pra batata!",
        "achar que ela só serve pra batata. O certo é usar pra pão, carne, peixe e legumes.",
        "ligar o forno pra pouca comida. O certo é usar a airfryer, que aquece bem mais rápido.",
        "nunca testar um doce. O certo é começar por um cookie ou um bolo pequeno.",
        "Manda pra quem só faz batata! E " + S))
erro("erros-temperatura", "VOCÊ USA 200 GRAUS PRA TUDO?", "🔥",
     [("🍰", "Usar 200°C pra tudo", "Bolos e doces: 160°C"), ("⏰", "Confiar só no tempo", "Olhe antes de acabar"), ("🧊", "Começar com ela fria", "Aqueça 3 minutos antes")],
     e3("Você usa duzentos graus pra tudo? Então olha isso!",
        "usar duzentos graus pra tudo. O certo é assar bolos e doces a cento e sessenta.",
        "confiar só no tempo da receita. O certo é olhar antes de acabar, porque cada airfryer é diferente.",
        "começar com ela fria. O certo é aquecer por três minutos antes.",
        "Salva pra não esquecer e manda pra quem tem airfryer! E " + S))
erro("erros-conta-luz", "3 ERROS QUE GASTAM MAIS ENERGIA", "💡",
     [("🔥", "Aquecer por 10 minutos", "Três minutos já bastam"), ("🚪", "Abrir a gaveta toda hora", "Abra só na metade"), ("🍟", "Ligar pra fazer pouquinho", "Asse mais coisas em seguida")],
     e3("Três erros que fazem sua airfryer gastar mais energia!",
        "aquecer por dez minutos antes. O certo é só três minutos.",
        "abrir a gaveta toda hora. O certo é abrir só na metade do tempo.",
        "ligar pra fazer um pouquinho de cada vez. O certo é aproveitar e assar mais coisas em seguida.",
        "Manda pra quem paga a conta de luz! E " + S))
erro("erros-empanado", "SEU EMPANADO FICA MOLE?", "🍤",
     [("💧", "Empanar a carne molhada", "Seque com papel antes"), ("🫒", "Não usar nada de óleo", "Borrife um pouco de azeite"), ("🤲", "Só jogar a farinha por cima", "Aperte bem com as mãos")],
     e3("Seu empanado fica mole na airfryer? Deve ser um desses erros!",
        "empanar a carne molhada. O certo é secar com papel antes.",
        "não usar nada de óleo. O certo é borrifar um pouquinho de azeite.",
        "só jogar a farinha por cima. O certo é apertar bem com as mãos.",
        "Salva pro próximo empanado e manda pra alguém! E " + S))
erro("erros-fumaca", "SUA AIRFRYER SOLTA FUMAÇA?", "💨",
     [("🧽", "Gordura velha no fundo", "Lave a gaveta após o uso"), ("🥓", "Esquecer a carne gorda lá", "Escorra a gordura na metade"), ("🫒", "Encharcar de óleo", "Um fio de azeite basta")],
     e3("Sua airfryer solta fumaça? Olha o que pode ser!",
        "deixar gordura velha no fundo. O certo é lavar a gaveta depois de cada uso.",
        "esquecer a carne gorda assando. O certo é escorrer a gordura na metade do tempo.",
        "encharcar a comida de óleo. O certo é só um fio de azeite.",
        "Salva esse vídeo e manda pra quem passa por isso! E " + S))
erro("erros-peixe", "POR QUE SEU PEIXE DESMANCHA?", "🐟",
     [("💧", "Colocar o peixe molhado", "Seque bem os dois lados"), ("🔄", "Virar toda hora", "Vire uma vez só, ou nenhuma"), ("🧺", "Cesto sem untar", "Passe azeite no cesto antes")],
     e3("Por que seu peixe desmancha na airfryer?",
        "colocar o peixe molhado. O certo é secar bem os dois lados.",
        "ficar virando toda hora. O certo é virar uma vez só, ou nem virar.",
        "não untar o cesto. O certo é passar um pouco de azeite antes.",
        "Salva pro próximo peixe e manda pra alguém! E " + S))
erro("erros-legumes", "LEGUME MOLE? NUNCA MAIS!", "🥦",
     [("🔪", "Cada pedaço de um tamanho", "Corte todos iguais"), ("💦", "Lavar e assar na hora", "Seque muito bem antes"), ("🥕", "Misturar duros e macios", "Cenoura antes, abobrinha depois")],
     e3("Legume mole na airfryer? Nunca mais!",
        "cortar cada pedaço de um tamanho. O certo é deixar todos iguais.",
        "lavar e colocar na hora. O certo é secar muito bem antes.",
        "misturar duros e macios. O certo é começar com a cenoura e colocar a abobrinha depois.",
        "Salva pro almoço de amanhã e manda pra alguém! E " + S))
erro("erros-bolo", "SEU BOLO QUEIMA E FICA CRU DENTRO?", "🍰",
     [("🔥", "Assar em temperatura alta", "Use 160°C, sem pressa"), ("🥣", "Encher a forma até a borda", "Só até a metade"), ("👀", "Abrir antes da hora", "Espere uns 20 minutos")],
     e3("Seu bolo queima por fora e fica cru por dentro?",
        "assar com a temperatura alta. O certo é cento e sessenta graus, sem pressa.",
        "encher a forma até a borda. O certo é colocar massa só até a metade.",
        "abrir antes da hora. O certo é esperar uns vinte minutos.",
        "Salva pro próximo bolo e manda pra alguém! E " + S))
erro("erros-queijo", "SEU QUEIJO EMPANADO VAZA TODO?", "🧀",
     [("🧊", "Empanar e assar na hora", "Congele 30 minutos antes"), ("🍞", "Empanar uma vez só", "Empane duas vezes"), ("⏰", "Deixar tempo demais", "De 6 a 8 minutos e tira")],
     e3("Seu queijo empanado vaza todo na airfryer?",
        "empanar e assar na hora. O certo é congelar por trinta minutos antes.",
        "empanar uma vez só. O certo é passar duas vezes no ovo e na farinha.",
        "deixar tempo demais. O certo é de seis a oito minutos, e tirar logo.",
        "Salva essa dica e manda pra quem ama queijo! E " + S))
erro("erros-comprar", "NÃO COMPRE AIRFRYER ANTES DE VER ISSO!", "🛒",
     [("💸", "Olhar só o preço", "Compare litros e potência"), ("👪", "Pequena pra família grande", "4 pessoas: 4 litros ou mais"), ("🔌", "Esquecer a voltagem", "Confira: 110 ou 220 volts")],
     e3("Não compre uma airfryer antes de ver isso!",
        "olhar só o preço. O certo é comparar também os litros e a potência.",
        "comprar uma pequena pra família grande. O certo, pra quatro pessoas, é quatro litros ou mais.",
        "esquecer a voltagem. O certo é conferir se é a mesma da sua casa.",
        "Manda pra quem tá querendo comprar uma! E " + S))
erro("erros-vida-util", "3 ERROS QUE ACABAM COM SUA AIRFRYER", "😱",
     [("🧱", "Encostar ela na parede", "Deixe 10 cm livres atrás"), ("🍴", "Garfo de metal no cesto", "Use silicone ou madeira"), ("💧", "Guardar ainda úmida", "Seque tudo antes")],
     e3("Três erros que acabam com a sua airfryer!",
        "usar ela encostada na parede. O certo é deixar uns dez centímetros livres atrás.",
        "usar garfo de metal no cesto. O certo é silicone ou madeira, que não risca.",
        "guardar ainda úmida. O certo é secar tudo antes.",
        "Salva esse vídeo e manda pra quem tem airfryer! E " + S))

# Natal primeiro: o lote entra no ar em 21/12 à noite (ceia precisa sair até 23/12)
R.insert(1, R.pop(4))
T.insert(1, T.pop(3))

for nome, vids in [("receita", R), ("top3", T), ("antesdepois", A), ("dica", D)]:
    (P / f"{nome}.json").write_text(json.dumps(dict(modelo=nome, videos=vids), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(nome, len(vids))
