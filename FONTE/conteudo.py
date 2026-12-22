"""Textos fixos das páginas (os artigos do blog ficam em artigos.py)."""

FASES = [  # (rótulo, título, texto curto da home, texto da página de história, imagem, alt)
    ("2017", "A garagem", "Uma cadeira lilás, uma poltrona para a espera e um cavalete na calçada. Na faixa, o nome: Digão Cortes.",
     "Toldo azul, porta de aço levantada e uma cadeira lilás no canto. Quem chegava esperava numa poltrona de casa. Na faixa sobre a porta, o nome que o bairro já conhecia: Digão Cortes. No cavalete da calçada, a tabela escrita à mão.", "antes", "Garagem da barbearia Digão Cortes em 2017, com faixa roxa, toldo azul e uma cadeira de barbeiro"),
    ("Depois", "O mural de giz", "A parede do fundo ganhou uma caveira de barbeiro desenhada a giz, e os azulejos encheram de quadros.",
     "O espaço era o mesmo, mas começou a ter cara. A parede do fundo virou um quadro-negro com uma caveira de barbeiro desenhada a giz e o nome Digão Corte's numa fita. Vieram os quadros, as prateleiras e a cadeira preta.", "mural", "Garagem com mural de giz do Digão Corte's na parede do fundo e quadros nos azulejos"),
    ("Mais tarde", "A porta da caveira", "O desenho saiu da parede e foi para a porta de aço. Mesmo fechada, a barbearia já se apresentava.",
     "A caveira saiu da parede do fundo e foi para a porta de aço, com Barbearia escrito em cima e o poste listrado pintado nas colunas. Mesmo com a porta baixada, quem passava sabia onde estava.", "porta-caveira", "Porta de aço preta com caveira de barbeiro grafitada e o nome Digão Corte's"),
    ("2027", "Fiaiz Barbershop", "Vidro no lugar do aço, luz de ponta a ponta e o sobrenome do dono na placa. No mesmo endereço.",
     "A fachada ficou preta e a porta de aço deu lugar ao vidro. Por dentro, piso de madeira, cadeiras de barbeiro em couro preto, espelhos iluminados e a luz em zigue-zague no teto. Na placa, o sobrenome do dono: Fiaiz. O endereço e o telefone são os mesmos da primeira faixa.", "depois", "Fachada atual da Fiaiz Barbershop, preta, com placa iluminada e porta de vidro"),
]

COMPARA = [("Porta de aço de garagem", "Fachada de vidro"), ("Uma cadeira lilás", "Fileira de cadeiras de couro"), ("Espera na poltrona", "Hora marcada pelo celular"), ("Tabela escrita à mão", "Preço e duração na agenda"), ("Mesmo endereço", "Mesmo endereço")]

# Galeria: um cliente diferente por foto, sem nome de serviço
GALERIA = [(f"c{i:02d}", a) for i, a in enumerate((
    "Cliente de perfil com o cabelo penteado para trás", "Cliente deitado na cadeira com a barba cheia finalizada", "Cliente de costas com o topo cacheado",
    "Cabelo penteado com o pente fino", "Barba preta com contorno marcado", "Cabelo claro visto de costas",
    "Cliente de perfil com as laterais em degradê", "Acabamento da nuca sendo feito na máquina", "Cabelo liso visto de costas",
    "Barba curta alinhada", "Cabelo ondulado mais comprido", "Finalização com secador"), 1)]

