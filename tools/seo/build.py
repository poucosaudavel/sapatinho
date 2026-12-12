# -*- coding: utf-8 -*-
"""Builds the Sapatinho guide pages, sitemap and structured data into ../../site."""
import json, os, re, html
from content import PAGES, PUBLISHED, MODIFIED
import os as _os
PAGES = [p for p in PAGES if not p.get("draft") or _os.environ.get("SHOW_DRAFTS")]

import pathlib
SITE = str(pathlib.Path(__file__).resolve().parents[2] / "site")
BASE = "https://sapatinho-natal.pt"
ORG_ID = BASE + "/#organizacao"
SITE_ID = BASE + "/#site"

def ld(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + s.replace("</", "<\\/") + "</script>"

# A Cloudflare troca os emails visíveis por ligações /cdn-cgi/l/email-protection, que o Google
# segue e dão 404 no Search Console. <!--email_off--> faz a Cloudflare deixar este email em paz.
EMAIL = "ajuda@sapatinho-natal.pt"
def email_off(h):
    return re.sub(r"(?<!<!--email_off-->)" + re.escape(EMAIL), "<!--email_off-->" + EMAIL + "<!--/email_off-->", h)

def text(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()

# ---------------------------------------------------------------- afiliados
# Preenche depois da aprovação em afiliados.amazon.es (ex.: "sapatinho-21").
# Vazio = links normais, sem comissão.
AMAZON_TAG = os.environ.get("AMAZON_TAG", "sapatinhonata-21")  # tag de Associado da Amazon.es
AFF_NOTE = ('<p class="aff-note">Alguns links desta página são de afiliados: se comprares através deles, '
            'o Sapatinho pode receber uma pequena comissão, sem custo extra para ti. '
            'Como Associado da Amazon, o Sapatinho recebe por compras qualificadas.</p>')

def amz_url(q, max_eur=None):
    """Pesquisa da Amazon.es; max_eur (euros) acrescenta o filtro de preço máximo (p_36 em cêntimos)."""
    from urllib.parse import quote_plus
    u = "https://www.amazon.es/s?k=" + quote_plus(q)
    if max_eur:
        u += "&rh=" + quote_plus(f"p_36:-{int(round(max_eur * 100))}")
    return u + ("&tag=" + AMAZON_TAG if AMAZON_TAG else "")

def affiliate(body, max_eur=None):
    """[[amz:termo de pesquisa|texto]] -> link Amazon de afiliado (com preço máximo, se a página o tiver).
    [[amz:termo|texto|N]] põe o preço máximo N € só nesse link (blocos de compra com vários escalões, 25 nov)."""
    found = [False]
    def rep(m):
        found[0] = True
        q, label = m.group(1), m.group(2) or m.group(1)
        mx = int(m.group(3)) if m.group(3) else max_eur
        return f'<a href="{html.escape(amz_url(q, mx))}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'
    out = re.sub(r"\[\[amz:([^|\]]+)(?:\|([^|\]]+))?(?:\|(\d+))?\]\]", rep, body)
    return out, found[0]

OG_DEFAULT = dict(url=BASE + "/og.jpg", w=1200, h=630, alt="Sapatinho, o amigo secreto da família sem papelinhos")

def head(title, desc, canonical, og_title=None, og_desc=None, og_type="website", robots=None, jsonld=None, extra="", og_image=None):
    og_title = og_title or title
    og = og_image or OG_DEFAULT
    og_desc = og_desc or desc
    r = f'<meta name="robots" content="{robots}">\n' if robots else ""
    j = (ld(jsonld) + "\n") if jsonld else ""
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{r}<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0f2a22">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Sapatinho">
<meta property="og:locale" content="pt_PT">
<meta property="og:title" content="{html.escape(og_title)}">
<meta property="og:description" content="{html.escape(og_desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og['url']}">
<meta property="og:image:width" content="{og['w']}">
<meta property="og:image:height" content="{og['h']}">
<meta property="og:image:alt" content="{html.escape(og['alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og['url']}">
<meta name="twitter:image:alt" content="{html.escape(og['alt'])}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/styles.css?v=20261211a">
{j}{extra}"""

NAV = ('<nav aria-label="Principal"><a href="/#como-funciona">Como funciona</a>'
       '<a href="/regras-do-amigo-secreto/">Regras</a>'
       '<a href="/ideias-de-prendas-amigo-secreto/">Ideias de prendas</a>'
       '<a class="nav-cta" href="/criar">Criar sorteio</a></nav>')

HEADER = ('<header class="top">\n    <a class="logo" href="/"><img src="/favicon.svg" alt="" width="34" height="34">'
          '<b>Sapatinho<span>.</span></b></a>\n    ' + NAV + '\n  </header>')

# Fewer links: the footer and the homepage show only the main guides; the rest live in /guias/ (UX, 5 nov 2026)
HOME_GUIDES = ["ideias-de-prendas-amigo-secreto", "regras-do-amigo-secreto", "como-fazer-sorteio-amigo-secreto", "amigo-secreto-na-empresa"]
FOOTER_GUIDES = HOME_GUIDES + ["prendas-amigo-secreto-ate-10-euros"]
BYSLUG_F = {p["slug"]: p["short"] for p in PAGES}
GUIDE_GROUPS = [
    ("Organizar o amigo secreto", ["regras-do-amigo-secreto", "como-fazer-sorteio-amigo-secreto", "roleta-amigo-secreto", "pistas-e-mensagens-amigo-secreto", "cartoes-etiquetas-amigo-secreto-imprimir", "troca-de-prendas-natal", "origem-do-amigo-secreto"]),
    ("Prendas por preço", ["prendas-amigo-secreto-ate-5-euros", "prendas-amigo-secreto-ate-10-euros", "prendas-amigo-secreto-ate-15-euros", "prendas-amigo-secreto-ate-20-euros", "amigo-secreto-black-friday"]),
    ("Prendas por pessoa", ["ideias-de-prendas-amigo-secreto", "prendas-amigo-secreto-homem", "prendas-amigo-secreto-mulher", "prendas-amigo-secreto-colegas", "prendas-amigo-secreto-familia", "prendas-engracadas-amigo-secreto", "prendas-ultima-hora-amigo-secreto"]),
    ("Situações especiais", ["amigo-secreto-na-empresa", "amigo-secreto-a-distancia", "amigo-secreto-criancas", "amigo-secreto-solidario", "como-funciona-o-sapatinho-privacidade"]),
]

FOOTER = """<footer class="foot rich">
    <div class="brand-col"><a class="logo" href="/"><img src="/favicon.svg" alt="" width="28" height="28"><b style="font-size:1.3rem">Sapatinho<span>.</span></b></a>
      <p>Amigo secreto online, grátis e por email. Cada pessoa recebe o seu link e descobre quem lhe saiu.</p></div>
    <div><h3>Sapatinho</h3><ul>
      <li><a href="/criar">Criar sorteio</a></li>
      <li><a href="/#entrar">Entrar no sorteio</a></li>
      <li><a href="/#como-funciona">Como funciona</a></li>
      <li><a href="/privacidade/">Privacidade</a></li>
      <li><a href="https://www.instagram.com/sapatinhonatal/" rel="noopener">Instagram</a></li>
      <li><a href="https://www.facebook.com/sapatinhonatal" rel="noopener">Facebook</a></li>
    </ul></div>
    <div><h3>Guias</h3><ul>
""" + "\n".join(f'      <li><a href="/{s}/">{BYSLUG_F[s]}</a></li>' for s in FOOTER_GUIDES) + """
      <li><a href="/guias/">Todos os guias</a></li>
    </ul></div>
    <div class="legal"><span>© 2026 Sapatinho · sapatinho-natal.pt</span><span>Ajuda: <!--email_off-->ajuda@sapatinho-natal.pt<!--/email_off--></span></div>
  </footer>"""

# CTA curto no topo dos guias (11 nov, produto): o único botão no corpo estava a ~88 % da página.
# Mede-se com o endereço de contagem /ir/guia/ (13 nov) e com os sorteios por dia no /painel.
TOP_CTA = """<p class="top-cta"><span>Vais organizar o amigo secreto? O sorteio é grátis e cada pessoa recebe o seu por email.</span><a class="btn" href="/ir/guia/">Criar sorteio</a></p>"""

CTA = """<div class="cta-box"><p><b>Pronto para sortear?</b>Cria o amigo secreto do teu grupo em dois minutos. É grátis e cada pessoa recebe o convite por email.</p><a class="btn" href="/criar">Criar sorteio</a></div>"""

ORG = {"@type": "Organization", "@id": ORG_ID, "name": "Sapatinho", "url": BASE + "/",
       "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512},
       "email": "ajuda@sapatinho-natal.pt",
       "sameAs": ["https://www.instagram.com/sapatinhonatal/", "https://www.facebook.com/sapatinhonatal", "https://github.com/poucosaudavel/sapatinho"]}
WEBSITE = {"@type": "WebSite", "@id": SITE_ID, "url": BASE + "/", "name": "Sapatinho",
           "alternateName": "Sapatinho · Amigo secreto online", "inLanguage": "pt-PT", "publisher": {"@id": ORG_ID}}

def page_shell(head_html, main_html, scripts=""):
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
{head_html}</head>
<body>
<canvas id="snow" aria-hidden="true"></canvas>
<div class="wrap">
  {HEADER}
  <main>
{email_off(main_html)}
  </main>
  {FOOTER}
</div>
<script src="/snow.js"></script>
{scripts}</body>
</html>
"""

def faq_html(faq):
    out = ['<h2 id="perguntas">Perguntas frequentes</h2>']
    for q, a in faq:
        out.append(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>")
    return "\n".join(out)

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in faq]}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

BYSLUG = {p["slug"]: p for p in PAGES}

MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
def fmt_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m)-1]} de {y}"

