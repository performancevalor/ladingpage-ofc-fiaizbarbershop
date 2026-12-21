# Site da Fiaiz Barbershop (versão 2027)

Site estático em HTML, CSS e JavaScript, sem painel, sem banco e sem dependências. Domínio: https://www.fiaizbarbershop.com.br

## Ver no computador
```
python FONTE/servidor.py
```
Abre em http://localhost:4417

## Mudar alguma coisa
As páginas `.html` são geradas. Edite os arquivos de `FONTE` e rode `python FONTE/gerar.py`.

| O que mudar | Onde |
|---|---|
| Preços, duração, horários, telefone, endereço, nota e avaliações | `FONTE/dados.py` |
| Linha do tempo, comparação 2017/2027, galeria, perguntas, páginas de serviço | `FONTE/conteudo.py` |
| Artigos do blog | `FONTE/artigos.py` |
| Montagem das páginas e SEO | `FONTE/gerar.py` |
| Aparência | `CSS/estilo.css` |
| Menu, comparador, agenda, montagem do atendimento | `JS/site.js` |
| Figuras interativas (fade, barba, pele, fio, retorno) | `JS/explicadores.js` |

Preços e notas foram conferidos em 21/12/2026. Eles não atualizam sozinhos: mudou no Booksy ou no Google, mude em `dados.py`.

## Imagens
Ficam em `MIDIA`, em WebP, com o nome `assunto-largura.webp`. Os tamanhos disponíveis estão em `FONTE/tamanhos.json`; ao trocar uma foto, mantenha o nome e as medidas.

As fotos de 2017 e da fachada atual foram restauradas e ampliadas a partir dos originais do cliente. Capas de alguns artigos são imagens de apoio, e não trabalhos da barbearia.

## Agenda
Os botões abrem o widget do Booksy dentro do site, já no serviço escolhido. Sem JavaScript, o mesmo link abre a página oficial.

## Medição
O Google Tag Manager carrega depois da primeira interação (ou 5 segundos) e não roda no localhost. Eventos: `agendar_click`, `agendar_servico`, `montou_atendimento`, `whatsapp`, `rota`, `google_perfil`, `google_avaliar`, `antes_depois`, `ver_transformacao`.
