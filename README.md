# Site GERMAX Administradora de Seguros

Site estático em HTML, CSS e JavaScript puros, sem dependências. Para ver o site, abra o `index.html` direto no navegador. Ele funciona em qualquer hospedagem com HTTPS (Render, Vercel, Netlify, hospedagem compartilhada etc.).

## Estrutura
- `index.html`: página inicial (abertura com carrossel, destaques, modalidades, apresentação, diferenciais, etapas da cotação, contato).
- `seguros/*.html`: uma página por modalidade (8).
- `sobre.html`, `cotacao.html`, `contato.html`, `privacidade.html`.
- `css/site.css`, `js/site.js`.
- `fonts/`: fontes locais (Cormorant Garamond e Manrope) e suas licenças.
- `assets/`: logomarca, ícones do navegador e `fotos/` (WebP).
- `fotos-originais/`: pasta de entrada para trocar fotos (não precisa ir para a hospedagem).
- `sitemap.xml`, `robots.txt`.
- `CREDITOS.md`: créditos das imagens, das fontes e da marca.
- `gerar.py`: gera todas as páginas a partir dos textos e dados.

## Como editar
Os textos e os dados ficam em `gerar.py`. Depois de editar, rode:

    python3 gerar.py

Para trocar uma foto, salve o arquivo novo em `fotos-originais/` com o mesmo nome (por exemplo, `rural.jpg`) e rode o comando acima. O script converte a foto para WebP em dois tamanhos e atualiza as páginas. A conversão usa o Pillow (`pip install pillow`).

## Carrossel da abertura
As fotos se alternam a cada 3 segundos, nesta ordem: família, residência, automóvel e colheita. A ordem fica na lista `CARROSSEL` em `gerar.py`. O carrossel não tem controles visíveis, fica parado quando o visitante ativa "reduzir movimento" no sistema e pausa quando a aba fica oculta.

## Mascote (Max, o falcão quiri-quiri)
Personagem original: um falcão quiri-quiri (*Falco sparverius*), com asas cinza-azuladas, dorso e cauda ferrugem e as listras pretas no rosto. Desenhado em SVG (`FALCAO_SVG` em `gerar.py`). Fica no canto inferior esquerdo, pisca e, uma vez por visita, mostra uma dica curta que muda conforme a página (cotação da modalidade, WhatsApp etc.). As dicas ficam em `dica_mascote()`. A dica fecha sozinha depois de 15 segundos e não abre enquanto o aviso de cookies estiver na tela. O link "Não mostrar mais" faz o Max sair voando e o esconde por 7 dias; enquanto ele estiver escondido, aparece no rodapé o botão "Mostrar o Max de novo", que o traz de volta voando. As animações ficam paradas com "reduzir movimento" ativo.

## Cotação
O formulário valida os campos, monta a mensagem e abre o WhatsApp (66) 98426-1760 com a modalidade escolhida, para o visitante revisar e enviar. Nenhum dado fica salvo no site. Os botões "Quero uma cotação" abrem `cotacao.html#modalidade` com o seguro já selecionado. Os botões de contato direto usam a mensagem "Olá, gostaria de uma cotação de seguro."

## Publicação no Render
O arquivo `render.yaml` já configura tudo: Static Site, sem etapa de build, publicando a raiz, com os cabeçalhos de segurança e de cache. No Render, use **New > Blueprint** e escolha o repositório. Quando tiver o domínio, descomente `domains` no `render.yaml`.

## Segurança (cabeçalhos)
Já estão no `render.yaml`. Para configurar à mão, em Settings > Headers, use o caminho `/*`:

- `Content-Security-Policy`: `default-src 'self'; script-src 'self' 'sha256-GrvXHy8fjsIjv+R703aJDAUtNLFJVO4ThTfG2fuRN6Y='; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; base-uri 'self'; form-action 'none'; object-src 'none'; frame-ancestors 'none'`
- `X-Content-Type-Options`: `nosniff`
- `Referrer-Policy`: `strict-origin-when-cross-origin`
- `Permissions-Policy`: `camera=(), microphone=(), geolocation=()`
- `Strict-Transport-Security`: `max-age=31536000`

## Antes de publicar
1. Texto regulatório definitivo: validar com a GERMAX. Ele aparece no rodapé e em `privacidade.html#aviso`.
2. Número SUSEP: oculto a pedido da empresa. Para exibir, preencha `SUSEP_NUMERO` em `gerar.py`.
3. Razão social e CNPJ.
4. Coberturas e perguntas frequentes de cada modalidade: validar com o responsável técnico.
5. Política de Privacidade: revisão jurídica e prazo de guarda dos dados.
6. Fotografias: as atuais são ilustrativas, geradas por IA. Se quiser fotos reais, veja `CREDITOS.md`.
7. Ferramenta de análise, se for usada: colar o código na função `carregarAnalise` em `js/site.js`.
8. `SITE_URL`: preencher com o domínio (gera canonical, sitemap e robots corretos).
9. `MODO_REVISAO = False` para tirar a faixa de revisão.