# ---------------------------------------------------------------- imagens dos guias
COVER_W, COVER_H = 1200, 675   # capa 16:9 (também og:image)
FIG_W, FIG_H = 1200, 800       # ilustrações dentro do texto

def need(path):
    """Falha o build se uma imagem referida não existir (gera-as com node tools/seo/images.js)."""
    if not os.path.isfile(f"{SITE}{path}"):
        raise SystemExit(f"Falta a imagem {path}: corre node tools/seo/images.js")
    return path

def cover_html(p):
    im = p.get("images")
    if not im or not im.get("cover"):
        return ""
    base = f"/img/{p['slug']}/capa"
    webp, jpg = need(base + ".webp"), need(base + ".jpg")
    return (f'    <figure class="cover"><picture><source srcset="{webp}" type="image/webp">'
            f'<img src="{jpg}" width="{COVER_W}" height="{COVER_H}" alt="{html.escape(im["cover"])}" decoding="async" fetchpriority="high">'
            f'</picture></figure>\n')

def add_figures(p, body):
    for f in (p.get("images") or {}).get("figures", []):
        src = need(f"/img/{p['slug']}/{f['file']}.webp")
        tag = (f'<figure class="fig"><img src="{src}" width="{FIG_W}" height="{FIG_H}" alt="{html.escape(f["alt"])}" '
               f'loading="lazy" decoding="async"></figure>')
        body, n = re.subn(rf'(<h2 id="{re.escape(f["after"])}">.*?</h2>)', lambda m: m.group(1) + "\n" + tag, body, count=1, flags=re.S)
        if not n:
            raise SystemExit(f"{p['slug']}: não encontrei <h2 id=\"{f['after']}\"> para a imagem {f['file']}")
    return body

QUICK_INTRO = "As ideias mais fáceis de encontrar online. Os preços são aproximados e mudam com as promoções: confirma o valor antes de comprar."

def quick_html(p):
    """Bloco «Escolhas rápidas»: cartões com ícone, preço, para quem e botão para a Amazon."""
    q = p.get("quick")
    if not q:
        return ""
    cards = []
    for item in q["items"]:
        # 6.º campo opcional: tipos de loja em Portugal onde se encontra (26 nov)
        icon, name, price, who, terms = item[:5]
        where = item[5] if len(item) > 5 else None
        # 7.º campo opcional: preço máximo (€) só dessa pesquisa, filtro p_36 (28 nov)
        mx = f"|{int(item[6])}" if len(item) > 6 and item[6] else ""
        src = need(f"/img/icons/{icon}.svg")
        n = html.escape(name, quote=False)
        w = f'<p class="quick-where">Em loja: {html.escape(where, quote=False)}</p>' if where else ""
        cards.append(f'<li class="quick-card"><img src="{src}" width="64" height="64" alt="" decoding="async">'
                     f'<h3>{n}</h3><p class="quick-price">{html.escape(price)}</p><p class="quick-who">{html.escape(who, quote=False)}</p>{w}'
                     f'<p class="quick-buy">[[amz:{terms}|Ver na Amazon<span class="vh">: {n}</span>{mx}]]</p></li>')
    if not 4 <= len(cards) <= 6:
        raise SystemExit(f"{p['slug']}: «Escolhas rápidas» precisa de 4 a 6 cartões (tem {len(cards)})")
    return (f'<section class="quick" aria-labelledby="escolhas-rapidas"><h2 id="escolhas-rapidas">Escolhas rápidas</h2>'
            f'<p class="quick-intro">{html.escape(q.get("intro", QUICK_INTRO), quote=False)}</p>'
            f'<ul class="quick-grid">{"".join(cards)}</ul></section>')

def add_quick(p, body):
    """Põe as escolhas rápidas logo depois da resposta inicial (ou no início), antes do índice e do primeiro H2."""
    block = quick_html(p)
    if not block:
        return body
    m = re.match(r'\s*<p class="lead-answer">.*?</p>', body, flags=re.S)
    i = m.end() if m else 0
    return body[:i] + "\n\n" + block + "\n" + body[i:]

def og_for(p):
    im = p.get("images")
    if not im or not im.get("cover"):
        return None
    return dict(url=BASE + need('/img/' + p['slug'] + '/capa.jpg'), w=COVER_W, h=COVER_H, alt=im["cover"])

def build_guide(p):
    url = f"{BASE}/{p['slug']}/"
    og = og_for(p)
    image = ({"@type": "ImageObject", "url": og["url"], "width": COVER_W, "height": COVER_H, "caption": og["alt"]}
             if og else BASE + "/og.jpg")
    graph = [ORG, WEBSITE,
             {"@type": "Article", "@id": url + "#artigo", "headline": p["h1"], "description": p["description"],
              "inLanguage": "pt-PT", "datePublished": p.get("date", PUBLISHED), "dateModified": p.get("modified", p.get("date", PUBLISHED)),
              "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "image": image,
              "mainEntityOfPage": url, "isPartOf": {"@id": SITE_ID}},
             crumbs_ld([("Início", BASE + "/"), (p["short"], url)])]
    if p.get("faq"):
        graph.append(faq_ld(p["faq"]))
    h = head(p["title"], p["description"], url, og_title=p["h1"], og_type="article",
             jsonld={"@context": "https://schema.org", "@graph": graph}, og_image=og, extra=p.get("extra_head", ""))
    body, has_aff = affiliate(add_quick(p, add_figures(p, p["body"])), p.get("amz_max"))
    if has_aff:
        body = AFF_NOTE + "\n" + body
    rel = "".join(f'<a href="/{s}/"><b>{BYSLUG[s]["short"]}</b><span>{BYSLUG[s]["card"]}</span></a>' for s in p["related"])
    main = f"""    <nav class="crumbs" aria-label="Estás aqui"><a href="/">Início</a><span aria-hidden="true">›</span><span>{p['short']}</span></nav>
    <div class="article-head">
      <div class="eyebrow">Guia do amigo secreto</div>
      <h1>{p['h1']}</h1>
      <p class="dek">{p['dek']}</p>
      <p class="meta">Atualizado a {fmt_date(p.get("modified", p.get("date", PUBLISHED)))}</p>
      {TOP_CTA}
    </div>
{cover_html(p)}    <article class="card article">
{body}
{faq_html(p['faq']) if p.get('faq') else ''}
{CTA}
    </article>
    <nav class="related" aria-label="Outros guias">{rel}</nav>"""
    os.makedirs(f"{SITE}/{p['slug']}", exist_ok=True)
    # extra_head / scripts: CSS e JS próprios de uma página (ficheiros do site, nada inline; 29 nov, etiquetas para imprimir)
    open(f"{SITE}/{p['slug']}/index.html", "w").write(page_shell(h, main, p.get("scripts", "")))

