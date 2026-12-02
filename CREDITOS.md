# Créditos das imagens, fontes e marca

## Imagens das páginas (assets/fotos/)

Todas as imagens são **ilustrativas e foram geradas por inteligência artificial** (modelo gpt-image-2.5-flare, pelo Figma AI) em 30/11/2026, com atenção à diversidade da população brasileira (pessoas negras, brancas, indígenas, de origem asiática e famílias multirraciais). Elas não mostram pessoas reais, a equipe, o escritório ou clientes da GERMAX. A pedido da empresa, o site não exibe a etiqueta "Imagem ilustrativa" sobre as fotos.

Os arquivos originais em PNG estão no arquivo do Figma "GERMAX — Imagens do site".

| Arquivo | Onde aparece | O que mostra |
|---|---|---|
| abertura.webp | Página inicial (carrossel, foto 1) | Família negra em frente de casa, com uma caminhonete ao lado |
| residencial.webp | Carrossel (foto 2) e Seguro residencial | Fachada de casa térrea com portão, jardim e mangueira |
| automovel.webp | Carrossel (foto 3) e Seguro de automóvel | Carro em rodovia que atravessa o cerrado |
| rural.webp | Carrossel (foto 4) e Seguro rural | Colheitadeira colhendo soja ao pôr do sol |
| motocicleta.webp | Seguro de motocicleta | Motociclista de capacete fechado em rua de cidade do interior |
| vida.webp | Seguro de vida | Família de três gerações e várias origens na varanda |
| empresarial.webp | Seguro empresarial | Dono nipo-brasileiro de loja agropecuária |
| saude.webp | Plano e seguro saúde | Médica negra atendendo um senhor indígena e a filha |
| outros.webp | Outros seguros | Mala, notebook, câmera e celular sobre uma mesa |
| atendimento.webp | Página inicial, seção "Conheça a GERMAX" | Casal inter-racial conversando com uma atendente (não é o escritório da GERMAX) |
| sobre-cidade.webp | Página Sobre, abertura | Avenida comercial de cidade do interior de MT ao entardecer (não é Confresa) |
| sobre-orientacao.webp | Página Sobre, "Quem somos" | Atendente explicando um documento a um produtor rural (não é a equipe da GERMAX) |
| sobre-campo.webp | Página Sobre, "Como atendemos" | Produtora rural e consultor na beira de uma lavoura de soja |

Cada imagem tem duas versões: `<nome>.webp` (1280 px) e `<nome>-640.webp` (640 px, para celular).

### Pendente: fotografias reais

O pedido original prevê **fotografias reais tiradas no Brasil**. Para trocar uma imagem:

1. Use fotos próprias da GERMAX ou de um banco com licença de uso comercial (como Unsplash ou Pexels).
2. Salve cada foto em `fotos-originais/` com o mesmo nome da tabela acima (por exemplo, `rural.jpg`).
3. Rode `python3 gerar.py`.
4. Atualize esta tabela com o autor, a fonte e a licença de cada foto.


## Fontes (fonts/)

- **Cormorant Garamond**: Christian Thalmann (Catharsis Fonts), licença SIL Open Font License 1.1. Ver `fonts/LICENSE-Cormorant-Garamond.txt`.
- **Manrope**: Mikhail Sharanda, licença SIL Open Font License 1.1. Ver `fonts/LICENSE-Manrope.txt`.

Os arquivos vieram dos pacotes @fontsource/cormorant-garamond e @fontsource/manrope (versão 5.3.0), apenas no subconjunto latino.

## Marca

A logomarca GERMAX Administradora de Seguros (`assets/logo-germax*.webp`) pertence à GERMAX e foi aplicada a partir do arquivo original enviado pela empresa, sem alterações.

## Ícone do WhatsApp

O ícone preto e dourado (`assets/whatsapp-112.webp` e `whatsapp-224.webp`) foi fornecido pela GERMAX em 30/11/2026. Ele aparece no atalho flutuante e nos botões "Falar no WhatsApp". WhatsApp é marca registrada da Meta.