DIFERENCIAIS = [  # (imagem, alt, título, texto)
    ("digao-placa", "Digão escrevendo o nome do cliente na plaquinha de boas-vindas", "Seu nome na plaquinha", "O atendimento começa pelo seu nome, escrito à mão na plaquinha de boas-vindas da bancada."),
    ("digao-toalha", "Digão atendendo um cliente com toalha quente no rosto", "Barba com toalha quente", "Cadeira deitada, toalha, navalha, massagem e balm. A barboterapia tem 40 minutos só para ela."),
    ("interior-v", "Interior da Fiaiz com as cadeiras de couro e a luz no teto", "Espaço para ficar à vontade", "Cadeiras de couro, Wi-Fi, estacionamento e acesso para PCD. O pet também pode vir."),
    ("prateleira", "Prateleira de produtos da Fiaiz com pomadas e cosméticos", "O cuidado continua em casa", "Pomada, cera e shampoo na prateleira, com orientação para usar do jeito certo no seu cabelo."),
]

FAQ = [
    ("Preciso marcar horário?", "Marcar é o melhor caminho: você escolhe o serviço, vê o preço e a duração e garante a cadeira. Se quiser saber de um encaixe no mesmo dia, pergunte pelo WhatsApp."),
    ("Consigo cortar com o Digão?", "Procure o nome dele na agenda ao escolher o horário. Se não aparecer no dia que você quer, tente outra data ou pergunte pelo WhatsApp."),
    ("Quanto custa o corte?", "O corte custa R$ 45 e leva cerca de 40 minutos. Com barboterapia, os dois saem por R$ 75. A tabela completa está na página de serviços, e o valor que vale é o que aparece na agenda na hora de marcar."),
    ("A barbearia abre no domingo?", "Abre, das 8h às 12h. De terça a sexta o horário é das 9h às 19h, e no sábado, das 8h às 19h. Segunda fica fechada."),
    ("Tem onde parar o carro?", "Tem estacionamento. O endereço é Avenida do Contorno, 416, no Jardim Normandia, perto da sede do Nova Cidade."),
    ("Aceita cartão?", "Aceita cartão de crédito. O espaço também tem Wi-Fi, acesso para PCD e recebe pets."),
]

