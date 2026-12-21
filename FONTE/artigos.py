"""Artigos do blog. Cada um: slug, categoria, título, título de busca, descrição, imagem, alt, resumo, corpo (HTML), perguntas, serviço ligado."""
def a(slug, cat, t, tb, d, img, alt, res, corpo, faq, serv, cta):
    return dict(slug=slug, cat=cat, t=t, tb=tb, d=d, img=img, alt=alt, res=res, corpo=corpo, faq=faq, serv=serv, cta=cta)

ARTIGOS = [
a("barbearia-nos-pimentas", "No bairro", "Barbearia nos Pimentas: como escolher a sua", "Barbearia nos Pimentas, Guarulhos: como escolher", "Procurando barbearia nos Pimentas, em Guarulhos? Veja o que olhar antes de sentar na cadeira: avaliações, agenda, preço claro e higiene.", "b-noite", "Fachada da Fiaiz Barbershop acesa ao anoitecer", "Quatro coisas para conferir antes de sentar na cadeira.",
"""<p>Os Pimentas são uma das maiores regiões de Guarulhos, e barbearia não falta. A dificuldade está em achar aquela em que você volta sem precisar explicar tudo de novo. Dá para filtrar bem antes de sair de casa.</p>
<h2>1. Leia as avaliações, não só a nota</h2><p>Nota alta com poucas opiniões diz pouco. Procure volume, comentários recentes e pessoas que voltaram. Frases sobre atendimento, pontualidade e limpeza costumam valer mais do que elogios genéricos.</p><p>A Fiaiz Barbershop tem nota 5,0 no Google, com 191 avaliações, e 5,0 no Booksy, com 134 (números de dezembro de 2026). Os dois perfis são públicos: vale ler com calma.</p>
<h2>2. Veja se o preço está escrito</h2><p>Barbearia organizada mostra preço e duração antes do atendimento. Você evita surpresa no caixa e consegue planejar o dia. A nossa <a href="/servicos">tabela completa de serviços</a> fica aberta, com tempo de cadeira de cada um.</p>
<h2>3. Repare na higiene</h2><p>Lâmina descartável, toalha limpa, pente higienizado e bancada em ordem. Isso não é luxo. Se algo parecer estranho, pergunte. Quem cuida bem responde sem rodeio.</p>
<h2>4. Teste com um pedido simples</h2><p>Primeira visita não é dia de mudar tudo. Marque um corte que você já conhece e observe: perguntaram o que você queria? Mostraram o resultado por trás? Ajustaram o que você pediu?</p>
<h2>Onde fica a Fiaiz</h2><p>A barbearia está na Avenida do Contorno, 416, no Jardim Normandia, perto da sede do Nova Cidade. Desde 2017 no mesmo endereço. Veja <a href="/como-chegar-barbearia-nova-cidade">como chegar</a> ou conheça <a href="/historia">a história completa</a>.</p>""",
[("Qual o horário da Fiaiz nos Pimentas?", "Terça a sexta das 9h às 19h, sábado das 8h às 19h e domingo das 8h às 12h. Segunda fechada."), ("Precisa marcar?", "Marcar garante o horário. A agenda online mostra os serviços, os preços e os horários livres.")], 2941760, "Agendar meu corte"),

a("como-chegar-barbearia-nova-cidade", "No bairro", "Barbearia perto do Nova Cidade: como chegar à Fiaiz", "Barbearia perto do Nova Cidade, em Guarulhos | Fiaiz", "Como chegar à Fiaiz Barbershop, no Jardim Normandia, perto da sede do Nova Cidade, em Guarulhos. Endereço, estacionamento e horários.", "b-bairro", "Vista aérea do bairro onde fica a Fiaiz Barbershop", "Endereço, ponto de referência e o melhor horário para vir.",
"""<p>A Fiaiz Barbershop fica na <strong>Avenida do Contorno, 416, Jardim Normandia, Guarulhos</strong>, CEP 07252-015. Para quem é da região, a referência é a sede do Nova Cidade.</p>
<h2>O que procurar na rua</h2><p>Fachada preta, toldo preto e uma placa redonda com o nome Fiaiz. No vidro da entrada, uma faixa listrada em vermelho, branco e azul, igual à dos postes de barbeiro.</p>
<h2>De carro</h2><p>Use a rota pelo <a href="/#localizacao">mapa na página inicial</a>, que abre direto no Google Maps ou no Waze. Há estacionamento.</p>
<h2>De ônibus ou a pé</h2><p>As linhas mudam com frequência, então o caminho mais seguro é abrir a rota no Google Maps e escolher transporte público. O ponto final é o número 416.</p>
<h2>Horários mais tranquilos</h2><p>Sábado costuma ser o dia mais disputado em qualquer barbearia. Se a sua rotina permite, tente terça ou quarta. No domingo a porta abre das 8h às 12h, bom para quem trabalha a semana inteira. Falamos disso em <a href="/barbearia-aberta-no-domingo-guarulhos">barbearia aberta no domingo</a>.</p>
<h2>Bairros próximos</h2><p>O endereço é prático para quem mora no Jardim Normandia, na região dos Pimentas e nos bairros vizinhos do lado leste de Guarulhos.</p>""",
[("Tem estacionamento?", "Tem."), ("O espaço é acessível?", "Sim, o local é informado como acessível para PCD no perfil da barbearia.")], 2941760, "Escolher meu horário"),

a("barbearia-aberta-no-domingo-guarulhos", "No bairro", "Barbearia aberta no domingo em Guarulhos", "Barbearia aberta no domingo em Guarulhos | Fiaiz", "A Fiaiz Barbershop abre aos domingos, das 8h às 12h, no Jardim Normandia, em Guarulhos. Veja o que cabe na manhã e como garantir a cadeira.", "b-poste", "Poste de barbeiro listrado aceso à noite", "Das 8h às 12h, com hora marcada. Veja o que cabe na manhã.",
"""<p>Para quem trabalha de segunda a sábado, domingo de manhã é o único horário que sobra. A Fiaiz Barbershop abre aos domingos, <strong>das 8h às 12h</strong>.</p>
<h2>O que cabe numa manhã de domingo</h2><table class="tab"><tr><th>Serviço</th><th>Tempo</th></tr><tr><td>Corte</td><td>40 min</td></tr><tr><td>Barba básica</td><td>30 min</td></tr><tr><td>Corte e barba básica</td><td>1h</td></tr><tr><td>Corte e barboterapia</td><td>1h15</td></tr><tr><td>Corte e sobrancelha</td><td>40 min</td></tr></table><p>Luzes, platinado e selagem ocupam boa parte da manhã. Prefira um dia de semana para esses.</p>
<h2>Como garantir a cadeira</h2><p>São quatro horas de porta aberta, e a agenda enche antes. Marque com alguns dias de antecedência. Se não conseguir ir, cancele pela própria agenda para outra pessoa aproveitar.</p>
<h2>E na segunda?</h2><p>Segunda a barbearia fica fechada. A semana recomeça na terça, às 9h.</p>""",
[("Qual o horário de domingo?", "Das 8h às 12h."), ("Abre em feriado?", "Pode mudar conforme a data. Confira a agenda online ou pergunte pelo WhatsApp antes de sair.")], 2941760, "Ver horários de domingo"),

a("quanto-custa-corte-masculino-em-guarulhos", "Preço e agenda", "Quanto custa um corte masculino em Guarulhos?", "Quanto custa corte masculino em Guarulhos? Preços", "Veja quanto custam corte, barba, combos, luzes e progressiva na Fiaiz Barbershop, em Guarulhos, e entenda o que faz o preço mudar.", "b-interior", "Interior da Fiaiz Barbershop com cadeiras de couro preto", "Os valores da Fiaiz e o que faz o preço subir ou descer.",
"""<p>O preço de um corte masculino varia bastante dentro da mesma cidade. Em vez de estimar uma média sem fonte, preferimos mostrar a nossa tabela e explicar o que entra na conta.</p>
<h2>Preços na Fiaiz Barbershop</h2>{TABELA:2941760,2941761,3249712,2941849,3249708,2941846,2941796,3331376}<p>Valores conferidos em dezembro de 2026. O que vale no dia é o que aparece na agenda.</p>
<h2>O que muda o preço</h2><ul><li><strong>Tempo de cadeira.</strong> Um corte leva 40 minutos. Um platinado em cabelo longo, mais de três horas.</li><li><strong>Produto.</strong> Descoloração, progressiva e selagem gastam material que o corte não gasta.</li><li><strong>Etapas.</strong> A barboterapia custa mais do que a barba básica porque inclui toalha quente, massagem e finalização.</li></ul>
<h2>Quando o combo compensa</h2><p>Corte e barboterapia separados somam R$ 90. Juntos, R$ 75. Se você faz os dois todo mês, a diferença paga uma hidratação.</p>
<h2>Barato que sai caro</h2><p>O corte que não assenta obriga a voltar antes. Compare o preço com o tempo que o resultado dura no seu cabelo. Ajuda saber <a href="/de-quanto-em-quanto-tempo-cortar-cabelo">de quanto em quanto tempo cortar</a>.</p>""",
[("Quanto custa corte e barba?", "R$ 70 com barba básica e R$ 75 com barboterapia."), ("Quais as formas de pagamento?", "A barbearia aceita cartão de crédito. Para outras formas, pergunte pelo WhatsApp.")], 2941849, "Agendar corte e barba"),

a("low-mid-high-fade-diferenca", "Corte", "Low, mid, high e taper fade: qual a diferença?", "Low fade, mid fade e high fade: qual a diferença?", "Entenda a diferença entre low fade, mid fade, high fade e taper fade, qual combina com você e quando voltar para o retoque.", "b-fade", "Nuca com fade bem acabado", "É tudo degradê. O que muda é onde ele começa.",
"""<p>Fade é o degradê que vai da pele até o cabelo. Low, mid, high e taper dizem a mesma coisa: a altura em que essa transição começa.</p>
<h2>Taper fade</h2><p>Só a costeleta e a nuca são rebaixadas. O resto da lateral mantém volume. É o mais discreto e funciona bem em ambiente de trabalho formal.</p>
<h2>Low fade</h2><p>Começa logo acima da orelha e acompanha a linha do cabelo. Marca o contorno sem expor muito a lateral.</p>
<h2>Mid fade</h2><p>Começa na altura da têmpora. É o pedido mais versátil: contrasta com o topo e ainda conversa com a barba.</p>
<h2>High fade</h2><p>Sobe quase até o topo. O contraste é forte e alonga o rosto. Também é o que mais denuncia o crescimento.</p>
<h2>Qual escolher</h2><table class="tab"><tr><th>Se você quer</th><th>Tente</th></tr><tr><td>Mudar pouco</td><td>Taper</td></tr><tr><td>Acabamento marcado e fácil de manter</td><td>Low</td></tr><tr><td>Equilíbrio com a barba</td><td>Mid</td></tr><tr><td>Contraste máximo</td><td>High</td></tr></table><p>Na <a href="/corte-masculino">página de corte masculino</a> dá para ver as alturas numa cabeça desenhada fio a fio.</p>
<h2>Como pedir</h2><p>Diga a altura, se quer a pele à mostra ou não e quanto deixar no topo. Uma foto de lado resolve metade da conversa.</p>""",
[("Fade serve para cabelo cacheado?", "Serve. O contraste entre a lateral limpa e o topo com textura costuma ficar muito bom."), ("De quanto em quanto tempo retocar?", "Entre duas e três semanas para manter o degradê limpo.")], 2941760, "Agendar meu fade"),

a("de-quanto-em-quanto-tempo-cortar-cabelo", "Corte", "De quanto em quanto tempo cortar o cabelo?", "De quanto em quanto tempo cortar o cabelo masculino?", "Fade pede retoque em duas a três semanas. Corte social aguenta mais. Veja o intervalo certo para cada estilo de corte e barba.", "g-lateral", "Corte masculino recém-feito, visto de perfil", "O intervalo certo depende do corte, não do calendário.",
"""<p>O cabelo cresce, em média, cerca de 1 cm por mês. Parece pouco. Num degradê que começa na pele, três milímetros já mudam o desenho.</p>
<h2>Intervalo por tipo de corte</h2><table class="tab"><tr><th>Estilo</th><th>Volte em</th></tr><tr><td>Fade na pele</td><td>14 a 21 dias</td></tr><tr><td>Taper ou low fade</td><td>18 a 25 dias</td></tr><tr><td>Social</td><td>25 a 35 dias</td></tr><tr><td>Barba desenhada</td><td>10 a 16 dias</td></tr></table><p>São faixas de referência. Fio grosso e escuro denuncia antes. Fio claro e fino disfarça mais.</p>
<h2>Sinais de que passou da hora</h2><ul><li>A lateral arma e o topo parece menor.</li><li>O contorno da nuca sumiu.</li><li>Você passou a usar mais produto para o mesmo resultado.</li></ul>
<h2>Um jeito de esticar o corte</h2><p>Se a agenda apertou, o corte lateral parcial refaz só as laterais, por R$ 30, em 25 minutos. O pezinho limpa a nuca em 20.</p>
<h2>Deixe marcado</h2><p>Quem sai com a próxima data na agenda não passa pela semana do cabelo estranho. Também ajuda a pegar o horário de que você gosta.</p>""",
[("Cortar mais vezes faz crescer mais rápido?", "Não. O crescimento acontece na raiz, e a tesoura só mexe na ponta."), ("Quem está deixando crescer precisa cortar?", "Uma limpeza de contorno a cada mês ou dois ajuda a passar pela fase sem forma.")], 2941760, "Marcar meu retorno"),

a("corte-para-cada-formato-de-rosto", "Corte", "Corte masculino para cada formato de rosto", "Corte masculino para cada formato de rosto: guia", "Rosto redondo, oval, quadrado ou comprido: veja quais cortes masculinos equilibram cada formato e como conversar com o barbeiro.", "digao-pente", "Digão conferindo o corte de um cliente", "Um guia para conversar melhor na cadeira.",
"""<p>Formato de rosto não é regra, é ponto de partida. Serve para entender por que aquele corte da foto ficou diferente em você.</p>
<h2>Descubra o seu em um minuto</h2><p>Prenda o cabelo para trás, olhe de frente e compare três medidas: testa, maçãs do rosto e maxilar. Depois compare a largura com o comprimento.</p>
<h2>Redondo</h2><p>Largura e altura parecidas. Volume no topo e lateral curta alongam. Mid e high fade ajudam. Franja reta na testa costuma encurtar.</p>
<h2>Quadrado</h2><p>Maxilar marcado. Aceita quase tudo. O social clássico valoriza, e uma barba curta suaviza o ângulo.</p>
<h2>Oval</h2><p>O mais versátil. A escolha fica por conta do tipo de fio e da manutenção que você topa.</p>
<h2>Comprido</h2><p>Evite muita altura no topo com lateral zerada, que alonga ainda mais. Taper ou low fade com topo médio equilibram.</p>
<h2>O que pesa mais do que o formato</h2><p>Redemoinho, entradas, densidade e rotina. Um corte lindo que exige secador todo dia não serve para quem acorda às cinco. Diga isso na cadeira. É por aí que a conversa deve começar.</p>""",
[("Barba muda o formato do rosto?", "Muda a leitura. Barba mais cheia no queixo alonga, e mais cheia nas laterais alarga."), ("Posso levar foto?", "Deve. Leve duas, uma de frente e uma de lado.")], 2941760, "Agendar e conversar"),

a("cabelo-cacheado-masculino", "Corte", "Cabelo cacheado masculino: corte e cuidado", "Cabelo cacheado masculino: corte, cuidado e finalização", "Como cortar e cuidar do cabelo cacheado masculino: altura da lateral, umidade, finalização e intervalo entre os cortes.", "b-cachos", "Cabelo cacheado masculino com lateral em degradê", "Menos pente seco, mais água e forma.",
"""<p>Cacho encolhe quando seca. Quem corta sem pensar nisso entrega um cabelo mais curto do que o combinado. É o primeiro assunto da conversa.</p>
<h2>Corte que ajuda o cacho</h2><p>Lateral em taper ou low fade e topo com camadas. O volume fica onde deve, e o cacho aparece. Zerar a lateral até o alto também funciona, com retoque mais frequente.</p>
<h2>Em casa</h2><ul><li>Lave com água morna para fria e não todos os dias, se o fio for seco.</li><li>Desembarace molhado, com condicionador e pente largo.</li><li>Aplique creme com o cabelo bem úmido e amasse de baixo para cima.</li><li>Seque sem esfregar a toalha.</li></ul>
<h2>Finalização na barbearia</h2><p>A finalização básica de cachos custa R$ 15 e leva 15 minutos. Vale pedir uma vez para aprender a quantidade de produto.</p>
<h2>Quer menos volume sem perder o cacho?</h2><p>Antes da química, tente corte e hidratação. Se ainda incomodar, leia a diferença entre <a href="/alisamento-progressiva-ou-selagem">alisamento, progressiva e selagem</a>.</p>""",
[("Pode usar pomada em cabelo cacheado?", "Pode, em pouca quantidade e à base de água. Creme de pentear costuma definir melhor."), ("De quanto em quanto tempo cortar?", "A lateral pede retoque em três ou quatro semanas. O topo aguenta mais.")], 3353334, "Agendar a finalização"),

a("corte-infantil-na-barbearia", "Corte", "Criança na barbearia: como fazer o corte ser tranquilo", "Corte infantil na barbearia: dicas para pais", "Dicas para levar a criança à barbearia sem estresse: horário certo, preparo em casa, o que dizer e como ajudar durante o corte.", "b-ferramentas", "Ferramentas de barbeiro organizadas numa bancada vermelha", "Horário, preparo e combinados que funcionam.",
"""<p>Barulho de máquina, capa no pescoço, gente nova por perto. Para uma criança pequena, é muita coisa ao mesmo tempo. Um pouco de preparo resolve quase tudo.</p>
<h2>Antes de sair</h2><ul><li>Escolha um horário longe do sono e da fome.</li><li>Conte o que vai acontecer, na ordem, sem prometer que não vai demorar.</li><li>Ligue um aparelho em casa para ela reconhecer o som.</li></ul>
<h2>Na barbearia</h2><p>Avise se é o primeiro corte e se a criança se incomoda com barulho ou toque. Dá para mostrar a máquina desligada antes, começar pela tesoura ou fazer uma pausa.</p><p>Fique onde ela consiga ver você. Um vídeo no celular ajuda, desde que a cabeça não fique muito baixa.</p>
<h2>Se não der certo hoje</h2><p>Tudo bem parar. Forçar só deixa o próximo mais difícil. Um acabamento simples já resolve até a próxima tentativa.</p>
<h2>Qual corte pedir</h2><p>Os mais práticos são social curto e taper leve: aguentam a escola, o suor e o travesseiro. Para saber quando voltar, veja <a href="/de-quanto-em-quanto-tempo-cortar-cabelo">de quanto em quanto tempo cortar</a>.</p>""",
[("Como marcar para uma criança?", "Escolha o corte na agenda online. Se a criança é pequena ou precisa de mais tempo, avise pelo WhatsApp."), ("Qual o melhor horário?", "Os primeiros do dia, com a criança descansada e a barbearia mais calma.")], 2941760, "Agendar o corte"),

a("barboterapia-o-que-e", "Barba", "Barboterapia: o que é e como funciona", "Barboterapia: o que é, etapas e quanto custa", "Barboterapia é a barba com toalha quente, navalha, massagem e balm. Veja as etapas, quanto tempo leva, quanto custa e para quem vale.", "digao-toalha", "Digão durante a etapa de toalha quente", "Toalha quente, navalha, massagem e balm. Etapa por etapa.",
"""<p>Barboterapia é a versão completa da barba. Além de aparar e desenhar, ela prepara a pele antes e cuida depois.</p>
<h2>As etapas</h2><ol><li><strong>Toalha quente.</strong> O calor úmido amolece o fio e relaxa a pele.</li><li><strong>Aparo e modelagem.</strong> Volume e desenho conforme o rosto.</li><li><strong>Navalha.</strong> Contorno limpo em cima e embaixo.</li><li><strong>Massagem e produtos.</strong> Óleos, cremes e hidratante.</li><li><strong>Finalização.</strong> Balm ou pós-barba e escovação com secador.</li></ol>
<h2>Para que serve o calor</h2><p>Fio seco é duro. Úmido e aquecido, ele oferece menos resistência à lâmina, e a passada fica mais leve. Na <a href="/barba-e-barboterapia">página de barba</a> você vê essa mudança num corte ampliado da pele.</p>
<h2>Quanto custa e quanto dura</h2>{TABELA:2941761,2941849,3249712}
<h2>Quando evitar</h2><p>Se houver ferida, infecção ou irritação forte na pele, espere melhorar. Quem tem foliculite frequente deve conversar com um dermatologista sobre o uso de lâmina.</p>""",
[("Barboterapia é só para barba grande?", "Não. Serve também para barba curta e para quem raspa tudo."), ("De quanto em quanto tempo fazer?", "A cada duas ou três semanas funciona bem para a maioria.")], 2941761, "Agendar a barboterapia"),

a("como-cuidar-da-barba-em-casa", "Barba", "Como cuidar da barba em casa entre uma visita e outra", "Como cuidar da barba em casa: rotina simples", "Rotina simples para cuidar da barba em casa: lavar, hidratar, pentear e quando deixar o contorno para o barbeiro.", "b-barbacasa", "Óleo, escova, pente e balm para barba numa bancada", "Uma rotina de três minutos que segura o desenho.",
"""<p>O barbeiro faz o desenho. A rotina é sua. A boa notícia é que ela cabe em três minutos.</p>
<h2>Lave de dois em dois dias</h2><p>Sabonete de rosto comum resseca. Prefira um produto para barba ou um shampoo suave. Enxágue bem: resíduo coça.</p>
<h2>Seque sem esfregar</h2><p>Aperte a toalha. Esfregar arrepia o fio e quebra a ponta.</p>
<h2>Óleo ou balm?</h2><table class="tab"><tr><th>Produto</th><th>Quando usar</th></tr><tr><td>Óleo</td><td>Barba curta ou pele ressecada</td></tr><tr><td>Balm</td><td>Barba média ou cheia, que precisa assentar</td></tr></table><p>Duas ou três gotas bastam. Comece pela pele e termine nas pontas.</p>
<h2>Penteie no sentido certo</h2><p>De baixo para cima, para soltar. Depois de cima para baixo, para assentar.</p>
<h2>Não mexa no contorno</h2><p>É o erro mais comum: subir a linha do pescoço um pouco a cada dia, até sobrar pouco queixo. Apare o que passou e deixe a linha para a próxima visita.</p>""",
[("Barba coçando é normal?", "No começo do crescimento, sim. Hidratar ajuda. Se houver vermelhidão que não passa, procure um dermatologista."), ("Minoxidil funciona?", "É um medicamento. Converse com um médico antes de usar.")], 3249712, "Agendar minha barba"),

a("higienizacao-facial-masculina", "Pele", "Higienização facial masculina: vale a pena?", "Higienização facial masculina: como funciona e preço", "O que é a higienização facial masculina, para quem serve, quanto tempo leva, quanto custa e os cuidados depois de sair da cadeira.", "g-mascara2", "Máscara facial aplicada com pincel", "Para quem serve, o que esperar e os cuidados depois.",
"""<p>Oleosidade, boné, capacete, poluição. A pele do rosto acumula mais do que o sabonete tira. A higienização facial faz essa limpeza com calma, em 35 minutos.</p>
<h2>O que ela faz</h2><p>Remove a oleosidade da superfície e ajuda a desobstruir os poros. A pele fica mais lisa ao toque e com menos brilho.</p>
<h2>O que ela não faz</h2><p>Não trata acne inflamada, não clareia mancha e não substitui consulta. Se é isso que incomoda, o caminho é o dermatologista.</p>
<h2>Antes de marcar, avise se</h2><ul><li>usa ácido ou medicamento para acne;</li><li>tem alergia a cosmético;</li><li>está com a pele machucada ou queimada de sol.</li></ul>
<h2>Depois</h2><p>Lave só com água no resto do dia, passe um hidratante leve e use protetor solar. Evite academia e sol forte nas primeiras horas.</p>
<h2>Preço</h2>{TABELA:2942492,3493969}""",
[("De quanto em quanto tempo fazer?", "Uma vez por mês costuma bastar para pele oleosa. Pele seca pede menos."), ("Homem com barba pode fazer?", "Pode. A limpeza se concentra em testa, nariz e bochechas.")], 2942492, "Agendar a higienização"),

a("depilacao-de-nariz-e-orelha", "Pele", "Depilação de nariz e orelha com cera: o que saber", "Depilação de nariz e orelha com cera: dói? Quanto custa?", "Como funciona a depilação de nariz e orelha com cera, se dói, quanto dura, quanto custa e quando evitar.", "digao-barba", "Digão atendendo um cliente na cadeira", "Rápida, barata e com alguns cuidados.",
"""<p>É o serviço que ninguém comenta e todo mundo percebe. Em vinte minutos, o espelho agradece.</p>
<h2>Como é feito</h2><p>A cera morna vai na ponta de um palito, só na entrada do nariz ou da orelha. Espera firmar e sai num puxão curto.</p>
<h2>Dói?</h2><p>Incomoda por um segundo. O olho pode lacrimejar no nariz, e isso é reflexo.</p>
<h2>Por que não tirar tudo</h2><p>Os pelos de dentro do nariz filtram poeira. O serviço mexe só nos que aparecem.</p>
<h2>Quando evitar</h2><p>Ferida, infecção, sangramento frequente no nariz ou uso de anticoagulante. Na dúvida, pergunte ao seu médico.</p>
<h2>Quanto custa</h2>{TABELA:3411554,3411555,3411556}""",
[("Pinça resolve?", "Para um fio ou outro, sim. No nariz, arrancar com pinça pode inflamar."), ("Quanto tempo dura?", "Algumas semanas, conforme o crescimento de cada pessoa.")], 3411556, "Agendar a depilação"),

a("luzes-ou-platinado-masculino", "Cor e química", "Luzes ou platinado: qual escolher?", "Luzes ou platinado masculino: diferença, preço e cuidado", "Luzes clareiam mechas e platinado clareia tudo. Compare tempo, preço, manutenção e cuidados antes de descolorir o cabelo.", "b-luzes", "Aplicação de luzes em cabelo masculino curto", "Compare tempo, preço e manutenção antes de descolorir.",
"""<p>Os dois clareiam. O que muda é quanto do cabelo entra no processo e quanto trabalho vem depois.</p>
<h2>Lado a lado</h2><table class="tab"><tr><th></th><th>Luzes</th><th>Platinado</th></tr><tr><td>O que clareia</td><td>Mechas</td><td>Tudo</td></tr><tr><td>Tempo</td><td>Cerca de 1h40</td><td>2h30 a 3h30</td></tr><tr><td>Preço</td><td>R$ 100</td><td>R$ 150 a R$ 200</td></tr><tr><td>Raiz crescendo</td><td>Disfarça</td><td>Aparece em semanas</td></tr></table>
<h2>Seu cabelo aguenta?</h2><p>Tinta preta, progressiva recente e descoloração anterior mudam a resposta. Conte tudo antes. Clarear em duas etapas pode ser melhor do que forçar numa só.</p>
<h2>Nas semanas seguintes</h2><ul><li>Lave menos e com água morna.</li><li>Hidrate toda semana.</li><li>Use matizador se amarelar, sem exagero.</li><li>Evite cloro nos primeiros dias.</li></ul>
<h2>Primeira vez?</h2><p>Comece pelas luzes. Se gostar, o platinado continua disponível. O caminho contrário só se resolve esperando crescer.</p>""",
[("Descoloração arde?", "Pode dar uma leve ardência. Se doer, avise na hora."), ("Posso cortar no mesmo dia?", "Pode. Corte com luzes custa R$ 145 e leva cerca de 2h20.")], 2941855, "Agendar corte e luzes"),

a("alisamento-progressiva-ou-selagem", "Cor e química", "Alisamento, progressiva ou selagem: qual a diferença?", "Alisamento, progressiva ou selagem masculina: diferença", "Alisamento, progressiva e selagem masculina: o que cada um faz no fio, quanto tempo leva, quanto custa e o que avisar antes.", "g-estante", "Estante com produtos na Fiaiz Barbershop", "Três nomes, três resultados. Veja qual é o seu caso.",
"""<p>Os três deixam o cabelo mais comportado, por caminhos diferentes. Escolher pelo nome é a receita da frustração.</p>
<h2>Alisamento</h2><p>Rápido, meia hora de cadeira. Assenta o fio e reduz o volume. Bom para quem quer testar ou só domar as laterais.</p>
<h2>Progressiva</h2><p>Duas horas. O produto e o calor realinham as fibras, e o volume cai mais. O cabelo novo nasce com a textura original.</p>
<h2>Selagem</h2><p>Forma uma película em volta do fio e assenta as escamas. Reduz o arrepiado e dá brilho. Não promete liso total.</p>
<h2>Preços e tempo</h2>{TABELA:3228216,3331376,3411564,3583053}
<h2>Avise antes</h2><p>Química recente, alergia, couro cabeludo irritado e uso de medicamento. Pergunte também qual produto será usado e peça para ver a embalagem. O produto precisa ter registro na Anvisa.</p>
<h2>Depois</h2><p>Siga o tempo de espera para lavar que for indicado na cadeira e durma com o cabelo seco.</p>""",
[("Posso fazer luzes e progressiva juntas?", "Os dois agridem o fio. O mais prudente é separar por algumas semanas e avaliar antes."), ("Serve para cabelo curto?", "Serve. A selagem tem preço próprio para cabelo curto.")], 3331376, "Agendar a progressiva"),
]
