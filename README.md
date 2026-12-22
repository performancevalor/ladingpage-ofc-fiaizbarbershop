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
| Menu, galeria, agenda, atalhos do Uber e do 99 | `JS/site.js` |

Preços e notas foram conferidos em 21/12/2026. Eles não atualizam sozinhos: mudou no Booksy ou no Google, mude em `dados.py`.

## Imagens
Ficam em `MIDIA`, em WebP, com o nome `assunto-largura.webp`. Os tamanhos disponíveis estão em `FONTE/tamanhos.json`; ao trocar uma foto, mantenha o nome e as medidas.

As fotos de 2017 e da fachada atual foram restauradas e ampliadas a partir dos originais do cliente. Capas de alguns artigos são imagens de apoio, e não trabalhos da barbearia.

## Agenda
Os botões abrem o widget do Booksy dentro do site, já no serviço escolhido. Sem JavaScript, o mesmo link abre a página oficial.

## Medição
O Google Tag Manager carrega depois da primeira interação (ou 5 segundos) e não roda no localhost. Eventos: `agendar_click`, `agendar_servico`, `whatsapp`, `rota`, `uber`, `app99`, `google_perfil`, `google_avaliar`.

## Ordem da página inicial

Uma história só; manter ao acrescentar seções (`FONTE/gerar.py`, comentários numerados):

1. Conheça a Fiaiz (fotos que passam sozinhas e números)
2. Quem é o Digão
3. Porta, fachadas e antes e depois
4. Trabalhos
5. Por que confiar
6. Serviços, preços e dúvidas
7. Cuidados (blog)
8. Bairro e avaliações
9. Endereço e capa final

## Publicação
A versão principal (`main`) publica no domínio pela Vercel. Commits deste repositório vão sem linha de coautor. Depois de cada envio, conferir na Vercel se a publicação terminou.

Não anunciar estacionamento nem acesso para PCD: a barbearia não tem. Pets são bem-vindos.
