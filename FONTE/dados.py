"""Tudo o que muda no dia a dia fica aqui: preços, horários, contatos, nota e avaliações.
Depois de mexer, rode:  python FONTE/gerar.py
"""
SITE = "https://www.fiaizbarbershop.com.br"
NOME = "Fiaiz Barbershop"
DONO = "Rodrigo Fiaiz"
APELIDO = "Digão"
DESDE = 2017
ANO = 2027
GTM = "GTM-PF55PHRM"

TELEFONE = "(11) 95356-6780"
WHATS = "5511953566780"
INSTAGRAM = "https://www.instagram.com/fiaiz.barbershop/"
RUA = "Avenida do Contorno, 416"
BAIRRO = "Jardim Normandia"
CIDADE = "Guarulhos"
CEP = "07252-015"
REFERENCIA = "perto da sede do Nova Cidade, na região dos Pimentas"
GEO = (-23.4484961, -46.4058448)

# Google Meu Negócio (conferido em 21/12/2026)
GOOGLE_NOTA, GOOGLE_QTD = "5,0", 191
GOOGLE_CID = "17430614063613560059"
GOOGLE_PLACE = "ChIJB8VANGdizpQR-0SdtiP75fE"
GOOGLE_PERFIL = f"https://www.google.com/maps?cid={GOOGLE_CID}"
GOOGLE_AVALIAR = f"https://search.google.com/local/writereview?placeid={GOOGLE_PLACE}"
ROTA_GOOGLE = f"https://www.google.com/maps/dir/?api=1&destination=Fiaiz+Barbershop+Avenida+do+Contorno+416+Guarulhos&destination_place_id={GOOGLE_PLACE}"
# Uber e 99: a barbearia já vai como destino; o aplicativo usa o local da pessoa como partida e mostra o valor
_DEST_UBER = f"action=setPickup&pickup=my_location&dropoff[latitude]={GEO[0]}&dropoff[longitude]={GEO[1]}&dropoff[nickname]=Fiaiz%20Barbershop&dropoff[formatted_address]=Avenida%20do%20Contorno%2C%20416%2C%20Guarulhos"
_DEST_99 = f"dropoff_latitude={GEO[0]}&dropoff_longitude={GEO[1]}&dropoff_title=Fiaiz%20Barbershop&deep_link_product_id=316&client_id=MAP_123"
UBER = f"https://m.uber.com/ul/?{_DEST_UBER}"
APP_99 = "https://apps.apple.com/br/app/99-corridas-food-pay/id553663691"  # só no computador
APP_99_IOS = f"taxis99://call?{_DEST_99}"


def _android(caminho, esquema, pacote, reserva):
    from urllib.parse import quote
    return f"intent://{caminho}#Intent;scheme={esquema};package={pacote};S.browser_fallback_url={quote(reserva, safe='')};end"


UBER_ANDROID = _android(f"?{_DEST_UBER}", "uber", "com.ubercab", UBER)
APP_99_ANDROID = _android(f"call?{_DEST_99}", "taxis99", "com.taxis99", "https://play.google.com/store/apps/details?id=com.taxis99")
MAPA = "https://maps.google.com/maps?q=Fiaiz%20Barbershop%2C%20Avenida%20do%20Contorno%2C%20416%2C%20Guarulhos&z=16&output=embed&hl=pt-BR"

# Booksy (conferido em 21/12/2026)
BOOKSY_ID = "324083"
BOOKSY = "https://booksy.com/pt-br/324083_fiaiz-barbershop_barbearias_931546_guarulhos"
BOOKSY_NOTA, BOOKSY_QTD = "5,0", 134

# dia da semana (0 = domingo): (abre, fecha) em horas, ou None quando fecha
HORARIOS = {0: (8, 12), 1: None, 2: (9, 19), 3: (9, 19), 4: (9, 19), 5: (9, 19), 6: (8, 19)}
DIAS = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]


