"""Textos fixos das páginas (os artigos do blog ficam em artigos.py)."""

FASES = [  # (rótulo, título, texto curto da home, texto da página de história, imagem, alt)
    ("2017", "A garagem", "Uma cadeira lilás, uma poltrona para a espera e um cavalete na calçada. Na faixa, o nome: Digão Cortes.",
     "Toldo azul, porta de aço levantada e uma cadeira lilás no canto. Quem chegava esperava numa poltrona de casa. Na faixa sobre a porta, o nome que o bairro já conhecia: Digão Cortes. No cavalete da calçada, a tabela escrita à mão.", "antes", "Garagem da barbearia Digão Cortes em 2017, com faixa roxa, toldo azul e uma cadeira de barbeiro"),
    ("Depois", "O mural de giz", "A parede do fundo ganhou uma caveira de barbeiro desenhada a giz, e os azulejos encheram de quadros.",
     "O espaço era o mesmo, mas começou a ter cara. A parede do fundo virou um quadro-negro com uma caveira de barbeiro desenhada a giz e o nome Digão Corte's numa fita. Vieram os quadros, as prateleiras e a cadeira preta.", "mural", "Garagem com mural de giz do Digão Corte's na parede do fundo e quadros nos azulejos"),
    ("Mais tarde", "A porta da caveira", "O desenho saiu da parede e foi para a porta de aço. Mesmo fechada, a barbearia já se apresentava.",
     "A caveira saiu da parede do fundo e foi para a porta de aço, com Barbearia escrito em cima e o poste listrado pintado nas colunas. Mesmo com a porta baixada, quem passava sabia onde estava.", "porta-caveira", "Porta de aço preta com caveira de barbeiro grafitada e o nome Digão Corte's"),
    ("A virada", "A fachada preta", "As paredes brancas viraram pretas. O visual de hoje começou nessa pintura.",
     "As paredes brancas foram pintadas de preto, do alto da marquise até o chão. A porta ainda era a da caveira, mas o visual de hoje nasceu ali.", "porta-preta", "Mesma porta grafitada, agora com a fachada inteira pintada de preto"),
    ("2027", "Fiaiz Barbershop", "Vidro no lugar do aço, luz de ponta a ponta e o sobrenome do dono na placa. No mesmo endereço.",
     "A porta de aço deu lugar ao vidro. Por dentro, piso de madeira, cadeiras de barbeiro em couro preto, espelhos iluminados e a luz em zigue-zague no teto. Na placa, o sobrenome do dono: Fiaiz. O endereço e o telefone são os mesmos da primeira faixa.", "depois", "Fachada atual da Fiaiz Barbershop, preta, com placa iluminada e porta de vidro"),
]

COMPARA = [("Porta de aço de garagem", "Fachada de vidro"), ("Uma cadeira lilás", "Fileira de cadeiras de couro"), ("Espera na poltrona", "Hora marcada pelo celular"), ("Tabela escrita à mão", "Preço e duração na agenda"), ("Mesmo endereço", "Mesmo endereço")]