PAGINAS = [  # páginas de serviço
    dict(slug="corte-masculino", nome="Corte masculino", titulo="Corte masculino nos Pimentas, Guarulhos | Fiaiz", desc="Corte masculino na Fiaiz Barbershop, no Jardim Normandia, região dos Pimentas. Social, taper, low, mid ou high fade, a partir de R$ 45. Agende online.",
         h1="Corte masculino com conversa antes da máquina", lead="Social, taper, fade ou só a manutenção das laterais. O corte começa pelo que você quer mudar e pelo tempo que tem para cuidar dele em casa.", img="digao-corte", alt="Digão cortando o cabelo de um cliente visto de costas",
         ids=[2941760, 2941846, 3557882, 2941763, 3353334, 3435195],
         corpo=[("Como o corte é decidido", "Leve uma foto se tiver. Ela mostra em segundos o que é difícil explicar em palavras: altura do degradê, tamanho do topo, para que lado o cabelo cai. A partir daí entram o formato do rosto, o redemoinho e a entrada, que mudam o que funciona em cada cabeça."),
                ("O que muda entre social e fade", "No social, a lateral fica curta por igual e o crescimento quase não aparece. No fade, a lateral vai da pele ao cabelo em poucos centímetros. O efeito é mais marcado e o retoque vem antes, em geral entre duas e três semanas.")],
         faq=[("Quanto tempo leva?", "Cerca de 40 minutos para o corte completo."), ("Dá para fazer só a lateral?", "Dá. O corte lateral parcial custa R$ 30 e segura o visual até o próximo corte completo."), ("Vocês cortam cabelo cacheado?", "Cortam. A finalização de cachos pode entrar no mesmo horário por mais R$ 15.")], posts=["low-mid-high-fade-diferenca", "de-quanto-em-quanto-tempo-cortar-cabelo", "corte-para-cada-formato-de-rosto"]),
    dict(slug="barba-e-barboterapia", nome="Barba e barboterapia", titulo="Barba e barboterapia em Guarulhos | Fiaiz Barbershop", desc="Barboterapia com toalha quente, navalha e massagem na região dos Pimentas, em Guarulhos. Barba premium por R$ 45 e barba básica por R$ 35. Agende online.",
         h1="Barba com toalha quente e navalha", lead="A barboterapia é a barba sem pressa: calor, desenho, navalha, massagem e balm. Quarenta minutos de cadeira deitada.", img="digao-toalha", alt="Digão atendendo um cliente com toalha quente no rosto",
         ids=[2941761, 2941849, 3249712, 3249708, 3443260, 3443261],
         corpo=[("Barba básica ou barboterapia?", "A básica resolve aparo e contorno em meia hora. A barboterapia acrescenta toalha quente, produtos de cuidado, massagem relaxante e finalização com balm e escova. Quem sente a pele repuxar depois da navalha costuma perceber a diferença."),
                ("Com corte sai melhor", "Corte e barboterapia separados somam R$ 90. No combo, os dois ficam por R$ 75 e cabem numa visita de 1h15.")],
         faq=[("Barboterapia dói?", "Não. A toalha quente amolece o fio antes da navalha, e isso deixa a passada mais confortável."), ("Tenho falhas na barba. Adianta?", "O desenho certo disfarça parte das falhas. Para reforçar o contorno, existe a pigmentação, que custa R$ 35."), ("De quanto em quanto tempo voltar?", "Para manter o contorno, entre dez e quinze dias. Barba cheia aguenta mais.")], posts=["barboterapia-o-que-e", "como-cuidar-da-barba-em-casa", "quanto-custa-corte-masculino-em-guarulhos"]),
    dict(slug="higienizacao-facial", nome="Higienização facial", titulo="Higienização facial masculina em Guarulhos | Fiaiz", desc="Limpeza de pele masculina na Fiaiz Barbershop, região dos Pimentas, em Guarulhos. R$ 40 em 35 minutos, ou R$ 80 com o corte. Agende online.",
         h1="Pele limpa no mesmo horário do corte", lead="A higienização facial remove a oleosidade e ajuda a desobstruir os poros. Trinta e cinco minutos, sem sair da cadeira.", img="c-mascara", alt="Máscara preta aplicada com pincel no rosto de um cliente",
         ids=[2942492, 3493969, 3228219, 3411556],
         corpo=[("Para quem faz sentido", "Para quem tem a testa e o nariz brilhando no meio do dia, para quem usa boné ou capacete e para quem faz a barba com frequência. É um cuidado de limpeza, e não um tratamento médico: acne inflamada, manchas e feridas são assunto de dermatologista."),
                ("Depois de sair", "Evite sol forte e produto com álcool no mesmo dia. Hidratante leve e protetor solar mantêm o resultado por mais tempo.")],
         faq=[("Serve para qualquer pele?", "Avise antes se a sua pele é sensível, se tem alergia ou se usa ácido. Se houver ferida ou irritação, o melhor é esperar melhorar."), ("Pode fazer junto com a barba?", "Pode. Marque os serviços em sequência ou pergunte pelo WhatsApp qual ordem funciona melhor.")], posts=["higienizacao-facial-masculina", "barboterapia-o-que-e", "depilacao-de-nariz-e-orelha"]),
    dict(slug="luzes-e-platinado", nome="Luzes e platinado", titulo="Luzes e platinado masculino em Guarulhos | Fiaiz", desc="Luzes masculinas por R$ 100 e platinado a partir de R$ 150 na Fiaiz Barbershop, região dos Pimentas, em Guarulhos. Veja a duração e agende online.",
         h1="Luzes e platinado com tempo para fazer direito", lead="Clarear o cabelo pede agenda e conversa. Aqui você já sabe quanto custa e quanto tempo reservar antes de sair de casa.", img="c06", alt="Cabelo platinado visto de costas durante o atendimento",
         ids=[2941796, 2941855, 2941794, 3583042, 2941787],
         corpo=[("Luzes ou platinado?", "As luzes clareiam mechas e deixam a raiz natural aparecer. O crescimento incomoda menos. O platinado clareia tudo, dá mais impacto e pede retoque de raiz em poucas semanas."),
                ("Conte o histórico do cabelo", "Tinta escura, progressiva recente e outra descoloração mudam o processo. Fale disso antes de marcar. Se o fio estiver fraco, esperar costuma ser a melhor resposta.")],
         faq=[("Quanto tempo reservar?", "As luzes levam cerca de 1h40. O platinado, 2h30 em cabelo curto e 3h30 em cabelo longo."), ("Estraga o cabelo?", "Toda descoloração resseca. Hidratação e menos calor nas semanas seguintes ajudam a recuperar a maciez.")], posts=["luzes-ou-platinado-masculino", "alisamento-progressiva-ou-selagem", "de-quanto-em-quanto-tempo-cortar-cabelo"]),
    dict(slug="alisamento-progressiva-e-selagem", nome="Alisamento, progressiva e selagem", titulo="Progressiva e selagem masculina em Guarulhos | Fiaiz", desc="Alisamento por R$ 45, progressiva masculina por R$ 100 e selagem a partir de R$ 100 na região dos Pimentas, em Guarulhos. Compare e agende online.",
         h1="Menos volume, mais controle", lead="Alisamento, progressiva e selagem resolvem coisas diferentes. Veja o que cada um faz antes de escolher.", img="c12", alt="Finalização do cabelo com secador",
         ids=[3228216, 2941851, 3331376, 3411564, 3583053],
         corpo=[("Qual escolher", "Quer assentar o cabelo rápido e gastar pouco? Alisamento. Quer reduzir o volume por mais tempo? Progressiva. O problema é arrepiado e falta de brilho? Selagem."),
                ("O que avisar antes", "Diga se já fez química nos últimos meses, se tem alergia e se o couro cabeludo está irritado. Nesses casos, o serviço pode precisar esperar.")],
         faq=[("Quanto tempo dura?", "Depende do fio e do crescimento. A raiz nasce com a textura natural, então a diferença aparece com as semanas."), ("Dá para cortar no mesmo dia?", "Dá. O corte com alisamento custa R$ 90.")], posts=["alisamento-progressiva-ou-selagem", "cabelo-cacheado-masculino", "luzes-ou-platinado-masculino"]),
    dict(slug="sobrancelha-e-depilacao", nome="Sobrancelha e depilação", titulo="Sobrancelha masculina e depilação na cera | Fiaiz", desc="Sobrancelha por R$ 10 e depilação de nariz e orelha com cera a partir de R$ 30 na Fiaiz Barbershop, região dos Pimentas, em Guarulhos.",
         h1="Os detalhes que fecham o visual", lead="Sobrancelha alinhada, nariz e orelha limpos. São minutos de cadeira que mudam a foto.", img="digao-barba", alt="Digão fazendo o acabamento da barba de um cliente",
         ids=[2941762, 2941846, 3411554, 3411555, 3411556],
         corpo=[("Sobrancelha sem exagero", "O trabalho é limpar o que sobra entre e abaixo das sobrancelhas e manter o desenho natural. São cinco minutos, e cabem no mesmo horário do corte."),
                ("Cera no nariz e na orelha", "A cera retira só os pelos aparentes na entrada. Os de dentro protegem a respiração e ficam onde estão.")],
         faq=[("A cera dói?", "Incomoda por um instante, na hora de puxar. Passa rápido."), ("Quanto tempo dura?", "Em geral algumas semanas, conforme a velocidade de crescimento de cada pessoa.")], posts=["depilacao-de-nariz-e-orelha", "higienizacao-facial-masculina", "corte-para-cada-formato-de-rosto"]),
    dict(slug="corte-e-barba", nome="Corte e barba", titulo="Corte e barba em Guarulhos: combos e preços | Fiaiz", desc="Corte e barba no mesmo horário na região dos Pimentas, em Guarulhos. Com barboterapia por R$ 75 ou barba básica por R$ 70. Compare os combos e agende.",
         h1="Cabelo e barba na mesma visita", lead="Quando os dois são feitos juntos, a costeleta liga o degradê à barba sem marca. E o combo sai mais barato do que marcar separado.", img="digao-maquina", alt="Digão fazendo a barba de um cliente deitado na cadeira",
         ids=[2941849, 3249708, 3443412, 3443415],
         corpo=[("Qual combo escolher", "Com barboterapia, a barba tem toalha quente, navalha e massagem: 1h15 no total. Com barba básica, são aparo e contorno, em uma hora. Se você usa só cavanhaque ou bigode, há um combo para cada um."),
                ("Por que fazer junto", "A altura do degradê e o desenho da barba dependem um do outro. No mesmo horário dá para decidir os dois olhando o rosto inteiro.")],
         faq=[("Quanto economizo?", "Corte e barboterapia separados somam R$ 90. No combo, R$ 75."), ("Quanto tempo reservar?", "De 50 minutos a 1h15, conforme o combo."), ("Posso incluir a sobrancelha?", "Pode. A sobrancelha custa R$ 10 e leva cinco minutos.")], posts=["barboterapia-o-que-e", "low-mid-high-fade-diferenca", "como-cuidar-da-barba-em-casa"]),
    dict(slug="hidratacao-e-cachos", nome="Hidratação e cachos", titulo="Hidratação e finalização de cachos masculina | Fiaiz", desc="Hidratação de cabelo masculino e finalização de cachos por R$ 15 cada na Fiaiz Barbershop, região dos Pimentas, em Guarulhos. Agende online.",
         h1="Fio seco e cacho sem forma têm solução rápida", lead="Quinze minutos a mais na visita mudam o toque e a definição do cabelo. Os dois cuidados cabem no mesmo horário do corte.", img="c03", alt="Cliente de costas com cachos definidos no topo",
         ids=[3228219, 3353334, 2941760, 3435195],
         corpo=[("Quando hidratar", "Fio áspero, opaco ou que embaraça pede água de volta. Sol, piscina, secador quente e química aceleram o ressecamento."),
                ("O que a finalização faz", "O creme certo, na quantidade certa e com o cabelo ainda úmido, separa e define o cacho. Você sai vendo como repetir em casa.")],
         faq=[("Quanto tempo dura a hidratação?", "Em geral, de uma a duas semanas, conforme a lavagem e o estado do fio."), ("Serve para cabelo crespo?", "Serve. A finalização atende cabelo ondulado, cacheado e crespo.")], posts=["cabelo-cacheado-masculino", "hidratacao-de-cabelo-masculino", "como-lavar-o-cabelo-masculino"]),
]