PRIVACY_BODY = """
<p>Esta política explica que dados pessoais o Sapatinho trata, para quê e durante quanto tempo. O Sapatinho foi pensado para guardar o mínimo possível.</p>

<h2>Que dados tratamos</h2>
<ul>
<li><strong>Nomes e emails dos participantes,</strong> escritos por quem organiza o sorteio.</li>
<li><strong>O nome do grupo, o limite da prenda e a data da troca,</strong> se forem indicados.</li>
<li><strong>Dados técnicos de acesso</strong> (por exemplo o endereço IP), tratados pelo nosso fornecedor de alojamento para manter o site seguro e a funcionar.</li>
</ul>

<h2>Para que os usamos</h2>
<p>Usamos os nomes e os emails apenas para fazer o sorteio e enviar a cada participante o convite e, depois de sortear, normalmente o email com o resultado. Não enviamos publicidade, não vendemos dados e não os partilhamos com terceiros para fins comerciais.</p>

<h2>Onde ficam guardados</h2>
<p>O Sapatinho não tem uma base de dados com os sorteios. O resultado de cada participante fica codificado no seu link pessoal. Para enviar os emails usamos a Brevo, um serviço de envio de email, que guarda o registo de cada envio (destinatário, assunto, entrega, aberturas e cliques) durante um mês e não guarda o conteúdo dos emails. O site está alojado na Cloudflare. Explicamos tudo, com o código, em <a href="/como-funciona-o-sapatinho-privacidade/">como funciona o Sapatinho por dentro</a>.</p>
<p>No teu navegador, a página do sorteio guarda uma pequena indicação de que já sorteaste, para não repetir a animação. Essa informação fica só no teu dispositivo.</p>

<h2>Cookies</h2>
<p>O Sapatinho não usa cookies de publicidade nem de análise. Para saber quantas pessoas visitam o site usamos o Cloudflare Web Analytics, que não usa cookies e não identifica visitantes individualmente. Os nossos fornecedores podem usar cookies estritamente necessários para segurança.</p>
<p>Guardamos também contagens anónimas por dia (número de sorteios, de convites e de pessoas que já sortearam, faixa do limite da prenda e tamanho do grupo), sem nomes, emails nem resultados, para sabermos como o serviço é usado.</p>
<p>Para evitar abusos (por exemplo, alguém usar o site para enviar emails em massa), guardamos durante 24 horas um código irreversível calculado a partir do endereço IP de quem cria um sorteio, só para contar quantos sorteios esse endereço criou nesse dia. Também guardamos durante 12 horas um código irreversível de cada link que pediu o email com o resultado, para não enviar o mesmo email repetidamente. Nenhum destes códigos permite saber o IP, o nome ou o email.</p>

<h2>Responsabilidade de quem organiza</h2>
<p>Quem cria um sorteio indica os emails de outras pessoas. Ao fazê-lo, confirma que essas pessoas aceitam participar e receber os emails do Sapatinho.</p>

<h2>Os teus direitos</h2>
<p>Podes pedir informação sobre os teus dados, a sua correção ou eliminação, escrevendo para <strong>ajuda@sapatinho-natal.pt</strong>. Se considerares que os teus direitos não foram respeitados, podes apresentar queixa à Comissão Nacional de Proteção de Dados (CNPD).</p>

<p class="note">Última atualização: 4 de dezembro de 2026.</p>
"""

def build_privacy():
    url = BASE + "/privacidade/"
    h = head("Política de privacidade | Sapatinho", "Que dados pessoais o Sapatinho trata, para quê e durante quanto tempo, e como exercer os teus direitos.", url,
             jsonld={"@context": "https://schema.org", "@graph": [ORG, WEBSITE, crumbs_ld([("Início", BASE + "/"), ("Privacidade", url)])]})
    main = f"""    <nav class="crumbs" aria-label="Estás aqui"><a href="/">Início</a><span aria-hidden="true">›</span><span>Privacidade</span></nav>
    <div class="article-head"><h1>Política de privacidade</h1></div>
    <article class="card article">
{PRIVACY_BODY}
    </article>"""
    os.makedirs(f"{SITE}/privacidade", exist_ok=True)
    open(f"{SITE}/privacidade/index.html", "w").write(page_shell(h, main))

# ---------------------------------------------------------------- existing pages
HOME_FAQ = [
("O que é o amigo secreto?", 'É uma troca de prendas em que cada pessoa tira à sorte o nome de outra e lhe oferece uma única prenda, sem revelar quem lhe saiu até ao dia da troca. Explicamos tudo nas <a href="/regras-do-amigo-secreto/">regras do amigo secreto</a>.'),
("Como funciona o amigo secreto online por email?", 'Quem organiza escreve os nomes e os emails do grupo, o limite da prenda e a data. O Sapatinho faz o sorteio e envia a cada pessoa um convite com um link só seu. Cada um abre o link, roda a roleta e vê quem lhe saiu. Normalmente recebe também um segundo email com o nome. Guarda o convite: o link mostra sempre o resultado. <a href="/criar">Criar sorteio</a>.'),
("O amigo secreto online é mesmo grátis?", "Sim. Criar o sorteio e enviar os convites não custa nada, não precisa de registo e não há versão paga."),
("Preciso de instalar alguma aplicação para o sorteio de amigo secreto?", "Não. O sorteio de amigo secreto faz-se no navegador, no telemóvel ou no computador, e os convites chegam por email. Não há nada para instalar nem conta para criar."),
("Tem roleta?", 'Tem. Cada pessoa roda a sua <a href="/roleta-amigo-secreto/">roleta do amigo secreto</a> no telemóvel e descobre o nome em que a roleta pára.'),
("Dá para impedir que casais ou irmãos se tirem um ao outro?", "Sim. Ao criar o sorteio, indicas os pares que não se podem tirar e o sorteio respeita-os."),
("Posso fazer o sorteio mais do que uma vez?", "Não. O sorteio é feito uma única vez para cada participante. Se voltares a abrir o link, vês o mesmo resultado."),
("Quem organiza fica a saber os resultados?", "A página de quem organiza não mostra os resultados. Quem organiza recebe os links de todos para poder reenviar convites, por isso só veria o resultado de outra pessoa se abrisse o link dela."),
("Posso sair-me a mim próprio?", 'Não. O teu nome nunca entra no teu sorteio. Com papelinhos isto acontece muitas vezes: comparamos as alternativas em <a href="/como-fazer-sorteio-amigo-secreto/">como fazer o sorteio do amigo secreto</a>.'),
("Dá para fazer amigo secreto à distância?", 'Sim. O sorteio é por email, por isso ninguém precisa de estar junto. Vê o guia do <a href="/amigo-secreto-a-distancia/">amigo secreto à distância</a>.'),
("Não recebi o email. E agora?", "Procura na pasta de spam ou promoções por um email do Sapatinho. Se não estiver lá, pede a quem organizou para te reenviar o convite. O teu resultado não se perde."),
("Perdi o link de organizador. E agora?", "O Sapatinho não guarda o link de organizador, mas podes encontrá-lo assim: procura nas Transferências o ficheiro «sapatinho-organizador-….txt», se carregaste em «Guardar num ficheiro», e vê se o separador com a página de organizador ainda está aberto. Se abriste essa página neste navegador, escreve «sapatinho-natal.pt/org» na barra de endereços: o navegador pode sugeri-la a partir do histórico. Pede também a quem não recebeu o convite que procure em Promoções e no Spam. Se nada resultar, a única saída é fazer um sorteio novo: todos recebem convites novos e os antigos deixam de contar."),
("Porque é que às vezes não dá para enviar os convites?", "O Sapatinho é grátis e envia os emails através de um serviço que tem um limite de emails por dia. Quando os convites de um grupo ultrapassariam esse limite, o sorteio não é feito nesse dia, para não ficar só uma parte do grupo com o convite. O limite recomeça à meia-noite (hora de Portugal): se deixaste a página do sorteio aberta, basta carregar outra vez no botão de enviar depois dessa hora. Também podes copiar a lista do grupo para a teres guardada."),
("Quantas pessoas podem participar?", "Entre 3 e 30 pessoas por sorteio. Para grupos maiores, como empresas, faz um sorteio por equipa."),
]

