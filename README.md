# Fiaiz Barbershop — proposta de landing page

Landing page estática, mobile first e sem dependências externas de código. A proposta prioriza clareza do serviço, prova rastreável e agendamento autônomo pelo Booksy.

## Estratégia adotada

- Público principal: homens da região de Jardim Normandia/Nova Cidade que procuram corte, barba ou cuidados masculinos e querem reservar sem depender de atendimento manual.
- Problema prioritário: decidir rapidamente se o serviço, valor, localização e estilo de atendimento combinam com o que a pessoa procura.
- Proposta: apresentar a Fiaiz como uma barbearia próxima, com história real, equipe identificada, valores visíveis e prova social confirmada no Booksy.
- Conversão principal: cabeçalho, hero, história, localização, CTA final e botão móvel levam para a agenda do Booksy.
- Conversão por serviço: cada um dos 10 cards abre o widget oficial da Booksy com o serviço escolhido já pré-selecionado. O link do perfil permanece como fallback caso o navegador bloqueie o modal.
- Suporte: existe apenas um botão de WhatsApp em toda a página, depois das perguntas frequentes. Ele usa o número `+55 11 95356-6780` e deixa claro que o agendamento deve ser feito online.
- Curadoria de oferta: foram mantidos 10 serviços, combinando opções recorrentes de barbearia, combos de fácil decisão, upgrades premium e transformações de maior valor. A lista completa continua disponível na agenda.
- Conceito visual: fundo preto, vermelho principal `#ff0000` e detalhes brancos, seguindo a identidade do site atual. A tipografia combina Barlow Condensed nos títulos e CTAs com Inter nos textos; o cabeçalho usa a logo centralizada, e a fotografia real mantém o caráter autêntico da Fiaiz.

## Fatos confirmados usados na página

- Fiaiz Barbershop, em atividade desde 2017.
- Endereço: Avenida do Contorno, 416, Jardim Normandia, Guarulhos/SP, CEP 07252-015.
- Telefone público: +55 11 95356-6780.
- Nota 4,9 e 95 avaliações no Booksy em 21/08/2026.
- Preços, durações, comodidades e avaliações exibidos conforme o perfil do Booksy consultado em 21/08/2026.
- Identificadores públicos dos 10 serviços conferidos diretamente no fluxo de agendamento da Booksy em 21/08/2026.
- Fotos de Digão, Rick e Fernando reutilizadas do site público atual da própria Fiaiz.

## Pendências antes de publicar

- Confirmar se o WhatsApp informado deve permanecer como canal exclusivo de suporte.
- Solicitar à Fiaiz o código oficial do widget em `Configurações da Empresa > Agendamentos Online > Seu site` antes do deploy. A versão entregue já usa o fluxo público atual com fallback para o perfil, mas o código fornecido pela conta é a integração oficialmente recomendada pela Booksy.
- Confirmar horários completos. Fontes públicas consultadas apresentaram informações divergentes, por isso a página não publica uma grade fixa.
- Confirmar a equipe atual e enviar foto do Jotape, que aparece no Booksy, caso ele deva entrar na seção.
- Confirmar autorização editorial para reproduzir o trecho e os resumos de avaliações verificadas do Booksy.
- Confirmar Instagram oficial e políticas de agendamento/cancelamento, caso devam aparecer.
- Atualizar nota, quantidade de avaliações, preços e duração dos serviços imediatamente antes do deploy.

As informações mutáveis e todas essas pendências estão centralizadas em `business-config.js`.

## Fontes pesquisadas em 21/08/2026

- Site atual: https://www.fiaizbarbershop.com.br/
- Perfil da Fiaiz no Booksy: https://booksy.com/pt-br/324083_fiaiz-barbershop_barbearias_931546_guarulhos
- Documentação do widget Booksy: https://support.booksy.com/hc/pt-br/articles/23480739244434-Como-adicionar-um-widget-de-agendamento-ao-meu-site-WordPress-Joomla-e-outras-plataformas-CMS
- Guia de serviços Booksy: https://support.booksy.com/hc/pt-br/articles/20706548191378-Guia-para-configurar-seus-servi%C3%A7os
- Listagem pública com telefone/endereço: https://www.fresha.com/lp/pt/bt/barbearias/br-s%C3%A3o-paulo/jardim-normandia
- Orientação sanitária de referência: https://www.gov.br/anvisa/pt-br/acessoainformacao/perguntasfrequentes/servicos-de-saude/servicos-de-embelezamento/
- Referências de mercado em Guarulhos: Sala Maison, Emiliano's Barbearia, Barbearia Big Bless, Mr. Sanntana e Gorila Barber Shop.

## Como abrir

No diretório que contém esta pasta, execute:

```powershell
python -m http.server 4173 --directory outputs/fiaiz-landing
```

Depois acesse `http://127.0.0.1:4173/`.

## Orçamento técnico

- Sem framework, analytics, pixel, fonte web ou biblioteca de ícones.
- JavaScript próprio, usado para centralizar dados, renderizar conteúdo repetitivo e abrir o serviço pré-selecionado no widget Booksy.
- Aproximadamente 0,9 MB de imagens locais no total, sem vídeo ou imagem pesada de banco externo.
- Nenhum mapa incorporado: o Google Maps abre apenas após ação do visitante.
