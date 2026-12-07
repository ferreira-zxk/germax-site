"""Gera as páginas HTML do site da GERMAX Administradora de Seguros.

Uso:  python3 gerar.py
Edite os dados e textos neste arquivo e rode de novo. CSS em css/site.css, scripts em js/site.js.
Itens marcados com pendente() aparecem destacados no site até serem confirmados.
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).parent

# ---------------------------------------------------------------- Configuração
SITE_URL = ""            # Ex.: "https://www.seudominio.com.br" (sem barra no fim). Vazio = sem canonical.
MODO_REVISAO = False     # Mostra a faixa "Versão para revisão" no topo. Use False ao publicar.
SUSEP_NUMERO = ""        # Opcional. Vazio = o número do registro não aparece no site.
HORARIO = "Segunda, das 8h às 17h30. Terça a sexta, das 8h30 às 17h30. Sábado e domingo, fechado."

EMPRESA = "GERMAX Administradora de Seguros"
RESPONSAVEL = "Gercimar Alves da Cruz"
WHATS_EXIBIR = "(66) 98426-1760"
WHATS_NUM = "5566984261760"
EMAIL = "germaxcorretora@outlook.com"
INSTAGRAM = "https://www.instagram.com/germaxcorretora/"
REGIAO = "Confresa-MT e região do Vale do Araguaia"
ENDERECO = "Avenida Canaã, 88, Centro, Confresa-MT, CEP\u00a078652\u2011000"
ENDERECO_DET = "1º piso, sobre o Banco Santander"
# Endereço atual: Av. Canaã, 88 (prédio do Banco Santander, 1º piso).
# O link usa as coordenadas do prédio. O cadastro antigo da GERMAX no Google Maps aponta para outro ponto.
GEO = (-10.6512975, -51.571535)
# Link direto para escrever uma avaliação no Perfil da Empresa da GERMAX no Google
PLACE_ID_GOOGLE = "ChIJ6X9JrMkJGpMRH5xEN3u1dQM"
AVALIAR = f"https://search.google.com/local/writereview?placeid={PLACE_ID_GOOGLE}"
CEP = "78652-000"
MAPA = f"https://www.google.com/maps/search/?api=1&query={GEO[0]},{GEO[1]}"


def pendente(texto="a confirmar"):
    return f'<span class="pendente">{texto}</span>'


def wa(texto="Olá, gostaria de uma cotação de seguro."):
    return f"https://wa.me/{WHATS_NUM}?text={quote(texto)}"


def susep(antes="Registro SUSEP ", depois=""):
    """Trecho com o número do registro SUSEP; some do site quando SUSEP_NUMERO está vazio."""
    return f"{antes}{html.escape(SUSEP_NUMERO)}{depois}" if SUSEP_NUMERO else ""


def horario_base():
    return html.escape(HORARIO) if HORARIO else pendente("horário a confirmar")


def horario():
    return (f'{horario_base()}<br><span class="pequeno">Para confirmar o atendimento, consulte pelo '
            f'<a href="{wa()}" rel="noopener">WhatsApp</a>.</span>')


# Logomarca oficial horizontal (arquivo original enviado pelo cliente no briefing).
# Fundo removido, sem alteração de cores, proporções ou posição dos elementos.
# Versão escura (#1C1600) sobre fundo claro; versão dourada oficial sobre o rodapé preto.
LOGO_ALT = "GERMAX Administradora de Seguros"


def logo(r, dourada=False):
    if dourada:
        return f'<img src="{r}assets/logo-germax-dourada.webp" alt="{LOGO_ALT}" width="948" height="240">'
    # Cabeçalho: versão escura no tema claro e versão dourada no tema escuro (troca feita pelo CSS)
    return (f'<img class="logo-claro" src="{r}assets/logo-germax.webp" alt="{LOGO_ALT}" width="943" height="240">'
            f'<img class="logo-escuro" src="{r}assets/logo-germax-dourada.webp" alt="{LOGO_ALT}" width="948" height="240">')

# ---------------------------------------------------------------- Ícones (traço linear)
ICONES = {
    "automovel": '<path d="M3 16v-4l1.8-4.2A2 2 0 0 1 6.6 6.5h10.8a2 2 0 0 1 1.8 1.3L21 12v4"/><path d="M3 12h18"/><path d="M3 16h2m4 0h6m4 0h2"/><circle cx="7" cy="16.5" r="2"/><circle cx="17" cy="16.5" r="2"/>',
    "motocicleta": '<circle cx="5.5" cy="16" r="3.5"/><circle cx="18.5" cy="16" r="3.5"/><path d="M5.5 16l3.5-6h5.5l4 6"/><path d="M14.5 10L13 6h3"/><path d="M9 10l2.5 6h2"/>',
    "vida": '<circle cx="9" cy="7.5" r="3"/><path d="M3.5 20v-.5a5.5 5.5 0 0 1 11 0v.5"/><circle cx="17" cy="9" r="2.4"/><path d="M15.6 14.3A4.6 4.6 0 0 1 21 18.8v1.2"/>',
    "residencial": '<path d="M3 11l9-7 9 7"/><path d="M5 9.5V20h14V9.5"/><path d="M10 20v-6h4v6"/>',
    "empresarial": '<path d="M4 10v10h16V10"/><path d="M3 10l1.6-5h14.8L21 10"/><path d="M3 10a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M10 20v-5h4v5"/>',
    "saude": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/><path d="M8 12.5h2.2l1-2 2 4 1-2H16"/>',
    "rural": '<path d="M12 21V9"/><path d="M12 14c-3.2 0-5-2-5-5 3.2 0 5 2 5 5z"/><path d="M12 11.5c0-3 1.8-5 5-5 0 3-1.8 5-5 5z"/><path d="M4 21h16"/>',
    "outros": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12h7M12 8.5v7"/>',
}
ICO_DESTAQUE = {
    "anos": '<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="8.5"/>',
    "humano": '<path d="M4 18.5V7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H8z"/><path d="M8.5 10h7M8.5 13h4"/>',
    "local": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
}
ICO_CONTATO = {
    "email": '<rect x="3.5" y="5.5" width="17" height="13" rx="1.5"/><path d="M4 7l8 6 8-6"/>',
    "instagram": '<rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.6"/><path d="M16.8 7.2h.01"/>',
    "pessoa": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20v-.5a7 7 0 0 1 14 0v.5"/>',
}
ICO_ESTRELA = '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>'
ICO_CHECK = '<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ICO_WA_PATH = '<path d="M4 20l1.2-3.6A8 8 0 1 1 8 19.2z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.6-2-1-1 .8a3.6 3.6 0 0 1-1.7-1.7l.8-1-1-2z"/>'
ICO_WA = f'<svg viewBox="0 0 24 24" aria-hidden="true" class="ico ico-wa">{ICO_WA_PATH}</svg>'


def icone(slug):
    return f'<svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICONES[slug]}</svg>'


# ---------------------------------------------------------------- Ilustração da região
def _cena_base():
    s = 7
    def rnd():
        nonlocal s
        s = s * 16807 % 2147483647
        return s / 2147483647
    copas = "".join(
        f'<ellipse cx="{x + rnd() * 14:.0f}" cy="{412 - rnd() * 10:.0f}" rx="{14 + rnd() * 14:.0f}" ry="{7 + rnd() * 5:.0f}"/>'
        for x in range(0, 1600, 34)
    )
    fileiras = "".join(
        f'<path d="M{1006 - i * 4} {462 + i * 14}L1600 {442 + i * 15.5:.1f}"/>' for i in range(8)
    )
    arvores = "".join(
        f'<use href="#arv" transform="translate({x} {y}) scale({k})"/>'
        for x, y, k in [(40, 506, .95), (560, 508, .8), (902, 512, 1.15), (962, 474, .75), (872, 452, .55), (1582, 438, .7)]
    )
    return f'''<defs><linearGradient id="g-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6F2EA"/><stop offset="1" stop-color="#E7D3A6"/></linearGradient>
<g id="arv"><path d="M0 0c-3-14 5-22 1-34s6-16 3-26" fill="none" stroke="#2A2621" stroke-width="5" stroke-linecap="round"/><ellipse cx="4" cy="-62" rx="36" ry="19" fill="#5E5238"/><ellipse cx="-16" cy="-55" rx="20" ry="12" fill="#5E5238"/><ellipse cx="12" cy="-70" rx="22" ry="8" fill="#7D6E4A"/></g></defs>
<rect width="1600" height="700" fill="url(#g-ceu)"/>
<circle cx="1240" cy="318" r="118" fill="#EBD5A2" opacity=".55"/><circle cx="1240" cy="318" r="62" fill="#D5B06A"/>
<path d="M0 392C180 352 360 372 540 356S880 334 1060 356 1400 340 1600 364V440H0Z" fill="#D2C3A0"/>
<g fill="#8E7B51">{copas}</g>
<path d="M0 420C320 404 700 414 1000 406S1420 398 1600 408V560H0Z" fill="#A38D5F"/>
<path d="M0 548C400 542 1200 552 1600 542V600H0Z" fill="#5C4E36"/>
<path d="M1010 452L1600 432V572H984Z" fill="#B99A55"/>
<g stroke="#96793A" stroke-width="3" fill="none">{fileiras}</g>
<rect x="1420" y="352" width="62" height="130" fill="#EFE7D8"/><rect x="1420" y="352" width="26" height="130" fill="#D6CBB4"/><path d="M1414 354L1451 318 1488 354Z" fill="#2A2621"/><path d="M1420 392h62M1420 432h62" stroke="#BFB197" stroke-width="2"/>
<rect x="1496" y="382" width="44" height="100" fill="#EFE7D8"/><rect x="1496" y="382" width="18" height="100" fill="#D6CBB4"/><path d="M1491 384L1518 358 1545 384Z" fill="#2A2621"/>
<g transform="translate(1160 470)"><rect x="56" y="0" width="44" height="54" fill="none" stroke="#111" stroke-width="5"/><rect x="50" y="-6" width="56" height="8" fill="#111"/><rect x="22" y="12" width="5" height="22" fill="#111"/><rect x="0" y="34" width="62" height="20" rx="3" fill="#B78A3C"/><rect x="56" y="30" width="44" height="24" fill="#B78A3C"/><circle cx="88" cy="62" r="28" fill="#111"/><circle cx="88" cy="62" r="10" fill="#D5B06A"/><circle cx="20" cy="68" r="17" fill="#111"/><circle cx="20" cy="68" r="6" fill="#D5B06A"/></g>
{arvores}
<rect x="104" y="336" width="282" height="16" fill="#111"/><rect x="112" y="352" width="266" height="148" fill="#F6F2EA"/><rect x="112" y="352" width="266" height="10" fill="#DDD2BE"/><rect x="132" y="368" width="226" height="28" fill="#111"/><path d="M150 382h190" stroke="#B78A3C" stroke-width="3"/><path d="M120 404h250l-10 22H130Z" fill="#B78A3C"/><path d="M152 404v22M184 404v22M216 404v22M248 404v22M280 404v22M312 404v22M344 404v22" stroke="#9A7330" stroke-width="2"/><rect x="134" y="434" width="64" height="48" fill="#D5B06A"/><rect x="290" y="434" width="70" height="48" fill="#D5B06A"/><path d="M166 434v48M325 434v48" stroke="#B78A3C" stroke-width="3"/><rect x="216" y="432" width="56" height="68" fill="#2A2621"/>
<rect x="398" y="384" width="140" height="12" fill="#2A2621"/><rect x="404" y="396" width="128" height="104" fill="#EFE7D8"/><rect x="404" y="396" width="34" height="104" fill="#DDD2BE"/><circle cx="468" cy="424" r="17" fill="#111"/><path d="M468 414v20M458 424h20" stroke="#D5B06A" stroke-width="5" stroke-linecap="round"/><rect x="414" y="452" width="30" height="24" fill="#D5B06A"/><rect x="456" y="450" width="36" height="50" fill="#2A2621"/>
<rect x="790" y="336" width="20" height="44" fill="#2A2621"/><rect x="600" y="398" width="240" height="102" fill="#F6F2EA"/><rect x="600" y="398" width="52" height="102" fill="#E6DCCB"/><path d="M578 404L720 316 862 404Z" fill="#111"/><path d="M720 316L862 404H836L720 334Z" fill="#3A352D"/><rect x="600" y="404" width="240" height="6" fill="#D6CBB4"/><circle cx="720" cy="372" r="11" fill="#D5B06A"/><rect x="626" y="424" width="42" height="34" fill="#D5B06A"/><rect x="772" y="424" width="42" height="34" fill="#D5B06A"/><path d="M647 424v34M626 441h42M793 424v34M772 441h42" stroke="#B78A3C" stroke-width="3"/><rect x="700" y="430" width="40" height="70" fill="#2A2621"/>
<circle cx="652" cy="478" r="12" fill="#6B4E33"/><path d="M637 494q15-8 30 0l5 66h-40z" fill="#111"/><circle cx="694" cy="482" r="11" fill="#8A6646"/><path d="M680 497q14-7 28 0l6 63h-40z" fill="#B78A3C"/><path d="M709 526l13 7" stroke="#B78A3C" stroke-width="5" stroke-linecap="round"/><circle cx="732" cy="510" r="9" fill="#6B4E33"/><path d="M722 522q10-5 20 0l3 38h-26z" fill="#F6F2EA"/>
<rect y="584" width="1600" height="116" fill="#1E1C19"/><path d="M0 592H1600" stroke="#8C8273" stroke-width="3"/><path d="M0 646H1600" stroke="#B78A3C" stroke-width="5" stroke-dasharray="44 34"/>
<ellipse cx="386" cy="660" rx="140" ry="8" fill="#0D0C0A"/><path d="M250 630L262 600Q268 591 282 590L332 588 368 562Q375 556 388 556H452Q465 556 473 564L502 590 514 593Q522 597 522 608V628Q522 636 514 636H258Q250 636 250 630Z" fill="#EFE7D8"/><path d="M250 616H522V628Q522 636 514 636H258Q250 636 250 630Z" fill="#CFC3AC"/><path d="M378 566H448L476 590H354Z" fill="#2A2621"/><path d="M418 566V590" stroke="#EFE7D8" stroke-width="5"/><rect x="508" y="600" width="12" height="7" fill="#D5B06A"/><circle cx="300" cy="638" r="21" fill="#111"/><circle cx="300" cy="638" r="8" fill="#D5B06A"/><circle cx="470" cy="638" r="21" fill="#111"/><circle cx="470" cy="638" r="8" fill="#D5B06A"/>
<ellipse cx="1046" cy="668" rx="70" ry="6" fill="#0D0C0A"/><circle cx="1000" cy="646" r="22" fill="#111" stroke="#8C8273" stroke-width="3"/><circle cx="1000" cy="646" r="7" fill="#D5B06A"/><circle cx="1092" cy="646" r="22" fill="#111" stroke="#8C8273" stroke-width="3"/><circle cx="1092" cy="646" r="7" fill="#D5B06A"/><path d="M1000 646L1020 604M1036 622L1092 646" stroke="#CFC3AC" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M1014 616Q1030 598 1062 602L1076 614 1040 626Z" fill="#B78A3C"/><path d="M1062 604h32l-6 9h-26Z" fill="#111"/><path d="M1014 600h14" stroke="#CFC3AC" stroke-width="5" stroke-linecap="round"/><path d="M1058 580L1074 578 1084 610 1058 612Z" fill="#EFE7D8"/><path d="M1062 588L1024 600" stroke="#EFE7D8" stroke-width="8" stroke-linecap="round"/><path d="M1066 610L1050 628 1058 640" stroke="#3A352D" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="1064" cy="566" r="14" fill="#D5B06A"/><path d="M1052 566h12" stroke="#111" stroke-width="5"/>'''


CENA = _cena_base()

# ---------------------------------------------------------------- Fotografias
# Imagens ilustrativas geradas por IA (arquivo Figma "GERMAX — Imagens do site").
# Coloque os PNG/JPG exportados em fotos-originais/ com estes nomes (ex.: fotos-originais/rural.png)
# e rode gerar.py: ele cria assets/fotos/<nome>.webp e <nome>-640.webp e troca a ilustração pela foto.
FOTOS = {
    "abertura": "Família negra sorrindo em frente de casa no fim da tarde, com a filha pequena no colo e uma caminhonete ao lado",
    "automovel": "Carro prata em uma rodovia que atravessa o cerrado ao pôr do sol",
    "motocicleta": "Motociclista de capacete fechado pilotando por uma rua de cidade do interior",
    "vida": "Família de três gerações, com avó negra, pais e duas crianças, rindo junta na varanda de casa",
    "residencial": "Fachada de casa térrea com portão, jardim e mangueira",
    "empresarial": "Dono nipo-brasileiro de uma loja de produtos agropecuários organizando as prateleiras",
    "saude": "Médica negra conversando com um senhor indígena e a filha em um consultório",
    "rural": "Colheitadeira colhendo soja ao pôr do sol, com caminhão graneleiro ao lado",
    "outros": "Mala, notebook, câmera e celular sobre uma mesa, com mãos apoiadas em um documento",
    "sobre-cidade": "Avenida comercial de uma cidade do interior de Mato Grosso ao entardecer, com palmeiras no canteiro central",
    "sobre-orientacao": "Atendente explicando um documento a um produtor rural de chapéu de palha, em uma mesa de escritório",
    "sobre-campo": "Produtora rural e um consultor apertando as mãos ao lado de uma caminhonete, na beira de uma lavoura de soja",
    "atendimento": "Casal formado por um homem negro e uma mulher branca conversando com uma atendente sobre um documento",
}


def preparar_fotos():
    origem, destino = RAIZ / "fotos-originais", RAIZ / "assets" / "fotos"
    if not origem.is_dir():
        return
    try:
        from PIL import Image
    except ImportError:
        print("Instale o Pillow (pip install pillow) para converter as fotos.")
        return
    destino.mkdir(parents=True, exist_ok=True)
    for nome in FOTOS:
        fonte = next((origem / f"{nome}{ext}" for ext in (".png", ".jpg", ".jpeg", ".webp")
                      if (origem / f"{nome}{ext}").exists()), None)
        if not fonte:
            continue
        img = Image.open(fonte).convert("RGB")
        for largura, sufixo in ((1280, ""), (640, "-640")):
            copia = img.copy()
            copia.thumbnail((largura, largura * 3 // 4))
            copia.save(destino / f"{nome}{sufixo}.webp", quality=80, method=6)


def figura(nome, viewbox, rotulo, r):
    """Foto em assets/fotos/ quando existir; senão, a ilustração da região."""
    if (RAIZ / "assets" / "fotos" / f"{nome}.webp").exists():
        base = f"{r}assets/fotos/{nome}"
        return (f'<figure class="quadro foto"><img src="{base}.webp" srcset="{base}-640.webp 640w, {base}.webp 1280w" '
                f'sizes="(min-width: 900px) 50vw, 100vw" width="1280" height="960" alt="{html.escape(FOTOS[nome])}" '
                f'decoding="async"></figure>')
    return f'<figure class="quadro">{cena(viewbox, rotulo)}</figure>'


CARROSSEL = ["abertura", "residencial", "automovel", "rural"]


def carrossel(r):
    """Quatro fotos que se alternam a cada 3 s (js/site.js), sem controles visíveis."""
    imgs = "".join(
        f'<img src="{r}assets/fotos/{n}.webp" srcset="{r}assets/fotos/{n}-640.webp 640w, {r}assets/fotos/{n}.webp 1280w" '
        f'sizes="100vw" width="1280" height="960" alt="" decoding="async"'
        f'{" class=\"ativo\" fetchpriority=\"high\"" if i == 0 else ""}>'
        for i, n in enumerate(CARROSSEL))
    return (f'<figure class="carrossel" data-carrossel role="img" aria-label="Fotos ilustrativas: família negra em frente de casa, '
            f'residência, automóvel na estrada e colheita de soja">{imgs}</figure>')


def cena(viewbox, rotulo):
    return (f'<svg viewBox="{viewbox}" preserveAspectRatio="xMidYMid slice" role="img" '
            f'aria-label="{html.escape(rotulo)}" focusable="false">{CENA}</svg>')


# ---------------------------------------------------------------- Modalidades
# Coberturas: possibilidades comuns no mercado, sujeitas à validação da GERMAX e de cada seguradora.
MODALIDADES = [
    dict(slug="automovel", nome="Automóvel", titulo="Seguro de automóvel", cta="seguro de automóvel",
         resumo="Proteção para seu veículo e mais tranquilidade no dia a dia.",
         intro="Para quem usa o carro no trabalho, com a família ou nas viagens pela região. A GERMAX ajuda você a comparar opções e entender o que cada uma inclui antes de contratar.",
         vb="220 445 345 255", img="Ilustração de um carro na estrada",
         para=["Quem usa o carro todos os dias, na cidade ou na estrada",
               "Famílias que dependem do veículo na rotina",
               "Quem acabou de comprar um carro, novo ou usado",
               "Profissionais que usam o veículo para trabalhar"],
         cob=["Colisão, incêndio, roubo e furto do veículo",
              "Danos materiais e corporais causados a terceiros",
              "Assistência 24 horas, como guincho e chaveiro",
              "Vidros, faróis e retrovisores",
              "Carro reserva"],
         faq=[("O que preciso informar para cotar?", "Para começar, seu nome e um contato. Na conversa, pedimos dados do veículo, como modelo e ano, e informações sobre quem dirige com mais frequência."),
              ("O valor do seguro é igual para todos?", "Não. O preço depende do perfil de quem dirige, do veículo, da região e das coberturas escolhidas. Por isso, cada cotação é feita para o seu caso."),
              ("Posso escolher só algumas coberturas?", "Em muitos casos, sim. Explicamos as opções disponíveis para você escolher o que faz sentido para o seu uso.")]),
    dict(slug="motocicleta", nome="Motocicleta", titulo="Seguro de motocicleta", cta="seguro de moto",
         resumo="Opções para quem precisa estar protegido em cada trajeto.",
         intro="Para quem usa a moto para trabalhar, estudar ou se deslocar pela cidade. Explicamos as opções de proteção para a moto e para quem pilota.",
         vb="900 445 345 255", img="Ilustração de uma pessoa pilotando uma moto",
         para=["Quem usa a moto como principal meio de transporte",
               "Entregadores e profissionais que trabalham sobre duas rodas",
               "Quem pilota na cidade e nas estradas da região",
               "Quem quer proteger uma moto nova ou recém-comprada"],
         cob=["Roubo e furto da motocicleta",
              "Colisão e incêndio",
              "Danos causados a terceiros",
              "Acidentes pessoais do piloto",
              "Assistência 24 horas, como guincho"],
         faq=[("Toda seguradora aceita qualquer moto?", "Não. A aceitação varia conforme o modelo, o uso e a seguradora. Na cotação, verificamos quais opções estão disponíveis para a sua moto."),
              ("Uso a moto para trabalhar. Preciso informar?", "Sim. O uso profissional muda a análise e as condições do seguro. Informar corretamente evita problemas na hora de acionar."),
              ("Quais dados preciso ter em mãos?", "Modelo, ano e placa da moto, além dos dados de quem pilota. Pedimos só o que for necessário em cada etapa.")]),
    dict(slug="vida", nome="Vida", titulo="Seguro de vida", cta="seguro de vida",
         resumo="Cuidado para você e quem faz parte da sua história.",
         intro="Um seguro pensado para apoiar sua família em momentos difíceis. Ajudamos você a definir valores e coberturas que combinam com a sua realidade.",
         vb="566 392 270 202", img="Ilustração de uma família em frente de casa",
         para=["Quem tem filhos ou outras pessoas que dependem da sua renda",
               "Quem quer deixar a família mais amparada",
               "Autônomos e profissionais liberais",
               "Empresas que desejam oferecer proteção à equipe"],
         cob=["Indenização aos beneficiários em caso de morte",
              "Invalidez permanente por acidente",
              "Diagnóstico de doenças graves",
              "Assistência funeral",
              "Diárias por incapacidade temporária"],
         faq=[("Quem pode ser beneficiário?", "Você indica as pessoas que vão receber a indenização, conforme as regras do produto contratado."),
              ("Como é definido o valor do seguro?", "Depende da idade, do capital escolhido e das coberturas incluídas. Mostramos simulações para você comparar."),
              ("Preciso fazer exame médico?", "Depende do produto e do valor contratado. Em geral, a seguradora pede uma declaração de saúde. Explicamos cada etapa antes de você decidir.")]),
    dict(slug="residencial", nome="Residencial", titulo="Seguro residencial", cta="seguro residencial",
         resumo="Proteção para sua casa, seu patrimônio e sua rotina.",
         intro="Para quem mora em casa ou apartamento, próprio ou alugado. O seguro pode proteger o imóvel e os bens dentro dele, além de oferecer serviços para o dia a dia.",
         vb="560 296 320 240", img="Ilustração de uma casa com janelas iluminadas",
         para=["Proprietários de casa ou apartamento",
               "Quem mora de aluguel e quer proteger seus bens",
               "Famílias que querem serviços de assistência para a casa",
               "Quem tem casa de campo ou de temporada"],
         cob=["Incêndio, queda de raio e explosão",
              "Danos elétricos em aparelhos e instalações",
              "Roubo e furto de bens",
              "Vendaval e granizo",
              "Assistência com chaveiro, encanador e eletricista"],
         faq=[("Quem mora de aluguel pode contratar?", "Sim. Nesse caso, o seguro pode proteger seus bens e sua responsabilidade como morador, conforme o produto escolhido."),
              ("Quanto custa um seguro residencial?", "O valor varia conforme o imóvel, a região e as coberturas escolhidas. A cotação mostra o custo de cada opção."),
              ("Os serviços de assistência têm limite?", "Sim. Cada produto define quais serviços estão incluídos e quantas vezes podem ser usados. Explicamos tudo antes da contratação.")]),
    dict(slug="empresarial", nome="Empresarial", titulo="Seguro empresarial", cta="seguro empresarial",
         resumo="Soluções para apoiar a continuidade do seu negócio.",
         intro="Para comércios, escritórios, prestadores de serviço e pequenas indústrias. Entendemos a sua operação para indicar proteções para o imóvel, o estoque, os equipamentos e as responsabilidades da empresa.",
         vb="86 318 320 240", img="Ilustração de uma loja com toldo",
         para=["Lojas, mercados e comércios em geral",
               "Escritórios, consultórios e prestadores de serviço",
               "Pequenas indústrias e oficinas",
               "Empresas que querem proteger a equipe e a frota"],
         cob=["Incêndio, queda de raio e explosão",
              "Roubo de bens e mercadorias",
              "Danos elétricos em máquinas e equipamentos",
              "Responsabilidade civil perante clientes e terceiros",
              "Perda de receita após um sinistro coberto"],
         faq=[("Meu negócio é pequeno. Vale a pena?", "Negócios de todos os tamanhos podem contratar. Avaliamos os riscos da sua atividade para indicar só o que faz sentido."),
              ("Alguém precisa visitar a empresa?", "A cotação começa com as informações que você envia. Algumas seguradoras podem pedir uma vistoria antes de aceitar o seguro."),
              ("Posso incluir veículos e funcionários?", "Existem seguros específicos para frota e para equipes, como o seguro de vida em grupo. Podemos cotar junto e organizar tudo com você.")]),
    dict(slug="saude", nome="Saúde", titulo="Plano e seguro saúde", cta="plano de saúde",
         resumo="Alternativas para o cuidado com pessoas e equipes.",
         intro="Opções para você, sua família ou sua empresa. Ajudamos a comparar rede de atendimento, abrangência e custos para você escolher com clareza.",
         vb="350 336 240 180", img="Ilustração de uma clínica",
         para=["Pessoas e famílias que querem acesso a consultas e exames",
               "Empresas que desejam oferecer plano aos colaboradores",
               "MEIs e pequenos empresários",
               "Quem quer trocar de plano e comparar opções"],
         cob=["Consultas e exames",
              "Internações e cirurgias",
              "Atendimento de urgência e emergência",
              "Opções com ou sem coparticipação",
              "Abrangência regional ou nacional"],
         faq=[("Plano de saúde e seguro saúde são a mesma coisa?", "Para quem usa, são parecidos, mas funcionam de formas diferentes. Explicamos as diferenças entre as opções disponíveis na região."),
              ("Existe carência?", "Sim. Os planos podem ter prazos de carência para alguns atendimentos, conforme as regras da ANS e do contrato."),
              ("Quais hospitais e clínicas atendem em Confresa?", "A rede muda conforme o plano. Na cotação, mostramos a rede de atendimento disponível para a sua região.")]),
    dict(slug="rural", nome="Rural / Agronegócio", titulo="Seguro rural e agronegócio", cta="seguro rural",
         resumo="Proteção alinhada à dinâmica do campo e da produção.",
         intro="Para produtores, fazendas e empresas do agronegócio da região de Confresa. Ajudamos a proteger lavoura, máquinas, benfeitorias e rebanho.",
         vb="1090 300 510 382", img="Ilustração de lavoura com trator e silos",
         para=["Produtores de grãos, como soja e milho",
               "Pecuaristas",
               "Proprietários de máquinas e implementos agrícolas",
               "Fazendas com sede, galpões e armazéns"],
         cob=["Lavouras, contra riscos climáticos como seca, granizo e excesso de chuva",
              "Máquinas e equipamentos agrícolas",
              "Benfeitorias e produtos armazenados",
              "Animais, no seguro pecuário",
              "Responsabilidade civil rural"],
         faq=[("Existe apoio do governo para o seguro rural?", "Existe o Programa de Subvenção ao Prêmio do Seguro Rural, do governo federal, que pode reduzir o custo para o produtor, conforme as regras e a disponibilidade de recursos. Verificamos se a sua cotação se enquadra."),
              ("Quando devo contratar o seguro da lavoura?", "O ideal é contratar antes do plantio ou dentro do prazo aceito pela seguradora para a cultura e a região. Fale com a gente com antecedência."),
              ("Máquinas financiadas podem ser seguradas?", "Sim. Muitas vezes o seguro é exigido no financiamento. Podemos cotar com as condições pedidas pelo banco.")]),
    dict(slug="outros", nome="Outros seguros", titulo="Outros seguros", cta="outro seguro",
         resumo="Avaliação de necessidades específicas e soluções sob medida.",
         intro="Nem toda necessidade cabe em uma categoria pronta. Conte o que você quer proteger e verificamos quais opções existem no mercado.",
         vb="0 240 1600 460", img="Ilustração panorâmica com estrada, casas, comércio e lavoura",
         para=["Quem precisa de um seguro exigido em contrato, licitação ou financiamento",
               "Profissionais que querem proteger equipamentos de trabalho",
               "Quem organiza eventos ou vai viajar",
               "Quem tem um bem ou atividade que não se encaixa nas outras modalidades"],
         cob=["Plano odontológico",
              "Seguro educacional",
              "Seguro viagem",
              "Seguro garantia e fiança locatícia",
              "Equipamentos portáteis, como celulares e notebooks",
              "Responsabilidade civil profissional",
              "Seguro para eventos"],
         cob_titulo="Exemplos que podem ser avaliados",
         faq=[("Não encontrei o seguro que preciso. Vocês podem ajudar?", "Sim. Conte sua necessidade pelo formulário ou pelo WhatsApp. Pesquisamos as opções e retornamos com o que for possível."),
              ("Preciso enviar documentos logo no início?", "Não. No primeiro contato, basta explicar o que você precisa. Documentos são pedidos só quando forem necessários para a proposta.")]),
]
POR_SLUG = {m["slug"]: m for m in MODALIDADES}
# Para quem aparece cada modalidade no filtro da página inicial
PUBLICO = {"automovel": "voce empresa", "motocicleta": "voce", "vida": "voce empresa", "residencial": "voce",
           "empresarial": "empresa", "saude": "voce empresa", "rural": "empresa", "outros": "voce empresa"}


# ---------------------------------------------------------------- Estrutura comum
def cabecalho(r, atual):
    def cur(nome):
        return ' aria-current="page"' if atual == nome else ""
    subs = "".join(
        f'<li class="so-cel sub"><a href="{r}seguros/{m["slug"]}.html"{cur(m["slug"])}>{m["nome"]}</a></li>'
        for m in MODALIDADES)
    return f'''<a class="pular" href="#conteudo">Pular para o conteúdo</a>
{'<div class="aviso-revisao" role="note">Versão para revisão. Itens marcados como ' + pendente() + ' precisam de validação antes da publicação.</div>' if MODO_REVISAO else ''}
<header class="topo">
  <div class="topo-in">
        <a class="marca" href="{r}index.html" aria-label="Página inicial">{logo(r)}</a>
    <a class="btn btn-ouro cot-cel" href="{r}cotacao.html"{cur("cotacao")}>Fazer cotação</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span class="menu-txt">Menu</span></button>
    <nav id="menu" class="menu" aria-label="Principal">
      <ul>
        <li class="so-desk"><a href="{r}index.html#seguros"{cur("seguros")}>Seguros</a></li>
        <li class="so-cel"><span class="rotulo">Seguros</span></li>
        {subs}
        <li class="so-cel"><span class="rotulo">Institucional</span></li>
        <li><a href="{r}sobre.html"{cur("sobre")}>Sobre</a></li>        <li><a href="{r}contato.html"{cur("contato")}>Contato</a></li>
        <li class="tema-li"><button class="tema-btn" type="button" aria-pressed="false" data-tema-btn><svg viewBox="0 0 24 24" class="ico ico-lua" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg><svg viewBox="0 0 24 24" class="ico ico-sol" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg><span class="tema-txt">Modo escuro</span></button></li>
        <li class="so-desk"><a class="btn btn-ouro" href="{r}cotacao.html"{cur("cotacao")}>Fazer cotação</a></li>
      </ul>
    </nav>
  </div>
</header>'''


def rodape(r, wa_texto, cot_hash):
    segs = "".join(f'<li><a href="{r}seguros/{m["slug"]}.html">{m["nome"]}</a></li>' for m in MODALIDADES)
    return f'''<footer class="rodape">
  <div class="wrap">
    <div class="rod-grade">
      <div>
        <a class="marca" href="{r}index.html" aria-label="Página inicial">{logo(r, True)}</a>
        <p class="aviso">Responsável técnico: {RESPONSAVEL}, corretor de seguros certificado SUSEP.{susep(" Registro SUSEP ", ".")}
        As coberturas, os preços e a aceitação dependem da análise e das condições contratuais de cada seguradora. {pendente("texto regulatório a validar")}</p>
      </div>
      <nav aria-label="Seguros"><details class="rod-grupo" open><summary><h2>Seguros</h2></summary><ul>{segs}</ul></details></nav>
      <nav aria-label="Institucional"><details class="rod-grupo" open><summary><h2>Institucional</h2></summary><ul>
        <li><a href="{r}sobre.html">Sobre a GERMAX</a></li>
        <li><a href="{r}cotacao.html">Fazer cotação</a></li>        <li><a href="{r}contato.html">Contato</a></li>
        <li><a href="{r}privacidade.html">Política de Privacidade</a></li>
        <li><a href="{r}privacidade.html#cookies">Cookies e LGPD</a></li>
        <li><button type="button" class="link-cookies" data-cookies="abrir">Preferências de cookies</button></li>
        <li hidden><button type="button" class="link-cookies" data-mascote-voltar>Mostrar o Max de novo</button></li>
        <li><a href="{r}privacidade.html#acessibilidade">Acessibilidade</a></li>
      </ul></details></nav>
      <div><h2>Atendimento</h2><ul>
        <li><a href="{wa()}" rel="noopener">WhatsApp {WHATS_EXIBIR}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{INSTAGRAM}" rel="noopener">Instagram @germaxcorretora</a></li>
        <li><a href="{AVALIAR}" rel="noopener" target="_blank">Avalie a GERMAX no Google</a></li>
        <li><a href="{MAPA}" rel="noopener">{ENDERECO}<br>{ENDERECO_DET}</a></li>
      </ul></div>
    </div>
    <div class="rod-base"><span>© <span id="ano">2026</span> {EMPRESA}</span><a href="{r}privacidade.html#aviso">Aviso regulatório</a></div>
  </div>
</footer>
<section id="cookies-banner" class="cookies" aria-labelledby="cookies-t" hidden>
  <div class="cookies-in">
    <div>
      <h2 id="cookies-t">Cookies e privacidade</h2>
      <p>Usamos cookies essenciais para o site funcionar. Com a sua permissão, também usamos cookies de análise para entender como o site é usado e melhorar o atendimento. Veja a <a href="{r}privacidade.html#cookies">Política de Privacidade</a>.</p>
    </div>
    <div class="cookies-acoes">
      <button type="button" class="btn btn-ouro" data-cookies="aceitar">Aceitar todos</button>
      <button type="button" class="btn btn-linha" data-cookies="recusar">Somente essenciais</button>
    </div>
  </div>
</section>
<a class="wa-flutuante" href="{wa()}" rel="noopener" aria-label="Falar no WhatsApp, {WHATS_EXIBIR}">{ICO_WA}</a>'''


def schema_agencia():
    d = {
        "@context": "https://schema.org", "@type": "InsuranceAgency", "name": EMPRESA,
        "telephone": "+55-66-98426-1760", "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Avenida Canaã, 88, 1º piso, sobre o Banco Santander, Centro",
                    "addressLocality": "Confresa", "addressRegion": "MT", "postalCode": CEP, "addressCountry": "BR"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "hasMap": MAPA,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Monday", "opens": "08:00", "closes": "17:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "17:30"},
        ],
        "areaServed": [{"@type": "City", "name": "Confresa"}, {"@type": "Place", "name": "Vale do Araguaia, MT"}],
        "sameAs": [INSTAGRAM],
    }
    if SITE_URL:
        d["url"] = SITE_URL + "/"
    return d


# Roda antes de desenhar a página: marca que há JavaScript e aplica o tema salvo (evita piscar).
# Se mudar este texto, recalcule o hash sha256 da Content-Security-Policy (ver README).
SCRIPT_INICIAL = ("document.documentElement.classList.add('js');"
                  "try{var t=localStorage.getItem('germax-tema');if(t)document.documentElement.dataset.tema=t}catch(e){}")


def pagina(caminho, *, titulo, descricao, corpo, atual="", wa_texto="Olá, gostaria de uma cotação de seguro.",
           cot_hash="", schemas=()):
    r = "../" * caminho.count("/")
    canon = f'<link rel="canonical" href="{SITE_URL}/{caminho}">' if SITE_URL else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#111111">
{canon}
<link rel="stylesheet" href="{r}css/site.css">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="{r}assets/favicon-64.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<script>{SCRIPT_INICIAL}</script>
{ld}
</head>
<body>
{cabecalho(r, atual)}
<main id="conteudo" tabindex="-1">
{corpo}
</main>
{rodape(r, wa_texto, cot_hash)}
{mascote(caminho, atual)}
<script src="{r}js/site.js" defer></script>
</body>
</html>
'''
    destino = RAIZ / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")
    return caminho


def bloco_cta(r, texto_btn="Fazer cotação", cot_hash="", wa_texto="Olá, gostaria de uma cotação de seguro."):
    return f'''<section class="cta-final secao" aria-labelledby="cta-t">
  <div class="wrap cta-in">
    <div>
      <h2 id="cta-t">Quer entender quais opções fazem sentido para você?</h2>
      <p>Fale com a GERMAX e solicite uma cotação.</p>
    </div>
    <div class="acoes">
      <a class="btn btn-ouro" href="{r}cotacao.html{cot_hash}">{texto_btn}</a>
      <a class="btn btn-linha" href="{wa()}" rel="noopener">{ICO_WA}Falar no WhatsApp</a>
    </div>
  </div>
</section>'''


def contatos_cartao(mapa=True, responsavel=False):
    """Contato em cartão com ícones (página inicial e Contato)."""
    def item(ico, rotulo, valor):
        return (f'<div><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ico}</svg>'
                f'<dt>{rotulo}</dt><dd>{valor}</dd></div>')
    linhas = [
        item(ICO_WA_PATH, "WhatsApp", f'<a href="{wa()}" rel="noopener">{WHATS_EXIBIR}</a>'),
        item(ICO_CONTATO["email"], "E-mail", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),
        item(ICO_CONTATO["instagram"], "Instagram", f'<a href="{INSTAGRAM}" rel="noopener">@germaxcorretora</a>'),
        item(ICO_DESTAQUE["local"], "Endereço", f'{ENDERECO}<br><span class="pequeno">{ENDERECO_DET}</span>'
             + (f'<br><a href="{MAPA}" rel="noopener">Ver no mapa</a>' if mapa else "")),
        item(ICO_DESTAQUE["anos"], "Horário de atendimento", horario()),
    ]
    if responsavel:
        linhas.append(item(ICO_CONTATO["pessoa"], "Responsável técnico",
                           f'{RESPONSAVEL}<br><span class="pequeno">Corretor de seguros certificado SUSEP.{susep(" Registro ")}</span>'))
    return f'<dl class="contato-cartao">{"".join(linhas)}</dl>'


def bloco_avaliacao(r, qr=False):
    """Convite para avaliar a GERMAX no Google (abre direto a janela de avaliação)."""
    estrela = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICO_ESTRELA}</svg>'
    qr_html = (f'<figure class="qr-box"><img src="{r}assets/qr-avaliacao-google.png" width="160" height="160" '
               f'alt="QR code que abre a avaliação da GERMAX no Google"><figcaption>Aponte a câmera do celular</figcaption></figure>') if qr else ""
    return f'''<section class="avaliacao escuro" aria-labelledby="av-t">
  <div class="wrap avaliacao-in">
    <div class="av-texto">
      <p class="estrelas" aria-hidden="true">{estrela * 5}</p>
      <h2 id="av-t">Sua opinião faz a diferença</h2>
      <p class="lead">Já é cliente da GERMAX? Conte como foi o seu atendimento. Sua avaliação ajuda outras famílias e empresas da região a encontrar orientação de confiança.</p>
      <ol class="av-passos">
        <li><span>1</span>Toque em “Avaliar no Google”</li>
        <li><span>2</span>Escolha de 1 a 5 estrelas</li>
        <li><span>3</span>Conte como foi, se quiser</li>
      </ol>
      <div class="acoes">
        <a class="btn btn-ouro btn-grande" href="{AVALIAR}" rel="noopener" target="_blank">{estrela}Avaliar no Google</a>
        <span class="av-tempo">Leva menos de 1 minuto</span>
      </div>
    </div>
    {qr_html}
  </div>
</section>'''


# ---------------------------------------------------------------- Mascote (falcão)
# Personagem original inspirado no falcão da marca (não é a logomarca). Fica no canto inferior
# esquerdo, pisca e mostra uma dica curta que leva à cotação. Comportamento em js/site.js.
FALCAO_SVG = (
    '<svg viewBox="0 0 120 128" aria-hidden="true" focusable="false">'
    # Quiri-quiri macho (Falco sparverius) empoleirado, em vista de três-quartos, olhando para a direita
    # Galho (fora do grupo animado)
    '<g class="galho">'
    '<path d="M6 110c24-3 56 2 108-4" fill="none" stroke="#6B4A2B" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M92 107l8-7" stroke="#6B4A2B" stroke-width="3" stroke-linecap="round"/>'
    '</g>'
    # Peninha que cai do galho quando ele levanta voo (só aparece na animação)
    '<path class="pena" d="M60 104c3-4 7-5 9-4-2 3-5 5-9 4zM60 104l4-2" fill="#C8652B" stroke="#8A4420" stroke-width=".6"/>'
    '<g class="falcao-corpo">'
    # Asa aberta do lado oposto, atrás do corpo (só aparece no voo)
    '<g class="asa-voo asa-voo-tras">'
    '<path d="M59 61c9-17 21-33 38-46-10 16-20 31-28 48z" fill="#5E7391"/>'
    '<path d="M97 15c-6 6-11 11-16 17l-5-2c7-6 14-11 21-15z" fill="#24272F"/>'
    '</g>'
    # Ponta da asa do lado oposto, aparecendo atrás da cauda
    '<path class="asa-esq" d="M51 98l-9 20 5-1 9-18z" fill="#2B2F3A"/>'
    # Cauda longa ferrugem, com faixa preta larga perto da ponta e ponta branca
    '<path d="M47 94l-9 30 13 2 8-28z" fill="#C8652B"/>'
    '<path d="M39.6 117.5l12.6 2" stroke="#1E1B18" stroke-width="4"/>'
    '<path d="M38.4 123.3l12.8 2.1" stroke="#FAF3E6" stroke-width="1.8"/>'
    # Corpo: dorso ferrugem
    '<path d="M52 52c-8 8-10 26-6 44 4 8 16 10 24 6 8-6 10-24 8-38-2-10-8-14-14-14-6 0-9 0-12 2z" fill="#C8652B"/>'
    '<path d="M48 62l4 1M47 70l4 1M50 57l3 1" stroke="#1E1B18" stroke-width="1.6" stroke-linecap="round"/>'
    # Peito cor de pêssego, barriga clara e pintas pretas nos flancos
    '<path d="M64 52c10 4 15 16 14 30-1 12-6 20-14 22-4-8-6-24-4-40 1-6 2-10 4-12z" fill="#F1D3A8"/>'
    '<path d="M62 88c4 4 10 6 14 2-2 8-6 13-12 14-2-4-3-10-2-16z" fill="#FAF3E6"/>'
    '<ellipse cx="70" cy="74" rx="1.3" ry="1.8" fill="#1E1B18"/><ellipse cx="75" cy="70" rx="1.2" ry="1.7" fill="#1E1B18"/>'
    '<ellipse cx="74" cy="82" rx="1.3" ry="1.8" fill="#1E1B18"/><ellipse cx="66" cy="84" rx="1.2" ry="1.7" fill="#1E1B18"/>'
    '<ellipse cx="71" cy="92" rx="1.2" ry="1.7" fill="#1E1B18"/><ellipse cx="65" cy="96" rx="1.1" ry="1.5" fill="#1E1B18"/>'
    # Asa dobrada ao longo do dorso: coberteiras cinza-azuladas com pintas pretas, primárias escuras
    '<path class="asa-dir" d="M56 56c-8 4-12 18-12 32 0 12 2 22 0 30 6-6 12-18 16-30 4-12 2-26-4-32z" fill="#6F86A6"/>'
    '<path d="M44 96c0 8 1 16 0 22 5-5 9-13 12-22z" fill="#2B2F3A"/>'
    '<path d="M46 98c1 6 1 12 0 16M50 97c-1 5-2 10-4 15" stroke="#4A5468" stroke-width="1"/>'
    '<ellipse cx="52" cy="68" rx="1.3" ry="2" fill="#1E1B18"/><ellipse cx="49" cy="76" rx="1.3" ry="2" fill="#1E1B18"/>'
    '<ellipse cx="55" cy="75" rx="1.2" ry="1.9" fill="#1E1B18"/><ellipse cx="52" cy="84" rx="1.3" ry="2" fill="#1E1B18"/>'
    '<ellipse cx="48" cy="88" rx="1.2" ry="1.8" fill="#1E1B18"/>'
    # Asa aberta do lado de cá: longa e pontuda, coberteiras cinza-azuladas e primárias pretas (só no voo)
    '<g class="asa-voo asa-voo-frente">'
    '<path d="M47 67c-8-16-18-34-32-54 15 8 33 22 47 45z" fill="#6F86A6"/>'
    '<path d="M15 13c6 10 12 18 18 26l7-5c-7-8-15-16-25-21z" fill="#2B2F3A"/>'
    '<path d="M38 38l4-3M42 44l4-3M46 50l4-3" stroke="#2B2F3A" stroke-width="1.2" stroke-linecap="round"/>'
    '<ellipse cx="48" cy="50" rx="1.2" ry="1.8" fill="#1E1B18"/><ellipse cx="53" cy="55" rx="1.2" ry="1.8" fill="#1E1B18"/>'
    '</g>'
    # Pernas e dedos amarelos agarrando o galho, com garras escuras
    '<path d="M61 100v8M67 100l1 7" stroke="#F2B632" stroke-width="3" stroke-linecap="round"/>'
    '<path d="M57 109c2-2 5-2 7 0M64 108c2-2 5-2 7 0" fill="none" stroke="#F2B632" stroke-width="2.6" stroke-linecap="round"/>'
    '<path d="M57 109l-1 2M71 108l1 2" stroke="#1E1B18" stroke-width="1.4" stroke-linecap="round"/>'
    # Garganta branca
    '<ellipse cx="68" cy="50" rx="8" ry="5" fill="#FAF3E6"/>'
    # Cabeça: rosto branco, coroa cinza-azulada com mancha ferrugem, nuca ferrugem com mancha preta
    '<circle cx="66" cy="36" r="15" fill="#FAF3E6"/>'
    '<path d="M51 38c0 6 2 11 6 14l3-6c-4-1-7-4-9-8z" fill="#C8652B"/>'
    '<ellipse cx="53.5" cy="44" rx="2" ry="3" fill="#1E1B18"/>'
    '<path d="M51 36c0-10 7-16 16-16 8 0 13 5 14 11-5-2-11-2-15 0-4 2-6 6-7 11-4 0-7-2-8-6z" fill="#6F86A6"/>'
    '<ellipse cx="63" cy="23.5" rx="4" ry="2.4" fill="#C8652B" transform="rotate(-8 63 23.5)"/>'
    # Listras pretas: bigode abaixo do olho e costeleta atrás da bochecha
    '<path d="M70 39c-1 5-1 10 1 14 2-3 3-8 3-13z" fill="#1E1B18"/>'
    '<path d="M61 36c-2 5-2 11 0 15 2-3 3-9 2.5-15z" fill="#1E1B18"/>'
    # Olho grande e escuro, com anel amarelo
    '<circle cx="72" cy="34" r="5" fill="#F2B632"/>'
    '<circle class="pupila" cx="72.3" cy="34.2" r="3.9" fill="#1A1410"/>'
    '<circle cx="73.4" cy="32.8" r="1.2" fill="#fff"/>'
    '<ellipse class="palpebra" cx="72" cy="34" rx="5.3" ry="5.3" fill="#E8DCC6"/>'
    # Bico curto em gancho: cera amarela, bico cinza-azulado, ponta escura
    '<path d="M79 33c2-1 4 0 5 2l-4 2z" fill="#F2B632"/>'
    '<path d="M80 35c4-1 8 1 8 5 0 3-2 5-4 6 1-3 0-5-2-5l-3-2z" fill="#5A6578"/>'
    '<path d="M86 42c1 2 0 3.5-2 4 1-2 1.5-3 2-4z" fill="#1E1B18"/>'
    '</g></svg>'
)


def dica_mascote(caminho, atual):
    """Texto, rótulo do botão e destino da dica conforme a página."""
    r = "../" * caminho.count("/")
    if atual in POR_SLUG:
        m = POR_SLUG[atual]
        return (f"Quer saber como fica o {m['cta']} para você? Peça uma cotação e decida com calma.",
                "Quero uma cotação", f"{r}cotacao.html#{m['slug']}")
    if atual == "cotacao":
        return ("Preencha os campos e o WhatsApp abre com a mensagem pronta. Prefere falar direto?",
                "Falar no WhatsApp", wa())
    if atual in ("sobre", "contato"):
        return ("Ficou com alguma dúvida? A equipe da GERMAX responde pelo WhatsApp.",
                "Falar no WhatsApp", wa())
    return ("Oi! Não sabe qual seguro escolher? Conte o que você quer proteger e a GERMAX orienta você.",
            "Fazer cotação", f"{r}cotacao.html")


def mascote(caminho, atual):
    texto, rotulo, destino = dica_mascote(caminho, atual)
    externo = ' rel="noopener"' if destino.startswith("http") else ""
    return f'''<div class="mascote" data-mascote>
  <div class="mascote-balao" id="mascote-balao" role="status" hidden>
    <button class="mascote-fechar" type="button" data-mascote-fechar aria-label="Fechar dica">×</button>
    <p><strong>Dica do Max</strong>{html.escape(texto)}</p>
    <a class="btn btn-ouro" href="{destino}"{externo}>{rotulo}</a>
    <button class="mascote-esconder" type="button" data-mascote-esconder>Não mostrar mais</button>
  </div>
  <button class="mascote-btn" type="button" aria-controls="mascote-balao" aria-expanded="false" aria-label="Max, o falcão quiri-quiri da GERMAX: abrir dica">{FALCAO_SVG}</button>
</div>'''


# ---------------------------------------------------------------- Página inicial
def home():
    r = ""
    cards = "".join(f'''<li class="card" data-publico="{PUBLICO[m["slug"]]}"><img class="card-foto" src="assets/fotos/{m["slug"]}-640.webp" width="640" height="480" alt="" loading="lazy" decoding="async">
      <h3><a class="card-link" href="seguros/{m["slug"]}.html">{m["nome"]}</a></h3><p>{m["resumo"]}</p>
      <div class="card-acoes"><a class="mais" href="seguros/{m["slug"]}.html" tabindex="-1" aria-hidden="true">Conhecer opções</a><a class="btn btn-ouro card-cotar" href="cotacao.html#{m["slug"]}" aria-label="Cotar {m["titulo"].lower()}">Cotar</a></div></li>''' for m in MODALIDADES)
    opcoes = "".join(f'<option value="{m["slug"]}" data-cta="{m["cta"]}">{m["nome"]}</option>' for m in MODALIDADES)
    corpo = f'''<section class="abertura-cheia escuro" aria-labelledby="h1">
  {carrossel(r)}
  <div class="wrap abertura-txt">
    <div>
      <h1 id="h1">Seguro do seu jeito, <span class="ouro">com orientação de verdade</span>.</h1>
      <p class="lead">Na GERMAX, você encontra apoio para entender suas necessidades e buscar a proteção mais adequada para sua rotina, família, patrimônio, negócio ou produção.</p>
      <div class="acoes">
        <a class="btn btn-ouro" href="cotacao.html">Fazer cotação</a>
        <a class="btn btn-linha" href="{wa()}" rel="noopener">{ICO_WA}Falar no WhatsApp</a>
      </div>
    </div>
  </div>
</section>
<div class="faixa-dados"><div class="wrap"><ul class="destaques">
  <li><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["anos"]}</svg>Mais de 20 anos de atuação</li>
  <li><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["humano"]}</svg>Atendimento humano e direto</li>
  <li><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["local"]}</svg>Em Confresa, Mato Grosso</li>
</ul></div></div>

<section class="cot-rapida" aria-labelledby="cr-t">
  <div class="wrap cot-rapida-in">
    <div>
      <h2 id="cr-t">Cotação rápida</h2>
      <p>Três campos e pronto: a mensagem abre no WhatsApp da GERMAX para você enviar.</p>
    </div>
    <form id="form-rapido" class="form-rapido" novalidate>
      <div class="campo"><label for="r-nome">Nome</label><input id="r-nome" type="text" autocomplete="name" required aria-describedby="r-nome-erro"><p id="r-nome-erro" class="erro" hidden></p></div>
      <div class="campo"><label for="r-whatsapp">WhatsApp com DDD</label><input id="r-whatsapp" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="(66) 99999-0000" required aria-describedby="r-whatsapp-erro"><p id="r-whatsapp-erro" class="erro" hidden></p></div>
      <div class="campo"><label for="r-modalidade">Seguro</label><select id="r-modalidade" required aria-describedby="r-modalidade-erro"><option value="">Escolha</option>{opcoes}</select><p id="r-modalidade-erro" class="erro" hidden></p></div>
      <div class="campo cheio"><label class="consent" for="r-consentimento"><input id="r-consentimento" type="checkbox" required aria-describedby="r-consentimento-erro"><span>Ao enviar, você concorda que a GERMAX entre em contato para atender sua solicitação. Consulte nossa <a href="privacidade.html">Política de Privacidade</a>.</span></label><p id="r-consentimento-erro" class="erro" hidden></p></div>
      <button class="btn btn-ouro" type="submit">{ICO_WA}Continuar no WhatsApp</button>
      <p class="status" id="r-status" role="status"></p>
    </form>
  </div>
</section>

<section id="seguros" class="secao" aria-labelledby="seg-t">
  <div class="wrap">
    <div class="cab-secao">
      <h2 id="seg-t">O que você quer proteger?</h2>
      <p>Escolha uma modalidade para ver para quem ela é indicada ou toque em “Cotar” para pedir sua cotação. Se não souber por onde começar, fale com a gente.</p>
    </div>
    <div class="filtro" role="group" aria-label="Mostrar seguros">
      <button type="button" class="filtro-btn" data-filtro="todos" aria-pressed="true">Todos</button>
      <button type="button" class="filtro-btn" data-filtro="voce" aria-pressed="false">Para você</button>
      <button type="button" class="filtro-btn" data-filtro="empresa" aria-pressed="false">Para sua empresa e o campo</button>
    </div>
    <ul class="cards" id="lista-seguros" aria-live="polite">{cards}</ul>
  </div>
</section>

<section class="sobre-destaque escuro" aria-labelledby="apr-t">
  <figure class="sobre-img foto"><img src="assets/fotos/atendimento.webp" srcset="assets/fotos/atendimento-640.webp 640w, assets/fotos/atendimento.webp 1280w" sizes="(min-width: 960px) 46vw, 100vw" width="1280" height="960" alt="{html.escape(FOTOS["atendimento"])}" loading="lazy" decoding="async"></figure>
  <div class="sobre-conteudo">
    <p class="selo-anos"><span class="anos-num" aria-hidden="true">20+</span><span class="anos-txt"><span class="sr">Mais de 20 </span>anos de atuação<br>em Confresa e região</span></p>
    <h2 id="apr-t">Conheça a GERMAX</h2>
    <p class="lead">Atendimento próximo e orientação clara para ajudar você a proteger o que importa. Nosso compromisso é tornar a contratação de seguros mais simples, transparente e compatível com cada necessidade.</p>
    <ul class="dif-icones">
      <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["local"]}</svg></span><h3>Atendimento próximo</h3><p>Você fala com quem conhece a região, no Centro de Confresa ou pelo WhatsApp.</p></li>
      <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["humano"]}</svg></span><h3>Orientação clara</h3><p>Coberturas, limites e condições explicados em linguagem simples, antes de qualquer decisão.</p></li>
      <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICONES["outros"]}</svg></span><h3>Pessoas, empresas e campo</h3><p>Da proteção da família ao patrimônio do negócio e à produção rural.</p></li>
    </ul>
    <div class="acoes">
      <a class="btn btn-ouro" href="cotacao.html">Fazer cotação</a>
      <a class="btn btn-linha" href="sobre.html">Saiba mais sobre a GERMAX</a>
    </div>
  </div>
</section>

<section class="secao" aria-labelledby="como-t">
  <div class="wrap">
    <div class="cab-secao">
      <h2 id="como-t">Como funciona a cotação</h2>
      <p>Você só contrata depois de entender as opções e confirmar a escolha.</p>
    </div>
    <ol class="passos cartoes">
      <li><span class="num" aria-hidden="true">1</span><h3>Conte o que precisa</h3><p>Pelo formulário ou pelo WhatsApp, diga o que você quer proteger.</p></li>
      <li><span class="num" aria-hidden="true">2</span><h3>Receba orientação e opções</h3><p>Entendemos sua necessidade, explicamos as coberturas e apresentamos as opções disponíveis.</p></li>
      <li><span class="num" aria-hidden="true">3</span><h3>Escolha sua proteção</h3><p>Você decide com calma e com informação. A contratação só acontece com a sua confirmação.</p></li>
    </ol>
  </div>
</section>

<section class="secao" aria-labelledby="ond-t" style="padding-top:0">
  <div class="wrap grade-2">
    <div>
      <h2 id="ond-t">Atendimento em Confresa e região</h2>
      <p class="lead">Atendemos clientes de Confresa e do Vale do Araguaia. Venha conversar pessoalmente ou fale com a gente pelos canais abaixo.</p>
      <div class="acoes"><a class="btn btn-linha" href="{MAPA}" rel="noopener">Ver no mapa</a></div>
    </div>
    {contatos_cartao(mapa=False, responsavel=True)}
  </div>
</section>
{bloco_avaliacao(r)}
{bloco_cta(r)}'''
    pagina("index.html", titulo="GERMAX Administradora de Seguros | Cotações em Confresa-MT",
           descricao="Conheça os seguros da GERMAX e solicite sua cotação por WhatsApp. Atendimento em Confresa-MT e no Vale do Araguaia.",
           corpo=corpo, schemas=[schema_agencia()])


# ---------------------------------------------------------------- Páginas de seguro
def produto(m):
    r = "../"
    cot = f'#{m["slug"]}'
    para = "".join(f"<li>{x}</li>" for x in m["para"])
    cob = "".join(f"<li>{x}</li>" for x in m["cob"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in m["faq"])
    outras = "".join(f'<li><a href="{o["slug"]}.html">{o["nome"]}</a></li>' for o in MODALIDADES if o is not m)
    corpo = f'''<section class="abertura" aria-labelledby="h1">
  <div class="wrap">
    <nav class="trilha" aria-label="Você está em"><ol><li><a href="{r}index.html">Início</a></li><li><a href="{r}index.html#seguros">Seguros</a></li><li aria-current="page">{m["nome"]}</li></ol></nav>
    <div class="abertura-in">
      <div>
        <h1 id="h1">{m["titulo"]}</h1>
        <p class="lead"><strong>{m["resumo"]}</strong> {m["intro"]}</p>
        <div class="acoes">
          <a class="btn btn-ouro" href="{r}cotacao.html{cot}">Quero uma cotação</a>
          <a class="btn btn-linha" href="{wa()}" rel="noopener">{ICO_WA}Falar no WhatsApp</a>
        </div>
      </div>
      {figura(m["slug"], m["vb"], m["img"], r)}
    </div>
  </div>
</section>
<section class="secao" aria-label="Detalhes" style="padding-top:0">
  <div class="wrap grade-2">
    <div>
      <h2>Para quem é indicado</h2>
      <ul class="lista">{para}</ul>
    </div>
    <div>
      <h2>{m.get("cob_titulo", "Possibilidades a avaliar")}</h2>
      <ul class="lista">{cob}</ul>
      <p class="nota">Coberturas, limites e condições dependem da proposta de cada seguradora e da análise do seu caso. A lista acima mostra possibilidades a avaliar, não uma garantia de cobertura. {pendente("lista em validação")}</p>
    </div>
  </div>
</section>
<section class="secao" aria-labelledby="faq-t" style="padding-top:0">
  <div class="wrap">
    <h2 id="faq-t">Dúvidas frequentes</h2>
    <div class="faq">{faq}</div>
  </div>
</section>
{bloco_cta(r, "Quero uma cotação", cot)}
<section class="secao" aria-labelledby="out-t">
  <div class="wrap">
    <h2 id="out-t" style="font-size:1.9rem">Outras modalidades</h2>
    <ul class="chips">{outras}</ul>
  </div>
</section>'''
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in m["faq"]]}
    pagina(f'seguros/{m["slug"]}.html', titulo=f'{m["titulo"]} em Confresa-MT | GERMAX Seguros',
           descricao=f'{m["resumo"]} Peça sua cotação com a GERMAX em Confresa-MT pelo WhatsApp ou pelo formulário.',
           corpo=corpo, atual=m["slug"], cot_hash=cot, schemas=[faq_ld])


# ---------------------------------------------------------------- Sobre
def foto_tag(nome, r, classe="", sizes="(min-width: 900px) 50vw, 100vw", lazy=True):
    base = f"{r}assets/fotos/{nome}"
    carga = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<img class="{classe}" src="{base}.webp" srcset="{base}-640.webp 640w, {base}.webp 1280w" sizes="{sizes}" '
            f'width="1280" height="960" alt="{html.escape(FOTOS[nome])}" decoding="async"{carga}>')


def sobre():
    r = ""
    corpo = f'''<section class="sobre-hero escuro" aria-labelledby="h1">
  {foto_tag("sobre-cidade", r, "sobre-hero-img", "100vw", lazy=False)}
  <div class="wrap sobre-hero-txt">
    <nav class="trilha" aria-label="Você está em"><ol><li><a href="index.html">Início</a></li><li aria-current="page">Sobre</li></ol></nav>
    <h1 id="h1">Sobre a GERMAX</h1>
    <p class="lead">Há mais de 20 anos ajudando pessoas, famílias, empresas e produtores de Confresa e do Vale do Araguaia a proteger o que importa.</p>
  </div>
</section>

<div class="sobre-numeros"><div class="wrap"><ul>
  <li><strong>20+</strong><span>anos de atuação na região</span></li>
  <li><strong>8</strong><span>modalidades de seguro</span></li>
  <li><strong>1</strong><span>conversa para entender o que você precisa</span></li>
</ul></div></div>

<section class="secao" aria-labelledby="hist-t">
  <div class="wrap sobre-bloco">
    <figure class="sobre-foto">{foto_tag("sobre-orientacao", r)}</figure>
    <div>
      <h2 id="hist-t">Quem somos</h2>
      <p class="lead">A GERMAX Administradora de Seguros atua com atendimento próximo e orientação clara para ajudar clientes a proteger o que importa.</p>
      <p>Nosso compromisso é tornar a contratação de seguros mais simples, transparente e compatível com cada necessidade. Antes de apresentar qualquer opção, a gente escuta: o que você tem, o que quer proteger e quanto faz sentido investir.</p>
      <p>Atendemos no Centro de Confresa, sobre o Banco Santander, e pelo WhatsApp, para clientes de toda a região.</p>
    </div>
  </div>
</section>

<section class="secao escuro" aria-label="Mensagem">
  <div class="wrap"><p class="citacao">Proteção bem orientada para você seguir em frente com tranquilidade.</p></div>
</section>

<section class="secao" aria-labelledby="at-t">
  <div class="wrap sobre-bloco invertido">
    <figure class="sobre-foto">{foto_tag("sobre-campo", r)}</figure>
    <div>
      <h2 id="at-t">Como atendemos</h2>
      <p>Três princípios guiam cada conversa com a GERMAX.</p>
      <ul class="principios">
        <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["humano"]}</svg></span><div><h3>Orientação</h3><p>Entender a necessidade antes de apresentar opções, com coberturas e condições explicadas em linguagem simples.</p></div></li>
        <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_DESTAQUE["anos"]}</svg></span><div><h3>Agilidade</h3><p>Cotação e contato por canais claros: pessoalmente, pelo formulário ou pelo WhatsApp.</p></div></li>
        <li><span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICONES["rural"]}</svg></span><div><h3>Amplitude</h3><p>Da proteção pessoal ao patrimônio, ao negócio e à produção no campo.</p></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="secao sobre-dados-sec" aria-labelledby="dd-t">
  <div class="wrap grade-2">
    <div>
      <h2 id="dd-t">Responsável técnico e dados da empresa</h2>
      <div class="resp-card">
        <span class="ico-circ"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true">{ICO_CONTATO["pessoa"]}</svg></span>
        <div><strong>{RESPONSAVEL}</strong><span>Responsável técnico · corretor de seguros certificado SUSEP{susep(". Registro ")}</span></div>
      </div>
      <div class="acoes">
        <a class="btn btn-ouro" href="cotacao.html">Fazer cotação</a>
        <a class="btn btn-linha" href="{wa()}" rel="noopener">{ICO_WA}Falar no WhatsApp</a>
      </div>
    </div>
    <dl class="dados">
      <div><dt>Nome comercial</dt><dd>{EMPRESA}</dd></div>
      <div><dt>Razão social e CNPJ</dt><dd>{pendente()}</dd></div>
      {susep("<div><dt>Registro SUSEP</dt><dd>", "</dd></div>")}
      <div><dt>Seguradora parceira</dt><dd>Bradesco Seguros <span class="pendente">forma de citação a confirmar</span></dd></div>
      <div><dt>Endereço</dt><dd>{ENDERECO}<br><span class="pequeno">{ENDERECO_DET}</span><br><a href="{MAPA}" rel="noopener">Ver no mapa</a></dd></div>
      <div><dt>Horário</dt><dd>{horario_base()}</dd></div>
    </dl>
  </div>
</section>
{bloco_cta(r)}'''
    pagina("sobre.html", titulo="Sobre a GERMAX | Seguros em Confresa-MT",
           descricao="Conheça a GERMAX Administradora de Seguros: mais de 20 anos de atendimento próximo e orientação clara em Confresa-MT e região.",
           corpo=corpo, atual="sobre")


# ---------------------------------------------------------------- Cotação
def cotacao():
    opcoes = "".join(f'<option value="{m["slug"]}">{m["nome"]}</option>' for m in MODALIDADES)
    blocos = "".join(f'''<label class="op-seguro"><input type="radio" name="modalidade-opcao" value="{m["slug"]}">
          <span class="op-caixa">{icone(m["slug"])}<span class="op-nome">{m["nome"]}</span></span></label>''' for m in MODALIDADES)
    check = '<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
    corpo = f'''<section class="cot-topo" aria-labelledby="h1">
  <div class="wrap">
    <nav class="trilha" aria-label="Você está em"><ol><li><a href="index.html">Início</a></li><li aria-current="page">Cotação</li></ol></nav>
    <h1 id="h1">Peça sua cotação</h1>
    <p class="lead">Leva cerca de 1 minuto. No fim, o WhatsApp abre com a mensagem pronta para você revisar e enviar à GERMAX.</p>
    <ul class="garantias">
      <li>{check}Sem compromisso</li>
      <li>{check}Só os dados necessários</li>
      <li>{check}Nada fica salvo no site</li>
    </ul>
  </div>
</section>
<section class="secao cot-corpo" aria-label="Formulário de cotação">
  <div class="wrap form-area">
    <div>
      <form id="form-cotacao" class="form" novalidate>
        <div id="resumo-erros" class="resumo-erros" tabindex="-1" role="alert" hidden><p id="resumo-titulo"></p><ul id="resumo-lista"></ul></div>

        <fieldset class="etapa">
          <legend><span class="etapa-num" aria-hidden="true">1</span>Qual seguro você procura?</legend>
          <div class="grade-seguros" role="radiogroup" aria-describedby="modalidade-erro">{blocos}</div>
          <div class="campo sem-js"><label for="modalidade">Seguro de interesse</label>
            <select id="modalidade" name="modalidade" required aria-describedby="modalidade-erro"><option value="">Escolha uma opção</option>{opcoes}</select></div>
          <p id="modalidade-erro" class="erro" hidden></p>
        </fieldset>

        <fieldset class="etapa">
          <legend><span class="etapa-num" aria-hidden="true">2</span>Seus dados para contato</legend>
          <div class="campos">
            <div class="campo"><label for="nome">Nome</label>
              <input id="nome" name="nome" type="text" autocomplete="name" required aria-describedby="nome-erro">
              <p id="nome-erro" class="erro" hidden></p></div>
            <div class="campo"><label for="whatsapp">WhatsApp com DDD</label>
              <input id="whatsapp" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="(66) 99999-0000" required aria-describedby="whatsapp-erro">
              <p id="whatsapp-erro" class="erro" hidden></p></div>
            <div class="campo"><label for="email">E-mail</label>
              <input id="email" name="email" type="email" inputmode="email" autocomplete="email" placeholder="nome@email.com" required aria-describedby="email-erro">
              <p id="email-erro" class="erro" hidden></p></div>
            <div class="campo"><label for="cidade">Cidade/UF</label>
              <input id="cidade" name="cidade" type="text" autocomplete="address-level2" placeholder="Confresa-MT" required aria-describedby="cidade-erro">
              <p id="cidade-erro" class="erro" hidden></p></div>
          </div>
        </fieldset>

        <fieldset class="etapa">
          <legend><span class="etapa-num" aria-hidden="true">3</span>Quer contar mais alguma coisa?</legend>
          <div class="campo"><label for="mensagem">Mensagem <span class="opc">(opcional)</span></label>
            <textarea id="mensagem" name="mensagem" maxlength="600" placeholder="Ex.: quero cotar o seguro da caminhonete e da casa." aria-describedby="mensagem-dica"></textarea>
            <p id="mensagem-dica" class="dica">Não envie documentos nem dados de saúde por aqui.</p></div>
          <div class="campo"><label class="consent" for="consentimento">
            <input id="consentimento" name="consentimento" type="checkbox" required aria-describedby="consentimento-erro">
            <span>Ao enviar, você concorda que a GERMAX entre em contato para atender sua solicitação. Consulte nossa <a href="privacidade.html">Política de Privacidade</a>.</span></label>
            <p id="consentimento-erro" class="erro" hidden></p></div>
        </fieldset>

        <button class="btn btn-ouro btn-enviar" type="submit">{ICO_WA}Continuar no WhatsApp</button>
      </form>
      <div id="sucesso" class="sucesso" hidden aria-live="polite">
        <h2 id="sucesso-titulo" tabindex="-1">Sua mensagem está pronta</h2>
        <p>Abrimos o WhatsApp em outra aba com a mensagem abaixo. Revise e toque em enviar. Se ele não abriu, use o botão “Abrir WhatsApp”. Nenhum dado fica salvo neste site.</p>
        <pre id="msg-previa" class="previa"></pre>
        <div class="acoes">
          <a id="abrir-wa" class="btn btn-ouro" href="{wa()}" rel="noopener" target="_blank">{ICO_WA}Abrir WhatsApp</a>
          <a id="abrir-email" class="btn btn-linha" href="mailto:{EMAIL}">Enviar por e-mail</a>
        </div>
        <p class="pequeno" style="margin-top:12px">Se o WhatsApp não abrir, envie para {WHATS_EXIBIR} ou para {EMAIL}.</p>
        <button id="copiar" class="btn-texto" type="button">Copiar mensagem</button>
        <button id="editar" class="btn-texto" type="button" style="margin-left:20px">Editar dados</button>
        <p id="status-copia" class="status" role="status"></p>
      </div>
    </div>
    <aside class="apoio" aria-labelledby="apoio-t">
      <div class="zap-previa" aria-hidden="true">
        <div class="zap-topo"><img src="assets/favicon-64.png" width="32" height="32" alt=""><div><strong>GERMAX Seguros</strong><span>{WHATS_EXIBIR}</span></div></div>
        <div class="zap-fundo"><p class="zap-balao" id="zap-texto">Olá, gostaria de uma cotação de seguro.</p></div>
      </div>
      <p class="zap-legenda">É assim que a sua mensagem vai chegar à GERMAX. Ela muda enquanto você preenche.</p>
      <h2 id="apoio-t">O que acontece depois</h2>
      <ol class="depois">
        <li><span>1</span>A GERMAX recebe sua mensagem no WhatsApp.</li>
        <li><span>2</span>Entramos em contato para entender sua necessidade.</li>
        <li><span>3</span>Você recebe as opções e decide com calma.</li>
      </ol>
      <p class="pequeno">Prefere falar direto? <a href="{wa()}" rel="noopener">WhatsApp {WHATS_EXIBIR}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </aside>
  </div>
</section>'''
    pagina("cotacao.html", titulo="Fazer cotação de seguro | GERMAX Confresa-MT",
           descricao="Peça sua cotação de seguro com a GERMAX em cerca de 1 minuto. Formulário curto com envio pelo WhatsApp, sem compromisso.",
           corpo=corpo, atual="cotacao")


# ---------------------------------------------------------------- Contato
def contato():
    corpo = f'''<section class="abertura" aria-labelledby="h1">
  <div class="wrap grade-2">
    <div>
      <h1 id="h1">Fale com a GERMAX</h1>
      <p class="lead">Atendimento pelo WhatsApp, por e-mail ou pessoalmente no Centro de Confresa, para clientes de toda a região do Vale do Araguaia.</p>
      <div class="acoes">
        <a class="btn btn-ouro" href="{wa()}" rel="noopener">{ICO_WA}Falar no WhatsApp</a>
        <a class="btn btn-linha" href="cotacao.html">Fazer cotação</a>
      </div>
    </div>
    {contatos_cartao()}
  </div>
</section>
<section class="secao escuro" aria-labelledby="rt-t">
  <div class="wrap grade-2">
    <h2 id="rt-t">Responsável técnico</h2>
    <div><p>{RESPONSAVEL}, corretor de seguros certificado SUSEP.</p>{susep("<p>Registro SUSEP ", "</p>")}</div>
  </div>
</section>
{bloco_avaliacao("", qr=True)}'''
    pagina("contato.html", titulo="Contato | GERMAX Seguros em Confresa-MT",
           descricao="Fale com a GERMAX pelo WhatsApp (66) 98426-1760, por e-mail ou na Avenida Canaã, Centro, Confresa-MT.",
           corpo=corpo, atual="contato", schemas=[schema_agencia()])


# ---------------------------------------------------------------- Privacidade, cookies e acessibilidade
def privacidade():
    corpo = f'''<section class="secao" aria-labelledby="h1">
  <div class="wrap texto-longo">
    <h1 id="h1">Política de Privacidade e Cookies</h1>
    <p class="nota">Rascunho para validação jurídica antes da publicação. {pendente("texto legal a validar")}</p>

    <h2 id="privacidade">Quem cuida dos seus dados</h2>
    <p>{EMPRESA}, {ENDERECO}, {ENDERECO_DET}. Razão social e CNPJ: {pendente()}. Contato para assuntos de privacidade: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>Quais dados coletamos</h2>
    <p>No formulário de cotação: nome, WhatsApp, e-mail, cidade/UF, seguro de interesse e mensagem (opcional). Não pedimos documentos nem dados de saúde pelo site.</p>

    <h2>Para que usamos</h2>
    <p>Somente para entrar em contato e atender a sua solicitação de cotação. Os dados não são usados para outras finalidades sem o seu consentimento.</p>

    <h2>Como os dados chegam até nós</h2>
    <p>O formulário não guarda dados no site. Ele monta uma mensagem que você mesmo envia pelo WhatsApp ou por e-mail. Ao usar o WhatsApp, também se aplicam os termos e a política de privacidade desse serviço.</p>

    <h2>Compartilhamento</h2>
    <p>Para fazer a cotação, alguns dados podem ser compartilhados com seguradoras, apenas na medida necessária e com o seu conhecimento.</p>

    <h2>Por quanto tempo guardamos</h2>
    <p>Prazo de guarda: {pendente("a definir")}</p>

    <h2>Seus direitos</h2>
    <p>Conforme a Lei Geral de Proteção de Dados (Lei nº 13.709/2018), você pode pedir confirmação do uso, acesso, correção, anonimização, portabilidade ou exclusão dos seus dados e revogar o consentimento. Envie o pedido para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2 id="cookies">Cookies</h2>
    <p>Na primeira visita, um aviso pergunta se você aceita cookies. Usamos dois tipos:</p>
    <ul>
      <li><strong>Essenciais:</strong> necessários para o site funcionar e para lembrar a sua escolha sobre cookies e o tema claro ou escuro. Não podem ser desativados.</li>
      <li><strong>Análise:</strong> usados só se você clicar em “Aceitar todos”, para entender como o site é visitado e melhorar o atendimento. Ferramenta de análise: {pendente("a definir")}</li>
    </ul>
    <p>Não usamos cookies de publicidade. Você pode mudar sua escolha a qualquer momento em “Preferências de cookies”, no rodapé do site.</p>

    <h2 id="acessibilidade">Acessibilidade</h2>
    <p>O site foi construído para funcionar no celular, com navegação por teclado, foco visível, textos alternativos e contraste adequado. Se encontrar alguma dificuldade, fale com a gente pelo WhatsApp {WHATS_EXIBIR} ou por e-mail.</p>

    <h2 id="aviso">Aviso regulatório</h2>
    <p class="nota">{pendente("texto definitivo a validar pela GERMAX")}</p>
    <p>Responsável técnico: {RESPONSAVEL}, corretor de seguros certificado SUSEP.{susep(" Registro SUSEP ", ".")} As informações deste site são gerais. Coberturas, preços, aceitação e indenizações dependem do produto, da análise da seguradora e das condições contratuais.</p>
  </div>
</section>'''
    pagina("privacidade.html", titulo="Política de Privacidade | GERMAX Seguros",
           descricao="Como a GERMAX trata os dados enviados pelo site, uso de cookies, acessibilidade e aviso regulatório.",
           corpo=corpo)


# ---------------------------------------------------------------- SEO técnico
def seo(paginas):
    base = SITE_URL or "https://www.seudominio.com.br"
    urls = "".join(f"  <url><loc>{base}/{p}</loc></url>\n" for p in paginas)
    (RAIZ / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    preparar_fotos()
    home()
    sobre()
    cotacao()
    contato()
    privacidade()
    for m in MODALIDADES:
        produto(m)
    seo(["index.html", "sobre.html", "cotacao.html", "contato.html", "privacidade.html"]
        + [f'seguros/{m["slug"]}.html' for m in MODALIDADES])
    print("Páginas geradas em", RAIZ)