HOW_SECTION = """<section id="como-funciona">
      <div class="section-h">
        <div class="eyebrow">Como funciona</div>
        <h2>Sorteio de amigo secreto online em três passos</h2>
        <p class="how-lead">O Sapatinho faz o sorteio do amigo secreto online, sem papelinhos: grátis, sem registo e sem nada para instalar. Quem organiza escreve os nomes e os emails do grupo, e cada pessoa descobre no seu link quem lhe saiu.</p>
      </div>
      <div class="steps">
        <div class="step"><div class="n">1</div><h3>Alguém cria o sorteio</h3><p>Quem organiza escreve os nomes, os emails, o limite da prenda e, se quiser, quem não se pode tirar. O Sapatinho envia os convites.</p></div>
        <div class="step"><div class="n">2</div><h3>Cada um sorteia</h3><p>Recebes um email com o teu link pessoal, carregas em sortear e a roleta mostra o teu amigo secreto. Ninguém se tira a si próprio.</p></div>
        <div class="step"><div class="n">3</div><h3>Guardas segredo</h3><p>Guarda o convite: o teu link mostra sempre quem te saiu. Normalmente recebes também um segundo email com o nome. A página de quem organiza não mostra quem tirou quem.</p></div>
      </div>
      <p class="how-note">Dá para grupos de 3 a 30 pessoas, com limite da prenda e data da troca. Se houver casais ou irmãos que já trocam prendas entre si, indicas os pares que não se podem tirar e o sorteio respeita-os. Cada pessoa descobre o nome na sua <a href="/roleta-amigo-secreto/">roleta do amigo secreto</a>, no telemóvel ou no computador.</p>
    </section>"""

# Perguntas com endereço próprio na página inicial (/#<id>): o script da página abre a resposta.
FAQ_IDS = {"Porque é que às vezes não dá para enviar os convites?": "limite-de-emails",
           "Quantas pessoas podem participar?": "quantas-pessoas",
           "Não recebi o email. E agora?": "nao-recebi",
           "Perdi o link de organizador. E agora?": "perdi-link-organizador"}
# Número real na página inicial (ideia do CIO de 30 nov, aprovada): texto fixo, sem contador nem pedidos à API.
# Arredonda-se sempre para baixo, ao milhar abaixo dos convites reais do /painel (sem os de teste). Só muda quando o
# gestor confirma no /painel que se passou o patamar seguinte (2 000, …). 2 dez: 1 366 convites → «mais de 1 000».
# 6 dez: 2 143 convites (testes < 20) → «mais de 2 000».
HOME_PROOF = '<p class="proof">Este Natal, mais de 2&nbsp;000 pessoas já foram convidadas para um amigo secreto no Sapatinho.</p>'
JOIN_HELP = '<p class="join-help">Não encontras o email? Procura «Sapatinho» no spam e em Promoções; se não estiver lá, pede a quem organizou para te reenviar o convite. <a href="/ir/nao-recebi/">Mais ajuda</a> · <a href="/ir/org-perdido/">Perdeste o link de organizador?</a></p>'

def faq_id(q):
    return f' id="{FAQ_IDS[q]}"' if q in FAQ_IDS else ""

def home_cards():
    c = "".join(f'<a href="/{BYSLUG[g]["slug"]}/"><b>{BYSLUG[g]["short"]}</b><span>{BYSLUG[g]["card"]}</span></a>' for g in HOME_GUIDES)
    return c + f'<a href="/guias/"><b>Ver todos os guias</b><span>{len(PAGES)} guias: prendas por preço e por pessoa, regras, empresa, crianças e mais.</span></a>'

def build_hub():
    url = BASE + "/guias/"
    grouped = [s for _, g in GUIDE_GROUPS for s in g]
    missing = [p["slug"] for p in PAGES if p["slug"] not in grouped]
    assert not missing and len(grouped) == len(set(grouped)), f"guides without a group in /guias/: {missing}"
    h = head("Guias do amigo secreto: prendas, regras e organização | Sapatinho",
             "Todos os guias do Sapatinho para o amigo secreto: ideias de prendas por preço e por pessoa, regras, sorteio, empresa, crianças e à distância.", url,
             jsonld={"@context": "https://schema.org", "@graph": [ORG, WEBSITE, crumbs_ld([("Início", BASE + "/"), ("Guias", url)])]})
    parts = []
    for title, slugs in GUIDE_GROUPS:
        cards = "".join(f'<a href="/{BYSLUG[g]["slug"]}/"><b>{BYSLUG[g]["short"]}</b><span>{BYSLUG[g]["card"]}</span></a>' for g in slugs if g in BYSLUG)
        parts.append(f'    <h2>{title}</h2>\n    <nav class="related" style="max-width:none;margin:0 0 28px" aria-label="{title}">{cards}</nav>')
    main = f"""    <nav class="crumbs" aria-label="Estás aqui"><a href="/">Início</a><span aria-hidden="true">›</span><span>Guias</span></nav>
    <div class="article-head"><h1>Guias do amigo secreto</h1><p>Tudo o que precisas para organizar a troca e escolher a prenda.</p></div>
""" + "\n".join(parts) + "\n    " + CTA
    os.makedirs(f"{SITE}/guias", exist_ok=True)
    open(f"{SITE}/guias/index.html", "w").write(page_shell(h, main))

CONSOADA_TEXT = "Ainda vais a tempo da Consoada: o sorteio faz-se agora e os convites saem logo por email"
# Datas pela hora local do aparelho: de 11 dez 2026 00:00 a 24 dez 2026 23:59 (meses do JavaScript começam em 0).
CONSOADA_JS = ('<script>/*consoada*/(function(){try{var n=new Date(),a=new Date(2026,11,11),b=new Date(2026,11,25);'
               'if(n>=a&&n<b){document.getElementById("eyebrow").textContent="' + CONSOADA_TEXT + '";}}catch(e){}})();</script>')