# (id do serviço no Booksy, nome, preço em reais, duração em minutos, descrição curta)
SERVICOS = {
    "combos": ("Combos", "Mais de um cuidado no mesmo horário.", [
        (2941849, "Corte + barboterapia", 75, 75, "O corte completo com a barba premium: toalha quente, navalha e massagem."),
        (3249708, "Corte + barba básica", 70, 60, "Cabelo e barba alinhados na mesma visita."),
        (2941846, "Corte + sobrancelha", 55, 40, "O corte com o acabamento da sobrancelha."),
        (3443415, "Corte + bigode", 60, 50, "Corte e bigode desenhado."),
        (3443412, "Corte + cavanhaque", 65, 55, "Corte com o cavanhaque no contorno certo."),
        (3493969, "Corte + higienização facial", 80, 70, "Corte e limpeza de pele no mesmo horário."),
        (2941851, "Corte + alisamento", 90, 60, "Corte com redução de volume."),
        (2941855, "Corte + luzes", 145, 140, "Corte com mechas claras."),
    ]),
    "cabelo-barba": ("Cabelo e barba", "O dia a dia da cadeira.", [
        (2941760, "Corte", 45, 40, "Corte masculino na tesoura, na máquina ou nos dois."),
        (2941761, "Barboterapia (barba premium)", 45, 40, "Toalha quente, aparo, navalha, massagem e balm."),
        (3249712, "Barba básica", 35, 30, "Aparo, contorno e acabamento."),
        (3443260, "Cavanhaque", 30, 25, "Desenho e manutenção do cavanhaque."),
        (3443261, "Bigode", 25, 20, "Aparo e desenho do bigode."),
        (3557882, "Corte lateral parcial", 30, 25, "Só as laterais, para segurar o corte até a próxima visita."),
        (2941763, "Pezinho", 20, 20, "Contorno de nuca e costeletas."),
        (2941762, "Sobrancelha", 10, 5, "Limpeza e alinhamento."),
        (3435195, "Penteado", 30, 30, "Finalização para uma ocasião especial."),
        (3353334, "Finalização de cachos (básica)", 15, 15, "Definição para cabelo ondulado, cacheado ou crespo."),
    ]),
    "cor-quimica": ("Cor e química", "Pedem conversa antes e tempo na agenda.", [
        (2941796, "Luzes", 100, 100, "Mechas claras sobre a cor natural."),
        (2941794, "Platinado, cabelo curto", 150, 150, "Descoloração completa em cabelo curto."),
        (3583042, "Platinado, cabelo longo", 200, 210, "Descoloração completa em cabelo longo."),
        (3228216, "Alisamento", 45, 30, "Redução de volume e fio mais assentado."),
        (3331376, "Progressiva masculina", 100, 120, "Alinhamento do fio com redução de volume."),
        (3411564, "Selagem, cabelo curto", 100, 100, "Selagem térmica para cabelo curto."),
        (3583053, "Selagem, cabelo longo", 150, 160, "Selagem térmica para cabelo longo."),
        (2941787, "Pigmentação", 35, 35, "Preenche falhas e reforça o contorno."),
    ]),
    "cuidados": ("Pele e cuidados", "Para completar a visita.", [
        (2942492, "Higienização facial", 40, 35, "Remove a oleosidade e ajuda a desobstruir os poros."),
        (3228219, "Hidratação intensa", 15, 15, "Repõe água no fio ressecado."),
        (3411554, "Depilação a cera, nariz", 30, 20, "Remoção dos pelos aparentes."),
        (3411555, "Depilação a cera, orelha", 30, 20, "Remoção dos pelos aparentes."),
        (3411556, "Depilação a cera, nariz e orelha", 40, 30, "Os dois no mesmo horário."),
    ]),
}

# Avaliações públicas do perfil no Google, copiadas como foram escritas
AVALIACOES = [
    ("Victor Hugo", "Melhor barbearia da região, atendimento nota 1000. Corte com o Digão é TOP. Todos os profissionais super experientes!"),
    ("Marina Luna Queiroz", "Excelentes profissionais, atendimento impecável, dedicados e atenciosos, detalhes que fazem total diferença. Merecem muito reconhecimento!"),
    ("William Ferreira", "Já sou cliente a anos e não me arrependo kkk"),
    ("Guilherme Moreira", "Corte e barba muito bom, barbeiro atento a cada detalhe, ganharam um cliente"),
    ("Roberio Vieira", "Os barbeiros são super competentes e o atendimento é muito bom. Preço justo e serviço de qualidade. Recomendo!"),
    ("Higor Pereira Soares", "Barbearia rara de se encontrar, mandam muito bem no corte fora o atendimento que é diferenciado das demais, recomendo!"),
    ("Davi Alencar", "Muito bom a barbearia super indico, vem corta com o Digão"),
    ("Andréia Marques", "Recomendo este estabelecimento de olhos fechados, entregam qualidade nos serviços e um atendimento impecável."),
    ("Elton Frankilin", "O melhor atendimento dos pimentas e região"),
    ("Robergio Passos", "Ótimo antendimento, ótimos profissionais, espaço confortável e acolhedor"),
    ("Assis Silva Sobrinho", "Experiência maravilhosa Atendimento top Resultado surreal"),
    ("Eagle Fashion", "Barbearia top, a melhor dos pimentas!"),
]


def agendar(vid=None):
    """Link oficial da agenda; com o id, já abre no serviço."""
    if not vid:
        return BOOKSY + "?do=open-widget#ba_s=website"
    return f"{BOOKSY}?do=open-widget&variantId={vid}#ba_s=website"


def servico(vid):
    for _, _, itens in SERVICOS.values():
        for s in itens:
            if s[0] == vid:
                return s
    raise KeyError(vid)


def duracao(m):
    h, r = divmod(m, 60)
    return (f"{h}h{r:02d}" if r else f"{h}h") if h else f"{r} min"
