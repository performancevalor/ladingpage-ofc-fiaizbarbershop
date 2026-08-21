const business = {
  name: "Fiaiz Barbershop",
  shortName: "Fiaiz",
  foundingYear: 2017,
  phoneInternational: "5511953566780",
  phoneDisplay: "(11) 95356-6780",
  address: {
    street: "Avenida do Contorno, 416",
    district: "Jardim Normandia",
    city: "Guarulhos",
    state: "SP",
    postalCode: "07252-015",
    country: "BR",
    reference: "Próximo à sede do Nova Cidade",
  },
  mapUrl:
    "https://www.google.com/maps/search/?api=1&query=Fiaiz%20Barbershop%2C%20Avenida%20do%20Contorno%20416%2C%20Guarulhos%20SP",
  booksy: {
    profileUrl:
      "https://booksy.com/pt-br/324083_fiaiz-barbershop_barbearias_931546_guarulhos#ba_s=website",
    widgetUrl: "https://booksy.com/widget-2024/index.html",
    businessId: "324083",
    country: "br",
    language: "pt",
  },
  rating: {
    value: 4.9,
    count: 95,
    source: "Booksy",
    checkedAt: "2026-08-21",
  },
  schedule: null,
  scheduleNote: "Veja profissionais, datas e horários disponíveis na agenda online.",
  whatsappMessages: {
    support:
      "Olá! Vim pelo site da Fiaiz Barbershop e fiquei com uma dúvida que não consegui resolver na agenda online.",
  },
  services: [
    {
      name: "Corte",
      price: "R$ 40",
      duration: "40 min",
      variantId: "2941760",
      label: "Mais pedido",
      description:
        "Degradê, tesoura e acabamento alinhado ao seu estilo e à sua rotina.",
    },
    {
      name: "Corte + sobrancelha",
      price: "R$ 50",
      duration: "40 min",
      variantId: "2941846",
      label: "Combo rápido",
      description:
        "Corte completo com alinhamento da sobrancelha para um visual bem resolvido.",
    },
    {
      name: "Corte + barba básica",
      price: "R$ 65",
      duration: "1 h",
      variantId: "3249708",
      label: "Combo clássico",
      description:
        "Corte, barba aparada, contornos definidos e acabamento com máquina ou navalha.",
    },
    {
      name: "Corte + barba premium",
      price: "R$ 70",
      duration: "1 h 10 min",
      variantId: "2941849",
      label: "Upgrade recomendado",
      description:
        "Corte com toalha quente, modelagem detalhada, massagem e finalização premium da barba.",
    },
    {
      name: "Corte + higienização facial",
      price: "R$ 75",
      duration: "1 h",
      variantId: "3493969",
      label: "Cuidado completo",
      description:
        "Corte e cuidado facial na mesma visita para renovar o visual com praticidade.",
    },
    {
      name: "Barba básica",
      price: "R$ 30",
      duration: "30 min",
      variantId: "3249712",
      label: "Manutenção",
      description:
        "Aparo, alinhamento, contornos e acabamento para manter a barba em ordem.",
    },
    {
      name: "Barba premium",
      price: "R$ 40",
      duration: "40 min",
      variantId: "2941761",
      label: "Experiência premium",
      description:
        "Toalha quente, produtos específicos, massagem e modelagem detalhada da barba.",
    },
    {
      name: "Corte + luzes",
      price: "R$ 130",
      duration: "2 h 10 min",
      variantId: "2941855",
      label: "Transformação",
      description:
        "Corte moderno com mechas estratégicas para criar contraste e destacar o acabamento.",
    },
    {
      name: "Platinado",
      price: "R$ 150",
      duration: "2 h 30 min",
      variantId: "2941794",
      label: "Alto impacto",
      description:
        "Transformação completa para um cabelo claro, marcante e cheio de personalidade.",
    },
    {
      name: "Progressiva masculina",
      price: "R$ 100",
      duration: "2 h",
      variantId: "3331376",
      label: "Praticidade",
      description:
        "Redução de volume e frizz para um cabelo alinhado e mais simples de cuidar.",
    },
  ],
  team: [
    { name: "Digão", role: "Fundador e barbeiro", image: "assets/digao.jpg" },
    { name: "Rick", role: "Barbeiro", image: "assets/rick.jpg" },
    { name: "Fernando", role: "Barbeiro", image: "assets/fernando.jpg" },
  ],
  reviews: [
    {
      text:
        "Lucas elogiou a atenção e a prestatividade de Rick e afirmou que pretende voltar.",
      author: "Lucas Lopes",
      detail: "Resumo de avaliação verificada · corte com Rick",
    },
    {
      text:
        "Feliphe destacou o cuidado da equipe com cada cliente e a qualidade dos profissionais.",
      author: "Feliphe",
      detail: "Resumo de avaliação verificada · corte",
    },
    {
      text: "“Ótimo atendimento e serviço, recomendo.”",
      author: "Anderson",
      detail: "Trecho de avaliação verificada · corte com Rick",
    },
  ],
  amenities: [
    "Estacionamento",
    "Pagamento com cartão",
    "Acesso para pessoas com deficiência",
    "Wi-Fi no local",
  ],
  pending: {
    schedule: "Confirmar horários completos antes da publicação.",
    instagram: "Link oficial não confirmado.",
  },
};

export default business;