def patch_home():
    f = f"{SITE}/index.html"
    h = open(f).read()
    # Título e descrição focados em «amigo secreto online» + «sorteio» (seo, 28 nov, pedido do Diogo).
    title = "Amigo secreto online: sorteio grátis por email | Sapatinho"
    desc = "Sorteio do amigo secreto online, grátis e sem registo. Cada pessoa recebe por email o seu link, roda a roleta e descobre quem lhe saiu. Até 30 pessoas."
    graph = [ORG, WEBSITE,
             {"@type": "WebApplication", "@id": BASE + "/#app", "name": "Sapatinho", "url": BASE + "/criar",
              "description": "Sorteio de amigo secreto online, com convites e resultados enviados por email.",
              "applicationCategory": "LifestyleApplication", "operatingSystem": "Qualquer navegador", "inLanguage": "pt-PT",
              "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "publisher": {"@id": ORG_ID}},
             faq_ld(HOME_FAQ)]
    newhead = head(title, desc, BASE + "/", og_title="Sapatinho · Amigo secreto sem papelinhos",
                   og_desc="Cria o amigo secreto do teu grupo. Cada pessoa recebe por email o seu link pessoal e descobre quem lhe saiu.",
                   jsonld={"@context": "https://schema.org", "@graph": graph})
    h = re.sub(r"<head>.*?<style>", "<head>\n" + newhead + "<style>", h, count=1, flags=re.S)
    h = re.sub(r'<header class="top">.*?</header>', HEADER, h, count=1, flags=re.S)
    h = re.sub(r'<footer class="foot.*?</footer>', FOOTER, h, count=1, flags=re.S)
    # hero: H1 with the main search («amigo secreto online»); honest privacy line (CLAUDE.md rule 3)
    # «Ainda vais a tempo da Consoada» (ideia do CIO de 6 dez, aprovada): de 11 a 24 dez 2026, pela data do aparelho,
    # a linha pequena por cima do título muda de texto; fora dessas datas fica a de sempre (sem JavaScript também).
    h = re.sub(r'<div class="eyebrow"[^>]*>[^<]*</div>\n(\s*)(?:<script>/\*consoada\*/.*?</script>\n\s*)?<h1>.*?</h1>',
               lambda m: '<div class="eyebrow" id="eyebrow">O amigo secreto da família, sem papelinhos</div>\n'
                         + m.group(1) + CONSOADA_JS + '\n'
                         + m.group(1) + '<h1>Amigo secreto online, <em>grátis e por email.</em></h1>',
               h, count=1, flags=re.S)
    if CONSOADA_JS not in h:
        raise SystemExit("index.html: não encontrei a linha pequena por cima do título para a frase da Consoada")
    h = re.sub(r'<p class="sub">.*?</p>',
               '<p class="sub">Faz o sorteio do amigo secreto online. Cada pessoa recebe por email o seu link pessoal e descobre quem lhe saiu. A página de quem organiza não mostra quem tirou quem.</p>',
               h, count=1, flags=re.S)
    # Primeiro bloco abaixo do hero (seo, 28 nov, pedido do Diogo): responde a quem pesquisa «amigo secreto online» e
    # «sorteio amigo secreto». Os três passos ficam iguais; entram uma frase de abertura e uma nota com o que se pode definir.
    h = re.sub(r'<section id="como-funciona">.*?</section>', lambda m: HOW_SECTION, h, count=1, flags=re.S)
    if ".how-lead,.how-note{" not in h:
        h = h.replace(".section-h h2{font-size:clamp(1.9rem,4vw,2.6rem)}",
                      ".section-h h2{font-size:clamp(1.9rem,4vw,2.6rem)}\n.how-lead,.how-note{color:var(--soft);max-width:62ch}\n.how-note{margin-top:22px}\n.how-note a{color:var(--paper)}", 1)
    # FAQ rebuilt from HOME_FAQ so it matches the structured data
    faq = email_off("\n".join(f"        <details{faq_id(q)}><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in HOME_FAQ))
    h = re.sub(r'<div class="faq">.*?</div>\n    </section>', '<div class="faq">\n' + faq + '\n      </div>\n    </section>', h, count=1, flags=re.S)
    # guides section before the FAQ
    if 'id="guias"' not in h:
        cards = home_cards()
        guides = f"""    <section id="guias">
      <div class="section-h">
        <div class="eyebrow">Guias</div>
        <h2>Guias para organizar o amigo secreto</h2>
      </div>
      <nav class="related" style="max-width:none;margin:0" aria-label="Guias">{cards}</nav>
    </section>

"""
        h = h.replace('    <section id="perguntas">', guides + '    <section id="perguntas">', 1)
    else:
        cards = home_cards()
        h = re.sub(r'(<nav class="related" style="max-width:none;margin:0" aria-label="Guias">).*?(</nav>)', lambda m: m.group(1) + cards + m.group(2), h, count=1, flags=re.S)
        h = h.replace("<h2>Tudo para organizar o amigo secreto</h2>", "<h2>Guias para organizar o amigo secreto</h2>")
    # «Ver um exemplo» saiu da página inicial a 17 nov (produto): um objetivo por página, «Criar um sorteio».
    # A página /exemplo/ continua publicada; só deixou de ter link no início. Se o link voltar ao HTML, tira-se.
    h = re.sub(r'\n\s*<p class="ex-link"[^\n]*?href="/exemplo/".*?</p>', '', h, count=1)
    # Linha de ajuda em «Entrar no meu sorteio» (30 nov): a mensagem do grupo (/ir/grupo/) passou a abrir esta secção.
    h = re.sub(r'\n\s*<p class="join-help">.*?</p>', '', h, count=1, flags=re.S)
    lead = '<p class="lead">Abre o link do email do Sapatinho ou cola-o aqui.</p>'
    if lead not in h:
        raise SystemExit("index.html: não encontrei a frase da secção #entrar para a linha de ajuda")
    h = h.replace(lead, lead + '\n          ' + JOIN_HELP, 1)
    if ".join .join-help{" not in h:
        h = h.replace(".join .err{", ".join .join-help{font-size:.88rem;color:var(--muted)}\n.join .join-help a{color:var(--ink)}\n.join .err{", 1)
    # Linha do número real logo abaixo do botão «Começar o sorteio», dentro do formulário (discreta, não é um botão).
    h = re.sub(r'\n\s*<p class="proof">.*?</p>', '', h, count=1, flags=re.S)
    row_end = '            <button class="btn" type="submit">Começar o sorteio</button>\n          </div>'
    if row_end not in h:
        raise SystemExit("index.html: não encontrei o botão «Começar o sorteio» para a linha do número real")
    h = h.replace(row_end, row_end + '\n          ' + HOME_PROOF, 1)
    if ".start .proof{" not in h:
        h = h.replace(".start .btn{", ".start .proof{font-size:.85rem;color:var(--soft);margin:2px 0 0}\n.start .btn{", 1)
    if ".faq details p a{" not in h:
        h = h.replace(".faq details p{color:var(--soft);margin-top:10px;max-width:60ch}",
                      ".faq details p{color:var(--soft);margin-top:10px;max-width:60ch}\n.faq details p a{color:var(--paper)}")
    open(f, "w").write(h)

def patch_criar():
    f = f"{SITE}/criar.html"
    h = open(f).read()
    # 29 nov: «criar sorteio de amigo secreto». «Amigo secreto online» e «sorteio amigo secreto» são da página
    # inicial desde 28 nov; o /criar deixou de usar «online» no título para não competir com ela.
    title = "Criar sorteio de amigo secreto grátis | Sapatinho"
    desc = "Cria o sorteio de amigo secreto do teu grupo em dois minutos: nomes, emails, limite da prenda e quem não se pode tirar. Cada um recebe o seu link. Grátis."
    graph = [ORG, WEBSITE, crumbs_ld([("Início", BASE + "/"), ("Criar sorteio", BASE + "/criar")])]
    newhead = head(title, desc, BASE + "/criar", og_title="Criar sorteio de amigo secreto grátis · Sapatinho",
                   og_desc="Cria o sorteio de amigo secreto: escreve os nomes e os emails, carrega em «Fazer o sorteio e enviar convites» e cada pessoa recebe o convite. Grátis e sem registo.",
                   jsonld={"@context": "https://schema.org", "@graph": graph})
    h = re.sub(r"<head>.*?<style>", "<head>\n" + newhead + "<style>", h, count=1, flags=re.S)
    h = re.sub(r'<header class="top">.*?</header>', HEADER.replace('<a class="nav-cta" href="/criar">Criar sorteio</a>', '<a href="/#entrar">Entrar no sorteio</a>'), h, count=1, flags=re.S)
    h = re.sub(r'<footer class="foot.*?</footer>', FOOTER, h, count=1, flags=re.S)
    h = re.sub(r'<div class="eyebrow">Criar[^<]*</div>', '<div class="eyebrow">Criar sorteio de amigo secreto</div>', h, count=1)
    open(f, "w").write(h)

def patch_private(path, title):
    """Draw, organiser and 404 pages: never indexed."""
    f = f"{SITE}/{path}"
    h = open(f).read()
    if 'name="robots"' not in h:
        h = h.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    else:
        h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', h)
    if "theme-color" not in h:
        h = h.replace("<title>", '<meta name="theme-color" content="#0f2a22">\n<title>', 1)
    open(f, "w").write(h)

def write_404():
    h = head("Página não encontrada · Sapatinho", "Esta página não existe.", BASE + "/", robots="noindex")
    main = """    <div class="article-head" style="padding-block:60px">
      <div class="eyebrow">Erro 404</div>
      <h1>Esta página não existe</h1>
      <p class="dek">Se vieste de um convite, confirma que abriste o link completo do email.</p>
      <p><a class="btn" href="/">Voltar ao início</a></p>
    </div>"""
    open(f"{SITE}/404.html", "w").write(page_shell(h, main))

# Endereços de contagem sem cookies (produto, 13 nov): página fixa que segue de imediato para o destino.
# A Cloudflare Web Analytics conta a visita ao caminho /ir/<origem>/. Nunca levam nomes, payload nem parâmetros.
# Ficam fora do sitemap e têm noindex. Sem JavaScript: só meta refresh e um link visível.
IR = {
    "grupo": ("/#entrar", "o teu convite"),                             # mensagem que quem organiza partilha no grupo (/criar); desde 30 nov vai para «Entrar no meu sorteio» (quem a lê é convidado)
    # «Mais ajuda» na linha «Não encontras o email?» da secção #entrar da página inicial (30 nov).
    # «Copiar lembrete para o grupo» na /org (2 dez): link igual para todos, sem nomes nem nada do link de organizador.
    "org-lembrete": ("/#entrar", "o teu convite"),
    "nao-recebi": ("/#nao-recebi", "a resposta nas perguntas frequentes"),
    # «Recebeste um convite?» no topo do /criar (ideia do CIO aprovada a 7 dez): linha retirada a 12 dez (0 visitas em 8–10 dez), endereço mantido.
    "criar-convite": ("/#entrar", "o teu convite"),
    # «Como ajudar quem não recebeu» na caixa «A troca é hoje ou amanhã?» do ecrã final do /criar (ideia do CIO de 11 dez).
    "criar-ja": ("/#entrar", "o teu convite"),
    # «Perdeste o link de organizador?» na mesma linha (ideia do CIO de 2 dez): a resposta «Perdi o link de organizador. E agora?».
    # Passa por /ir/ (e não só pela âncora) porque a página inicial só abre a pergunta ao carregar.
    "org-perdido": ("/#perdi-link-organizador", "a resposta nas perguntas frequentes"),
    # «Depois de escolheres a prenda» no /r e no /sorteio (30 nov): sem nada do link do convite.
    "r/etiquetas": ("/cartoes-etiquetas-amigo-secreto-imprimir/", "as etiquetas para imprimir"),
    "r/pistas": ("/pistas-e-mensagens-amigo-secreto/", "as ideias de pistas"),
    "sorteio": ("/criar", "criar um sorteio"),                          # «Faz o sorteio dele aqui, grátis» no /r e no /sorteio: ligação retirada a 29 nov (0 visitas em 25–27 nov), endereço mantido
    "calendario": ("/ideias-de-prendas-amigo-secreto/", "ideias de prendas"),  # lembrete do calendário no /r
    "guia": ("/criar", "criar um sorteio"),                             # botões «Criar sorteio» dentro dos guias
    "emails": ("/criar", "criar um sorteio"),                           # «cria o sorteio» no guia da empresa: ligação passou a /criar a 29 nov (0 visitas em 25–27 nov), endereço mantido
    "exemplo": ("/criar", "criar um sorteio"),                          # «Criar o meu sorteio» na página /exemplo/
    "org": ("/criar", "criar um sorteio"),                              # «Organizar o sorteio de outro grupo» no /org (15 nov); botão retirado a 18 nov, endereço mantido
    "lembrete": ("/criar", "criar um sorteio"),                         # «Copiar lembrete para o grupo» no /org (17 nov): sem uso (o lembrete mede-se pela taxa no /painel)
    # Página da bio das redes sociais /links/ (16 nov): conta quem vem do Instagram e do Facebook.
    "redes": ("/criar", "criar um sorteio"),                            # «Criar sorteio grátis» no /links/
    "redes-prendas": ("/prendas-amigo-secreto-ate-5-euros/", "prendas até 5 €"),  # «Ideias de prendas por preço» no /links/
    # Botões de prendas no /r e no /sorteio: um endereço por página de destino (a faixa de preço já está no destino).
    # O total soma-se pelo prefixo /ir/prendas/ na Cloudflare Web Analytics.
    "prendas/ate-5": ("/prendas-amigo-secreto-ate-5-euros/", "prendas até 5 €"),
    "prendas/ate-10": ("/prendas-amigo-secreto-ate-10-euros/", "prendas até 10 €"),
    "prendas/ate-15": ("/prendas-amigo-secreto-ate-15-euros/", "prendas até 15 €"),
    "prendas/ate-20": ("/prendas-amigo-secreto-ate-20-euros/", "prendas até 20 €"),
    "prendas/engracadas": ("/prendas-engracadas-amigo-secreto/", "prendas engraçadas"),
    "prendas/ideias": ("/ideias-de-prendas-amigo-secreto/", "ideias de prendas"),
    "prendas/ultima-hora": ("/prendas-ultima-hora-amigo-secreto/", "prendas de última hora"),
    # Grupos de 1 a 4 € (reparo do qa, 2 dez): no lugar de «Prendas até 5 €», que passava o limite.
    "prendas/feitas-por-ti": ("/prendas-amigo-secreto-ate-5-euros/#feito", "prendas feitas por ti"),
    # Emails do worker (19 nov): rodapé «Tens outro grupo?» nos 2 emails e «Ver mais ideias» do email de confirmação.
    # Um endereço por faixa de suggestions() em worker/worker.js; o total soma-se pelo prefixo /ir/email-prendas/.
    "email": ("/criar", "criar um sorteio"),
    # «Porquê?» na caixa do limite diário de emails no /criar (plano B da quota, 25 nov): conta os dias em que esgotou.
    "quota": ("/#limite-de-emails", "a resposta nas perguntas frequentes"),
    # «Porquê 30?» na nota que aparece no /criar quando a lista chega às 30 pessoas (28 nov): mede a procura de grupos maiores.
    "mais-30": ("/#quantas-pessoas", "a resposta nas perguntas frequentes"),
    "email-prendas/ate-5": ("/prendas-amigo-secreto-ate-5-euros/", "prendas até 5 €"),
    "email-prendas/ate-10": ("/prendas-amigo-secreto-ate-10-euros/", "prendas até 10 €"),
    "email-prendas/ate-15": ("/prendas-amigo-secreto-ate-15-euros/", "prendas até 15 €"),
    "email-prendas/ate-20": ("/prendas-amigo-secreto-ate-20-euros/", "prendas até 20 €"),
    "email-prendas/ate-50": ("/ideias-de-prendas-amigo-secreto/#ate-50", "prendas até 50 €"),
    "email-prendas/ideias": ("/ideias-de-prendas-amigo-secreto/", "ideias de prendas"),
    # Caixa da Amazon no /r e no /sorteio (25 nov): as pesquisas por escalão e a Black Friday passam a ser contadas.
    # Destinos na Amazon.es com o código próprio do /r (sapatinhores-21), iguais às pesquisas que o /r fazia direto
    # (encodeURIComponent do JavaScript). O total por escalão soma-se pelo prefixo /ir/amazon/ate-<N>/.
    # Black Friday: endereço do comunicado da Amazon de 10 nov 2026 (www.amazon.es/blackfriday).
    "amazon/ate-5/chocolates": ("https://www.amazon.es/s?k=bombones&rh=p_36%3A-500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-5/meias": ("https://www.amazon.es/s?k=calcetines%20navidad&rh=p_36%3A-500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-5/canecas": ("https://www.amazon.es/s?k=taza%20divertida&rh=p_36%3A-500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-10/cartas": ("https://www.amazon.es/s?k=juego%20de%20cartas&rh=p_36%3A-1000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-10/velas": ("https://www.amazon.es/s?k=vela%20aromatica&rh=p_36%3A-1000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-10/porta-chaves": ("https://www.amazon.es/s?k=llavero%20original&rh=p_36%3A-1000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-15/mantas": ("https://www.amazon.es/s?k=manta%20polar&rh=p_36%3A-1500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-15/canecas-termicas": ("https://www.amazon.es/s?k=taza%20termica&rh=p_36%3A-1500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-15/puzzles": ("https://www.amazon.es/s?k=puzzle%201000%20piezas&rh=p_36%3A-1500&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-20/colunas": ("https://www.amazon.es/s?k=altavoz%20bluetooth&rh=p_36%3A-2000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-20/jogos": ("https://www.amazon.es/s?k=juego%20de%20mesa&rh=p_36%3A-2000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-20/garrafas": ("https://www.amazon.es/s?k=botella%20termica&rh=p_36%3A-2000&tag=sapatinhores-21", "a Amazon"),
    "amazon/bf": ("https://www.amazon.es/blackfriday?tag=sapatinhores-21", "as ofertas da Amazon"),  # linha da Black Friday retirada do /r a 30 nov; endereço mantido
    # Grupos de 30 a 49 € e de 50 € (30 nov; arredondado para baixo, nunca passa o limite): 3 pesquisas com o filtro do escalão. Soma-se pelo prefixo /ir/amazon/ate-30/ e /ir/amazon/ate-50/.
    "amazon/ate-30/auscultadores": ("https://www.amazon.es/s?k=auriculares%20inalambricos&rh=p_36%3A-3000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-30/perfumes": ("https://www.amazon.es/s?k=perfume&rh=p_36%3A-3000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-30/construcoes": ("https://www.amazon.es/s?k=juego%20de%20construccion&rh=p_36%3A-3000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-50/relogios": ("https://www.amazon.es/s?k=smartwatch&rh=p_36%3A-5000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-50/mochilas": ("https://www.amazon.es/s?k=mochila&rh=p_36%3A-5000&tag=sapatinhores-21", "a Amazon"),
    "amazon/ate-50/cafeteiras": ("https://www.amazon.es/s?k=cafetera&rh=p_36%3A-5000&tag=sapatinhores-21", "a Amazon"),
    # Grupos sem limite (ou acima de 50 €): «Escolhe o preço». Soma-se pelo prefixo /ir/amazon/livre/.
    "amazon/livre/ate-15": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-1500&tag=sapatinhores-21", "a Amazon"),
    "amazon/livre/ate-30": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-3000&tag=sapatinhores-21", "a Amazon"),
    "amazon/livre/ate-50": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-5000&tag=sapatinhores-21", "a Amazon"),
    # «Encomenda até dia X» (1 a 15 dez, 30 nov): um endereço por escalão do grupo; sem limite, prendas de Natal sem filtro.
    # O total soma-se pelo prefixo /ir/amazon/prazo/.
    "amazon/prazo/ate-5": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-500&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/ate-10": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-1000&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/ate-15": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-1500&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/ate-20": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-2000&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/ate-30": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-3000&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/ate-50": ("https://www.amazon.es/s?k=regalo%20navidad&rh=p_36%3A-5000&tag=sapatinhores-21", "a Amazon"),
    "amazon/prazo/livre": ("https://www.amazon.es/s?k=regalo%20navidad&tag=sapatinhores-21", "a Amazon"),
    # «Apoia o Sapatinho» (ideia de 28 nov, produto 30 nov): «oferecer um café» no fim do ecrã final do /criar e do /r (e do /sorteio).
    # Contributo voluntário na página do Diogo no Buy Me a Coffee. Sem referrer e sem nada do convite ou do link de organizador.
    # O total soma-se pelo prefixo /ir/apoio/ na Cloudflare Web Analytics.
    "apoio/criar": ("https://buymeacoffee.com/sapatinho", "a página de contributos"),
    "apoio/r": ("https://buymeacoffee.com/sapatinho", "a página de contributos"),
}

def write_ir():
    for origem, (dest, label) in IR.items():
        # Destinos fora do site (Amazon): «strict-origin» (igual ao /r) para a Amazon ver só o domínio (as regras pedem que se saiba de que
        # site vem o clique; o caminho /ir/... não leva nada pessoal) e o link visível com rel de afiliado.
        # Outros destinos fora do site (apoio, 30 nov): sem referrer e sem rel de afiliado.
        ext = dest.startswith("https://")
        aff = ext and dest.startswith("https://www.amazon.")
        ref = "strict-origin" if aff else "no-referrer"
        rel = ' rel="sponsored nofollow"' if aff else (' rel="noopener noreferrer"' if ext else "")
        dest = html.escape(dest)  # & -> &amp; no meta refresh e no link
        os.makedirs(f"{SITE}/ir/{origem}", exist_ok=True)
        open(f"{SITE}/ir/{origem}/index.html", "w").write(f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="referrer" content="{ref}">
<meta http-equiv="refresh" content="0;url={dest}">
<title>Sapatinho</title>
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<main class="wrap"><p>A abrir… Se não abrir sozinho, <a href="{dest}"{rel}>segue para {label}</a>.</p></main>
</body>
</html>
""")

# ---------------------------------------------------------------- /exemplo/
# «Vê um exemplo antes de criar» (ideia do CIO aprovada a 14 nov; produto). Página fixa, só HTML/CSS, sem API
# e com um grupo inventado. Fica com noindex e fora do sitemap: serve quem já está no site e hesita antes do
# /criar; não deve competir no Google com /como-funciona-o-sapatinho-privacidade/ (do seo).
# O botão passa por /ir/exemplo/ para se contar quantos seguem para o /criar.
EX_GROUP = "Jantar de Natal da equipa"
EX_NAMES = ["Marta", "Rui", "Inês", "Tiago", "Carla", "Bruno"]
EX_CSS = """<style>
.ex-steps{display:grid;gap:22px;margin:0 0 28px}
.ex-step{display:grid;gap:12px}
.ex-step h2{font-family:var(--display);font-weight:400;font-size:clamp(1.35rem,4vw,1.7rem);color:var(--paper);margin:0}
.ex-step h2 span{display:inline-block;min-width:1.7em;height:1.7em;line-height:1.7em;text-align:center;border-radius:50%;background:var(--ember);color:#fff;font-family:inherit;font-size:.8em;margin-right:8px}
.ex-step > p{color:var(--soft);margin:0;max-width:60ch}
.ex-mail{background:#fff;color:var(--ink);border-radius:14px;overflow:hidden;max-width:560px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.ex-mail-h{background:var(--paper-2);padding:10px 16px;font-size:.85rem;color:var(--muted);border-bottom:1px solid var(--line);overflow-wrap:anywhere}
.ex-mail-h b{color:var(--ink);font-weight:600}
.ex-mail-b{padding:20px 18px 22px}
.ex-mail-b .g{font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ember);font-weight:600}
.ex-mail-b h3{font-family:Georgia,serif;font-weight:400;font-size:1.5rem;line-height:1.15;margin:6px 0 10px}
.ex-mail-b p{margin:0 0 12px;color:var(--ink);font-size:.98rem}
.ex-mail-b .small{font-size:.85rem;color:var(--muted)}
.ex-mail-b .fake-btn{display:inline-block;background:var(--ember);color:#fff;border-radius:999px;padding:11px 20px;font-weight:600;margin:4px 0 14px}
.ex-mail-b .who{font-family:Georgia,serif;font-size:2.2rem;line-height:1.1;margin:2px 0 12px;color:var(--ember)}
.ex-mail-b ul{margin:6px 0 10px;padding-left:20px}
.ex-mail-b li{margin:4px 0}
.ex-ideas{border-top:1px solid var(--line);padding-top:12px;margin-top:6px}
.ex-ideas b{font-size:.9rem}
.ex-page{background:var(--paper);color:var(--ink);border-radius:18px;padding:22px 18px;max-width:560px}
.ex-page .who{font-family:var(--display);font-size:2.4rem;color:var(--ember);margin:4px 0 14px}
.ex-facts{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 14px}
.ex-facts div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 8px;text-align:center}
.ex-facts b{display:block;font-size:1.1rem}
.ex-facts small{color:var(--muted);font-size:.78rem}
.ex-chips{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0}
.ex-chips span{border:1px solid var(--line);background:#fff;border-radius:999px;padding:7px 12px;font-size:.88rem}
.ex-names{display:flex;flex-wrap:wrap;gap:8px;margin:0}
.ex-names span{background:var(--night-2);color:var(--paper);border:1px solid rgba(255,255,255,.12);border-radius:999px;padding:6px 12px;font-size:.92rem}
.ex-note{font-size:.85rem;color:var(--soft);margin:0}
.ex-cta{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin:8px 0 32px}
@media (max-width:760px){
  .ex-mail-b{padding:16px 14px 18px}
  .ex-mail-b h3{font-size:1.3rem}
  .ex-page{padding:18px 14px}
  .ex-page .who,.ex-mail-b .who{font-size:2rem}
  .ex-cta .btn{width:100%;text-align:center}
}
</style>
"""

def build_exemplo():
    url = BASE + "/exemplo/"
    h = head("Exemplo de amigo secreto: o email e o resultado | Sapatinho",
             "Vê como fica um amigo secreto no Sapatinho antes de criares o teu: o convite por email, a roleta e o resultado, com um grupo inventado.",
             url, robots="noindex, follow", extra=EX_CSS)
    names = "".join(f"<span>{n}</span>" for n in EX_NAMES)
    ideas = ["Um livro recente de um autor de que a pessoa goste", "Uma garrafa térmica", "Um jogo de tabuleiro pequeno ou de viagem"]
    ideas_li = "".join(f"<li>{i}</li>" for i in ideas)
    main = f"""    <nav class="crumbs" aria-label="Estás aqui"><a href="/">Início</a><span aria-hidden="true">›</span><span>Exemplo</span></nav>
    <div class="article-head"><div class="eyebrow">Exemplo com um grupo inventado</div><h1>Vê como fica antes de criares o teu</h1>
      <p class="dek">O grupo «{EX_GROUP}» tem 6 pessoas, limite de 15 € e troca de prendas a 18 de dezembro. É isto que cada pessoa recebe.</p></div>
    <div class="ex-cta"><a class="btn" href="/ir/exemplo/">Criar o meu sorteio</a><span class="ex-note">Grátis, sem registo, 3 a 30 pessoas.</span></div>

    <div class="ex-steps">
      <section class="ex-step">
        <h2><span>1</span>Quem organiza escreve os nomes</h2>
        <p>Nomes e emails do grupo, o limite da prenda e a data da troca. O Sapatinho faz o sorteio e ninguém se tira a si próprio.</p>
        <div class="ex-names" aria-label="Participantes do exemplo">{names}</div>
      </section>

      <section class="ex-step">
        <h2><span>2</span>Cada pessoa recebe um convite por email</h2>
        <p>O convite tem um link só dessa pessoa. Este é o da Marta:</p>
        <div class="ex-mail" aria-label="Exemplo do email de convite">
          <div class="ex-mail-h"><b>Sapatinho</b> · Marta, estás no amigo secreto «{EX_GROUP}»</div>
          <div class="ex-mail-b">
            <div class="g">{EX_GROUP}</div>
            <h3>Olá, Marta! Está na hora de sortear.</h3>
            <p>Estás no amigo secreto <b>{EX_GROUP}</b>, com 6 participantes. Carrega no botão para descobrires quem te saiu.</p>
            <p>Limite da prenda: <b>15 €</b><br>Troca de prendas: <b>18 de dezembro</b></p>
            <span class="fake-btn" aria-hidden="true">Sortear o meu amigo secreto</span>
            <p class="small">Este link é só teu. Não o reencaminhes a ninguém. Depois de sortear, normalmente enviamos-te outro email com o nome, para confirmares sempre que quiseres.</p>
          </div>
        </div>
      </section>

      <section class="ex-step">
        <h2><span>3</span>A pessoa roda a roleta e vê quem lhe saiu</h2>
        <p>No link pessoal, a Marta roda a roleta no telemóvel. A página mostra o nome, o limite, a data e ideias de prendas dentro do limite.</p>
        <div class="ex-page" aria-label="Exemplo da página do resultado">
          <div class="eyebrow" style="color:var(--ember)">{EX_GROUP}</div>
          <p style="margin:6px 0 0">Marta, o teu amigo secreto é</p>
          <div class="who">Tiago</div>
          <div class="ex-facts"><div><b>6</b><small>Participantes</small></div><div><b>15 €</b><small>Limite</small></div><div><b>18 dez</b><small>Troca</small></div></div>
          <p style="margin:0"><b>Já sabes a quem vais dar. Precisas de ideias até 15 €?</b></p>
          <div class="ex-chips" aria-hidden="true"><span>Prendas até 15 €</span><span>Prendas de última hora</span></div>
        </div>
      </section>

      <section class="ex-step">
        <h2><span>4</span>Normalmente, recebe também um segundo email</h2>
        <p>Com o nome e três ideias de prendas dentro do limite. Se não chegar, o link do convite mostra sempre quem lhe saiu.</p>
        <div class="ex-mail" aria-label="Exemplo do email com o resultado">
          <div class="ex-mail-h"><b>Sapatinho</b> · Marta, já sabes quem te saiu · {EX_GROUP}</div>
          <div class="ex-mail-b">
            <div class="g">{EX_GROUP}</div>
            <p>Marta, o teu amigo secreto é</p>
            <div class="who">Tiago</div>
            <p>Limite da prenda: <b>15 €</b><br>Troca de prendas: <b>18 de dezembro</b></p>
            <p class="small">Guarda segredo! Guarda este email para confirmares quando precisares.</p>
            <div class="ex-ideas"><b>Três ideias até 15 €</b><ul>{ideas_li}</ul></div>
          </div>
        </div>
      </section>
    </div>

    <div class="cta-box"><p><b>A página de quem organiza não mostra quem tirou quem.</b>Cada pessoa só vê o seu resultado no seu link. Tudo por email, grátis e sem registo.</p><a class="btn" href="/ir/exemplo/">Criar o meu sorteio</a></div>
    <p class="ex-note" style="margin-top:14px">Os nomes, o grupo e as datas desta página são inventados.</p>"""
    os.makedirs(f"{SITE}/exemplo", exist_ok=True)
    open(f"{SITE}/exemplo/index.html", "w").write(page_shell(h, main))

# Data da última mudança de conteúdo da página inicial (28 nov: título, descrição, bloco «Como funciona» e 1 pergunta).
HOME_MODIFIED = "2026-11-28"
# Data da última mudança do /criar (29 nov: título, descrição e og para «criar sorteio de amigo secreto»).
CRIAR_MODIFIED = "2026-11-29"

def write_sitemap():
    urls = [("/", "1.0", "weekly", HOME_MODIFIED), ("/criar", "0.9", "monthly", CRIAR_MODIFIED)]
    urls += [(f"/{p['slug']}/", "0.8", "monthly", p.get("modified", p.get("date", PUBLISHED))) for p in PAGES]
    urls += [("/guias/", "0.7", "monthly", MODIFIED), ("/privacidade/", "0.3", "yearly", PUBLISHED)]
    body = "\n".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{lm}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>" for u, pr, c, lm in urls)
    open(f"{SITE}/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')
    open(f"{SITE}/robots.txt", "w").write(f"""User-agent: *
Allow: /
Disallow: /r/
Disallow: /r$
Disallow: /org
Disallow: /api/
Disallow: /painel

Sitemap: {BASE}/sitemap.xml
""")

if __name__ == "__main__":
    for p in PAGES:
        build_guide(p)
    build_privacy()
    build_hub()
    patch_home()
    patch_criar()
    for path in ["sorteio.html", "r.html", "org.html"]:
        patch_private(path, None)
    write_404()
    build_exemplo()
    write_ir()
    write_sitemap()
    print("ok")