# Como cada atendimento acontece e o que fazer depois (páginas de serviço)
ETAPAS = {
    "corte-masculino": ([("Conversa", "O que você quer mudar, como usa o cabelo no dia a dia e o que não gostou no último corte."), ("Laterais", "Altura do degradê definida pelo formato da cabeça e pelo prazo até a próxima visita."), ("Topo", "Tesoura, máquina ou os dois, respeitando redemoinho e entradas."), ("Acabamento", "Contorno, nuca e finalização, com espelho para você conferir atrás.")],
        ["Lave o cabelo no mesmo dia para tirar os fios soltos.", "Use pouca pomada: comece com o tamanho de um grão de milho.", "Fade pede retoque em duas ou três semanas. Social aguenta de quatro a cinco."]),
    "barba-e-barboterapia": ([("Desenho", "O contorno é combinado antes, olhando o rosto de frente."), ("Toalha quente", "O calor amolece o fio e prepara a pele."), ("Navalha", "Passada no contorno, com a pele protegida."), ("Massagem e balm", "Para acalmar a pele e assentar os fios.")],
        ["Nas primeiras 24 horas, evite produto com álcool no rosto.", "Lave a barba com sabonete suave e seque sem esfregar.", "Óleo ou balm todo dia deixa o fio macio e reduz a coceira."]),
    "higienizacao-facial": ([("Limpeza", "Retira suor, oleosidade e resíduo de produto."), ("Preparo", "A pele é preparada para receber a máscara."), ("Máscara", "Aplicada com pincel nas áreas mais oleosas."), ("Finalização", "Remoção e hidratação leve para fechar.")],
        ["Evite sol forte no mesmo dia.", "Use protetor solar na manhã seguinte.", "Deixe esfoliante e ácido para depois de dois ou três dias."]),
    "luzes-e-platinado": ([("Histórico", "Tinta, progressiva ou descoloração recente mudam o plano."), ("Descoloração", "O tempo é acompanhado de perto, conforme a resposta do fio."), ("Tom", "O amarelado é corrigido para chegar no tom combinado."), ("Finalização", "Lavagem, tratamento e corte, quando está no combo.")],
        ["Espere 48 horas para lavar de novo.", "Shampoo matizador uma vez por semana controla o amarelado.", "Hidrate toda semana no primeiro mês e baixe a temperatura do secador."]),
    "alisamento-progressiva-e-selagem": ([("Avaliação", "Tipo de fio, química anterior e estado do couro cabeludo."), ("Lavagem", "Prepara o fio para receber o produto."), ("Aplicação", "Mecha por mecha, sem encostar na raiz."), ("Selagem", "Secador e prancha alinham o fio e fixam o resultado.")],
        ["Siga o prazo que o barbeiro indicar para a primeira lavagem.", "Prefira shampoo sem sal.", "Evite prender ou marcar o cabelo com boné nos primeiros dias."]),
    "sobrancelha-e-depilacao": ([("Conferência", "Você diz o que incomoda e o quanto quer mudar."), ("Limpeza da área", "A pele fica sem oleosidade para o acabamento."), ("Remoção", "Só o excesso, com o desenho natural mantido."), ("Cuidado final", "Produto calmante para reduzir a vermelhidão.")],
        ["A vermelhidão costuma passar em pouco tempo.", "Evite passar a mão ou coçar a área.", "Não use ácido ou esfoliante no local no mesmo dia."]),
    "corte-e-barba": ([("Conversa", "Corte e barba decididos juntos, olhando o rosto inteiro."), ("Corte", "Laterais, topo e nuca primeiro."), ("Barba", "Aparo, contorno e, na barboterapia, toalha quente e massagem."), ("Encaixe", "A costeleta liga o degradê à barba sem marca.")],
        ["Marque o retorno dos dois na mesma data.", "Entre uma visita e outra, o corte lateral parcial segura o visual.", "Balm na barba e pouca pomada no cabelo já resolvem a semana."]),
    "hidratacao-e-cachos": ([("Lavagem", "O fio precisa estar limpo para absorver."), ("Máscara", "Aplicada no comprimento, com alguns minutos de pausa."), ("Enxágue", "Água morna, para não ressecar de novo."), ("Finalização", "Creme no cabelo úmido e cachos separados com os dedos.")],
        ["Troque a toalha felpuda por uma camiseta de algodão para secar.", "Não penteie o cacho seco.", "Repita a hidratação a cada uma ou duas semanas."]),
}


# fotos reais que passam abaixo da capa (nome da mídia, texto alternativo)
RONDA = [
    ("v1", "Fachada preta da Fiaiz Barbershop vista da rua"),
    ("v2", "Corredor da barbearia com as cadeiras de couro preto"),
    ("v3", "Letra F iluminada na parede de madeira"),
    ("v4", "Vitrine com a faixa de barbeiro e o salão ao fundo"),
    ("v5", "Salão com teto iluminado, espelhos e bancadas"),
    ("v6", "Canto do café e da água"),
    ("v7", "Bancada com as ferramentas de trabalho"),
    ("v8", "Placa e toldo da entrada"),
]