GALERIA = [  # (imagem, tipo, legenda, alt)
    ("g-lateral", "corte", "Degradê com topo penteado", "Corte masculino de perfil com degradê nas laterais e topo penteado para trás"),
    ("g-barba2", "barba", "Barba cheia, contorno na navalha", "Barba preta cheia com contorno bem marcado depois do atendimento"),
    ("g-mascara1", "pele", "Máscara na higienização facial", "Aplicação de máscara preta durante a higienização facial"),
    ("g-fade", "corte", "Fade na pele", "Corte com fade na pele visto de perfil"),
    ("g-barba1", "barba", "Barba curta em degradê", "Barba curta em degradê ligada à costeleta"),
    ("g-social", "corte", "Social com volume", "Corte social de perfil com o topo penteado para trás"),
    ("g-mascara2", "pele", "Cuidado aplicado no pincel", "Máscara facial aplicada com pincel no nariz e nas bochechas"),
    ("g-barba3", "barba", "Contorno finalizado", "Barba finalizada, com o cliente descansando na cadeira"),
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
         h1="Corte masculino com conversa antes da máquina", lead="Social, taper, fade ou só a manutenção das laterais. O corte começa pelo que você quer mudar e pelo tempo que tem para cuidar dele em casa.", img="digao-corte", alt="Digão cortando o cabelo de um cliente visto de costas", exp="fade", exph="Onde o seu degradê começa",
         ids=[2941760, 2941846, 3557882, 2941763, 3353334, 3435195],
         corpo=[("Como o corte é decidido", "Leve uma foto se tiver. Ela mostra em segundos o que é difícil explicar em palavras: altura do degradê, tamanho do topo, para que lado o cabelo cai. A partir daí entram o formato do rosto, o redemoinho e a entrada, que mudam o que funciona em cada cabeça."),
                ("O que muda entre social e fade", "No social, a lateral fica curta por igual e o crescimento quase não aparece. No fade, a lateral vai da pele ao cabelo em poucos centímetros. O efeito é mais marcado e o retoque vem antes, em geral entre duas e três semanas.")],
         faq=[("Quanto tempo leva?", "Cerca de 40 minutos para o corte completo."), ("Dá para fazer só a lateral?", "Dá. O corte lateral parcial custa R$ 30 e segura o visual até o próximo corte completo."), ("Vocês cortam cabelo cacheado?", "Cortam. A finalização de cachos pode entrar no mesmo horário por mais R$ 15.")], posts=["low-mid-high-fade-diferenca", "de-quanto-em-quanto-tempo-cortar-cabelo", "corte-para-cada-formato-de-rosto"]),
    dict(slug="barba-e-barboterapia", nome="Barba e barboterapia", titulo="Barba e barboterapia em Guarulhos | Fiaiz Barbershop", desc="Barboterapia com toalha quente, navalha e massagem na região dos Pimentas, em Guarulhos. Barba premium por R$ 45 e barba básica por R$ 35. Agende online.",
         h1="Barba com toalha quente e navalha", lead="A barboterapia é a barba sem pressa: calor, desenho, navalha, massagem e balm. Quarenta minutos de cadeira deitada.", img="digao-toalha", alt="Digão atendendo um cliente com toalha quente no rosto", exp="barba", exph="O que a toalha quente faz na pele",
         ids=[2941761, 2941849, 3249712, 3249708, 3443260, 3443261],
         corpo=[("Barba básica ou barboterapia?", "A básica resolve aparo e contorno em meia hora. A barboterapia acrescenta toalha quente, produtos de cuidado, massagem relaxante e finalização com balm e escova. Quem sente a pele repuxar depois da navalha costuma perceber a diferença."),
                ("Com corte sai melhor", "Corte e barboterapia separados somam R$ 90. No combo, os dois ficam por R$ 75 e cabem numa visita de 1h15.")],
         faq=[("Barboterapia dói?", "Não. A toalha quente amolece o fio antes da navalha, e isso deixa a passada mais confortável."), ("Tenho falhas na barba. Adianta?", "O desenho certo disfarça parte das falhas. Para reforçar o contorno, existe a pigmentação, que custa R$ 35."), ("De quanto em quanto tempo voltar?", "Para manter o contorno, entre dez e quinze dias. Barba cheia aguenta mais.")], posts=["barboterapia-o-que-e", "como-cuidar-da-barba-em-casa", "quanto-custa-corte-masculino-em-guarulhos"]),
    dict(slug="higienizacao-facial", nome="Higienização facial", titulo="Higienização facial masculina em Guarulhos | Fiaiz", desc="Limpeza de pele masculina na Fiaiz Barbershop, região dos Pimentas, em Guarulhos. R$ 40 em 35 minutos, ou R$ 80 com o corte. Agende online.",
         h1="Pele limpa no mesmo horário do corte", lead="A higienização facial remove a oleosidade e ajuda a desobstruir os poros. Trinta e cinco minutos, sem sair da cadeira.", img="g-mascara1", alt="Máscara preta aplicada no rosto de um cliente", exp="pele", exph="O que acontece dentro do poro",
         ids=[2942492, 3493969, 3228219, 3411556],
         corpo=[("Para quem faz sentido", "Para quem tem a testa e o nariz brilhando no meio do dia, para quem usa boné ou capacete e para quem faz a barba com frequência. É um cuidado de limpeza, e não um tratamento médico: acne inflamada, manchas e feridas são assunto de dermatologista."),
                ("Depois de sair", "Evite sol forte e produto com álcool no mesmo dia. Hidratante leve e protetor solar mantêm o resultado por mais tempo.")],
         faq=[("Serve para qualquer pele?", "Avise antes se a sua pele é sensível, se tem alergia ou se usa ácido. Se houver ferida ou irritação, o melhor é esperar melhorar."), ("Pode fazer junto com a barba?", "Pode. Marque os serviços em sequência ou pergunte pelo WhatsApp qual ordem funciona melhor.")], posts=["higienizacao-facial-masculina", "barboterapia-o-que-e", "depilacao-de-nariz-e-orelha"]),
    dict(slug="luzes-e-platinado", nome="Luzes e platinado", titulo="Luzes e platinado masculino em Guarulhos | Fiaiz", desc="Luzes masculinas por R$ 100 e platinado a partir de R$ 150 na Fiaiz Barbershop, região dos Pimentas, em Guarulhos. Veja a duração e agende online.",
         h1="Luzes e platinado com tempo para fazer direito", lead="Clarear o cabelo pede agenda e conversa. Aqui você já sabe quanto custa e quanto tempo reservar antes de sair de casa.", img="digao-pente", alt="Digão conferindo o cabelo de um cliente", exp="fio", exph="O que a descoloração muda no fio",
         ids=[2941796, 2941855, 2941794, 3583042, 2941787],
         corpo=[("Luzes ou platinado?", "As luzes clareiam mechas e deixam a raiz natural aparecer. O crescimento incomoda menos. O platinado clareia tudo, dá mais impacto e pede retoque de raiz em poucas semanas."),
                ("Conte o histórico do cabelo", "Tinta escura, progressiva recente e outra descoloração mudam o processo. Fale disso antes de marcar. Se o fio estiver fraco, esperar costuma ser a melhor resposta.")],
         faq=[("Quanto tempo reservar?", "As luzes levam cerca de 1h40. O platinado, 2h30 em cabelo curto e 3h30 em cabelo longo."), ("Estraga o cabelo?", "Toda descoloração resseca. Hidratação e menos calor nas semanas seguintes ajudam a recuperar a maciez.")], posts=["luzes-ou-platinado-masculino", "alisamento-progressiva-ou-selagem", "de-quanto-em-quanto-tempo-cortar-cabelo"]),
    dict(slug="alisamento-progressiva-e-selagem", nome="Alisamento, progressiva e selagem", titulo="Progressiva e selagem masculina em Guarulhos | Fiaiz", desc="Alisamento por R$ 45, progressiva masculina por R$ 100 e selagem a partir de R$ 100 na região dos Pimentas, em Guarulhos. Compare e agende online.",
         h1="Menos volume, mais controle", lead="Alisamento, progressiva e selagem resolvem coisas diferentes. Veja o que cada um faz antes de escolher.", img="g-social", alt="Cabelo masculino alinhado e penteado para trás", exp="fio", exph="O que cada tratamento faz no fio",
         ids=[3228216, 2941851, 3331376, 3411564, 3583053],
         corpo=[("Qual escolher", "Quer assentar o cabelo rápido e gastar pouco? Alisamento. Quer reduzir o volume por mais tempo? Progressiva. O problema é arrepiado e falta de brilho? Selagem."),
                ("O que avisar antes", "Diga se já fez química nos últimos meses, se tem alergia e se o couro cabeludo está irritado. Nesses casos, o serviço pode precisar esperar.")],
         faq=[("Quanto tempo dura?", "Depende do fio e do crescimento. A raiz nasce com a textura natural, então a diferença aparece com as semanas."), ("Dá para cortar no mesmo dia?", "Dá. O corte com alisamento custa R$ 90.")], posts=["alisamento-progressiva-ou-selagem", "cabelo-cacheado-masculino", "luzes-ou-platinado-masculino"]),
    dict(slug="sobrancelha-e-depilacao", nome="Sobrancelha e depilação", titulo="Sobrancelha masculina e depilação na cera | Fiaiz", desc="Sobrancelha por R$ 10 e depilação de nariz e orelha com cera a partir de R$ 30 na Fiaiz Barbershop, região dos Pimentas, em Guarulhos.",
         h1="Os detalhes que fecham o visual", lead="Sobrancelha alinhada, nariz e orelha limpos. São minutos de cadeira que mudam a foto.", img="digao-barba", alt="Digão fazendo o acabamento da barba de um cliente", exp=None, exph=None,
         ids=[2941762, 2941846, 3411554, 3411555, 3411556],
         corpo=[("Sobrancelha sem exagero", "O trabalho é limpar o que sobra entre e abaixo das sobrancelhas e manter o desenho natural. São cinco minutos, e cabem no mesmo horário do corte."),
                ("Cera no nariz e na orelha", "A cera retira só os pelos aparentes na entrada. Os de dentro protegem a respiração e ficam onde estão.")],
         faq=[("A cera dói?", "Incomoda por um instante, na hora de puxar. Passa rápido."), ("Quanto tempo dura?", "Em geral algumas semanas, conforme a velocidade de crescimento de cada pessoa.")], posts=["depilacao-de-nariz-e-orelha", "higienizacao-facial-masculina", "corte-para-cada-formato-de-rosto"]),
]
