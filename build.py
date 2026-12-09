"""Gera o site estático da M.A. Telhado Mágico, sem dependências de runtime."""

from __future__ import annotations

import html
import json
import os
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).parent
SITE_URL = os.environ.get("SITE_URL", "https://matelhadomagico.vercel.app").rstrip("/")
PHONE = "5551996607127"
PHONE_DISPLAY = "(51) 99660-7127"
ADDRESS = "Rua Pampeiro, 476, bairro Campina, São Leopoldo – RS"
BRAND = "M.A. Telhado Mágico"
SOCIALS = {
    "Instagram": "https://www.instagram.com/matelhadosmagico/",
    "Facebook": "https://www.facebook.com/profile.php?id=61568369952092",
    "TikTok": "https://www.tiktok.com/@matelhadomagico",
    "YouTube": "https://www.youtube.com/@m.atelhadomagico",
}
MEDIA = "/assets/media/"


def wa(message: str = "Olá! Encontrei a M.A. Telhado Mágico pelo site e gostaria de solicitar um orçamento gratuito.") -> str:
    return f"https://wa.me/{PHONE}?text={quote(message)}"


def service_wa(name: str) -> str:
    return wa(f"Olá! Encontrei a M.A. Telhado Mágico pelo site e gostaria de solicitar um orçamento gratuito para {name.lower()}.")


SERVICES = [
    {
        "slug": "limpeza-de-telhado-a-seco",
        "name": "Limpeza de telhado a seco",
        "short": "Limpeza de telhados sem uso de água durante a aplicação do método.",
        "intro": "O serviço em destaque da M.A. Telhado Mágico é a limpeza de telhado a seco em São Leopoldo. Durante a aplicação desse método, não se utiliza água.",
        "body": [
            "A proposta é cuidar da aparência do telhado por meio do método a seco informado pela empresa. Como cada cobertura tem suas próprias condições, o primeiro passo é compartilhar fotos e informações do imóvel para conversar sobre o serviço adequado.",
            "A expressão ‘a seco’ descreve a aplicação do método, sem uso de água nessa etapa. Ela não é uma promessa sobre todas as etapas posteriores, produtos utilizados, prazo ou resultado específico.",
        ],
        "questions": [
            ("A limpeza a seco usa água?", "Segundo a empresa, não há uso de água durante a aplicação do método a seco. Para entender todas as etapas do atendimento, converse diretamente com a equipe."),
            ("Como pedir um orçamento?", "Envie pelo WhatsApp fotos do telhado, a cidade do imóvel e uma breve descrição do que deseja. O orçamento é gratuito."),
        ],
        "media": "transformacao-real-depois.webp",
        "media_alt": "Telhado de residência após serviço registrado pela M.A. Telhado Mágico",
    },
    {
        "slug": "limpeza-de-telhado-com-jato",
        "name": "Limpeza de telhado com jato",
        "short": "Uma opção de limpeza de telhados oferecida pela empresa.",
        "intro": "A M.A. Telhado Mágico também realiza limpeza de telhados com jato em São Leopoldo – RS.",
        "body": [
            "O método com jato é uma alternativa para quem procura renovar a aparência da cobertura. A escolha do serviço deve considerar as condições do telhado e as informações apresentadas à empresa no pedido de orçamento.",
            "Envie fotografias do imóvel pelo WhatsApp e descreva o que precisa. A equipe poderá orientar a conversa comercial sem que você precise adivinhar o tipo de atendimento.",
        ],
        "questions": [("A empresa também trabalha com limpeza a seco?", "Sim. A limpeza de telhado a seco é o serviço de destaque da M.A. Telhado Mágico.")],
        "media": "ilustracao-profissional-limpeza.webp",
        "media_alt": "Ilustração fornecida pela empresa de profissional realizando limpeza de telhado",
        "media_note": "Ilustração fornecida pela empresa.",
    },
    {
        "slug": "limpeza-de-calcadas",
        "name": "Limpeza de calçadas",
        "short": "Cuidado com a aparência das áreas externas de circulação.",
        "intro": "A limpeza de calçadas integra os serviços para superfícies externas da M.A. Telhado Mágico em São Leopoldo.",
        "body": [
            "A calçada faz parte da primeira impressão de um imóvel. Se a superfície precisa de limpeza, descreva a área e envie fotos para iniciar uma conversa sobre o atendimento.",
            "O orçamento é gratuito. A empresa poderá avaliar as informações enviadas antes de combinar os detalhes do serviço.",
        ],
        "questions": [("Posso enviar fotos da calçada?", "Sim. Fotos e uma breve descrição ajudam a iniciar o pedido de orçamento pelo WhatsApp.")],
    },
    {
        "slug": "limpeza-de-fachadas",
        "name": "Limpeza de fachadas",
        "short": "Atenção à superfície que apresenta o imóvel para a rua.",
        "intro": "A M.A. Telhado Mágico oferece limpeza de fachadas em São Leopoldo – RS.",
        "body": [
            "A fachada é uma parte visível e importante do imóvel. Para conversar sobre a limpeza, envie fotos da área e informe a cidade e o tipo de superfície.",
            "As características do atendimento são combinadas a partir das informações do local; não há preço ou resultado padrão anunciado nesta página.",
        ],
        "questions": [("A limpeza de fachadas tem orçamento gratuito?", "Sim. Você pode solicitar um orçamento gratuito pelo WhatsApp da empresa.")],
    },
    {
        "slug": "limpeza-de-muros-e-paredes",
        "name": "Limpeza de muros e paredes",
        "short": "Limpeza de superfícies externas para renovar a apresentação do espaço.",
        "intro": "Muros e paredes externas também fazem parte dos serviços de limpeza da M.A. Telhado Mágico.",
        "body": [
            "Essas superfícies estão expostas ao tempo e podem precisar de atenção. Compartilhe fotos e descreva a área para que a equipe entenda a sua necessidade.",
            "O atendimento é solicitado pelo WhatsApp, com orçamento gratuito e definição dos detalhes em conversa com a empresa.",
        ],
        "questions": [("É possível pedir limpeza de muro junto com outro serviço?", "Informe todos os serviços desejados na mensagem de orçamento para conversar sobre as possibilidades com a empresa.")],
    },
    {
        "slug": "pintura-mecanizada",
        "name": "Pintura mecanizada",
        "short": "Serviço de pintura oferecido pela M.A. Telhado Mágico.",
        "intro": "A pintura mecanizada é uma das opções de atendimento da M.A. Telhado Mágico em São Leopoldo – RS.",
        "body": [
            "Se o seu projeto envolve pintura, envie fotos da área e conte o que pretende fazer. A equipe poderá conversar sobre o serviço e preparar um orçamento gratuito.",
            "Não anunciamos nesta página equipamentos, produtos, acabamentos ou prazos específicos sem confirmação da empresa.",
        ],
        "questions": [("Como solicitar pintura mecanizada?", "Entre em contato pelo WhatsApp com fotos da área, a cidade do imóvel e uma breve descrição do projeto.")],
    },
]


FAQ = [
    ("Como funciona a limpeza de telhado a seco?", "É o método de limpeza de telhados destacado pela M.A. Telhado Mágico. Durante sua aplicação, não se utiliza água. As demais etapas e condições são esclarecidas diretamente com a empresa."),
    ("A empresa trabalha sem utilizar água?", "Na aplicação do método de limpeza de telhado a seco, sim. A empresa também oferece limpeza de telhado com jato."),
    ("Também realiza limpeza com jato?", "Sim. A limpeza de telhado com jato faz parte dos serviços oferecidos."),
    ("Quais serviços são oferecidos?", "Limpeza de telhado a seco e com jato, limpeza de calçadas, fachadas, muros e paredes, além de pintura mecanizada."),
    ("Quanto custa a limpeza de um telhado?", "O valor depende das informações do imóvel e do serviço solicitado. Peça um orçamento gratuito pelo WhatsApp."),
    ("Como solicitar um orçamento gratuito?", "Entre em contato pelo WhatsApp, informe a cidade e o serviço desejado e, se possível, envie fotos do local."),
    ("A empresa realiza limpeza de fachadas?", "Sim. A limpeza de fachadas é um dos serviços apresentados pela M.A. Telhado Mágico."),
    ("A empresa realiza pintura mecanizada?", "Sim. Você pode solicitar informações e orçamento para pintura mecanizada pelo WhatsApp."),
    ("Onde a empresa atende?", "Atendemos São Leopoldo e região, no Rio Grande do Sul. Confirme pelo WhatsApp o atendimento no seu endereço."),
    ("Posso enviar fotos pelo WhatsApp?", "Sim. Fotos do telhado ou da superfície externa ajudam a explicar o que você precisa."),
]


def arrow() -> str:
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>'


def wa_button(label: str, message: str | None = None, css: str = "btn btn-yellow", service: str | None = None) -> str:
    href = service_wa(service) if service else wa(message or "Olá! Encontrei a M.A. Telhado Mágico pelo site e gostaria de solicitar um orçamento gratuito.")
    return f'<a class="{css}" href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer" data-conversion="whatsapp">{html.escape(label)}{arrow()}</a>'


def brand(priority: bool = False) -> str:
    hint = ' fetchpriority="high"' if priority else ' loading="lazy"'
    return f'<a class="brand" href="/" aria-label="M.A. Telhado Mágico, início"><img src="{MEDIA}marca-ma-telhado-magico.webp" srcset="{MEDIA}marca-ma-telhado-magico-220.webp 220w, {MEDIA}marca-ma-telhado-magico.webp 560w" sizes="120px" width="560" height="560" alt="M.A. Telhado Mágico"{hint}/></a>'


def header(active: str) -> str:
    links = [("/", "Início"), ("/#servicos", "Serviços"), ("/antes-e-depois/", "Antes e Depois"), ("/sobre/", "Sobre Nós"), ("/#perguntas", "Perguntas Frequentes"), ("/contato/", "Contato")]
    nav = "".join(f'<a href="{href}"{(" aria-current=\"page\"" if active == href else "")}>{label}</a>' for href, label in links)
    return f'''<div class="progress" aria-hidden="true"></div><a class="skip-link" href="#main">Pular para o conteúdo</a>
<header class="site-header" id="top"><div class="header-inner">{brand(True)}<button class="menu-toggle" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="main-nav"><span></span><span></span></button><nav class="main-nav" id="main-nav" aria-label="Navegação principal">{nav}{wa_button("Orçamento gratuito", css="nav-cta", service="limpeza de telhado")}</nav></div></header>'''


def footer() -> str:
    def icon(name: str) -> str:
        svg = ET.parse(ROOT / "assets" / "icons" / f"{name.lower()}.svg").getroot()
        paths = "".join(f'<path d="{html.escape(node.attrib["d"], quote=True)}"/>' for node in svg.iter() if node.tag.endswith("path"))
        return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{paths}</svg>'

    social = "".join(f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{icon(name)}<span>{name}</span></a>' for name, url in SOCIALS.items())
    return f'''<footer class="site-footer"><div class="footer-top">{brand()}<div><h2>Vamos conversar sobre seu telhado?</h2>{wa_button("Solicitar orçamento gratuito")}</div></div><div class="footer-grid"><div><strong>M.A. Telhado Mágico</strong><p>Limpeza de telhados e superfícies externas em São Leopoldo e região, RS.</p><a href="tel:+{PHONE}">{PHONE_DISPLAY}</a><p>{ADDRESS}</p></div><nav aria-label="Páginas do site"><strong>Navegue</strong><a href="/">Início</a><a href="/#servicos">Serviços</a><a href="/antes-e-depois/">Antes e Depois</a><a href="/sobre/">Sobre Nós</a><a href="/contato/">Contato</a><a href="/politica-de-privacidade/">Política de privacidade</a></nav><div class="footer-social"><strong>Acompanhe</strong>{social}</div></div><div class="footer-bottom"><span>© 2026 M.A. Telhado Mágico. Imagens da demonstração identificadas como ilustrativas.</span><a href="https://mtsarts.com.br" target="_blank" rel="noopener noreferrer">Desenvolvido por MTS Arts</a></div></footer><a class="whatsapp-float" href="{wa()}" target="_blank" rel="noopener noreferrer" aria-label="Abrir WhatsApp da M.A. Telhado Mágico" data-conversion="whatsapp"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11 20l-2 6 6-2A13 13 0 1 0 16 3Zm0 2.5a10.5 10.5 0 0 1 0 21c-2 0-3.8-.5-5.3-1.5l-.5-.3-3.3 1 1-3.2-.3-.5A10.5 10.5 0 0 1 16 5.5Zm-5.2 4.7c-.5 0-1 .2-1.3.6-.5.5-1.2 1.3-1.2 3.1s1.3 3.5 1.5 3.8c.2.2 2.5 4 6.2 5.4 3.1 1.2 3.8 1 4.5.9.7-.1 2.3-.9 2.6-1.8.3-.8.3-1.5.2-1.7-.1-.2-.7-.4-1.5-.8l-2.3-1.1c-.3-.1-.6-.2-.8.2l-1.1 1.3c-.2.2-.4.3-.8.1-.4-.2-1.5-.5-2.9-1.8-1.1-1-1.8-2.2-2-2.6-.2-.4 0-.6.2-.8l.6-.7.4-.6c.1-.2 0-.5 0-.7l-1-2.5c-.3-.8-.6-.8-1.3-.8Z"/></svg></a><a class="mobile-cta" href="{wa()}" target="_blank" rel="noopener noreferrer" data-conversion="whatsapp">Solicitar orçamento gratuito {arrow()}</a>'''


def business_schema() -> dict:
    data = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": BRAND, "telephone": f"+{PHONE}", "address": {"@type": "PostalAddress", "streetAddress": "Rua Pampeiro, 476", "addressLocality": "São Leopoldo", "addressRegion": "RS", "addressCountry": "BR"}, "areaServed": {"@type": "City", "name": "São Leopoldo"}, "sameAs": list(SOCIALS.values())}
    if SITE_URL:
        data["url"] = SITE_URL + "/"
        data["logo"] = SITE_URL + MEDIA + "marca-ma-telhado-magico.webp"
    return data


def page(title: str, description: str, route: str, body: str, schema: list[dict] | None = None, active: str | None = None) -> str:
    canonical = f'<link rel="canonical" href="{html.escape(SITE_URL + route, quote=True)}"/>' if SITE_URL else ""
    schemas = [business_schema()] + (schema or [])
    if SITE_URL:
        schemas.insert(0, {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE_URL + "/"})
    jsonld = json.dumps(schemas, ensure_ascii=False).replace("</", "<\\/")
    og_image = f'<meta property="og:image" content="{SITE_URL}{MEDIA}marca-ma-telhado-magico.webp"/><meta property="og:url" content="{SITE_URL + route}"/>' if SITE_URL else ""
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="theme-color" content="#06152e"/><title>{html.escape(title)}</title><meta name="description" content="{html.escape(description, quote=True)}"/>{canonical}<meta property="og:type" content="website"/><meta property="og:locale" content="pt_BR"/><meta property="og:title" content="{html.escape(title, quote=True)}"/><meta property="og:description" content="{html.escape(description, quote=True)}"/>{og_image}<link rel="icon" href="/assets/favicon.png" type="image/png"/><link rel="preload" href="/assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin/><link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin/><link rel="stylesheet" href="/styles.css"/><script type="application/ld+json">{jsonld}</script><script src="/script.js" defer></script></head><body>{header(active or route)}<main id="main">{body}</main>{footer()}</body></html>'''


def compare(before: str, after: str, label: str, illustrative: bool = False) -> str:
    note = '<span class="compare-note">Demonstração ilustrativa</span>' if illustrative else '<span class="compare-note">Fotografias reais da empresa</span>'
    before_small = before.replace('.webp', '-900.webp')
    after_small = after.replace('.webp', '-900.webp')
    sizes = '(max-width: 980px) calc(100vw - 38px), 54vw'
    return f'''<div class="comparison" data-comparison style="--split:50%"><img class="comparison-before" src="{MEDIA}{before}" srcset="{MEDIA}{before_small} 900w, {MEDIA}{before} 1500w" sizes="{sizes}" width="1500" height="938" alt="Telhado antes da limpeza" fetchpriority="high"/><div class="comparison-after"><img src="{MEDIA}{after}" srcset="{MEDIA}{after_small} 900w, {MEDIA}{after} 1500w" sizes="{sizes}" width="1500" height="938" alt="Telhado após a limpeza" fetchpriority="high"/></div><span class="compare-label compare-label-before">Antes</span><span class="compare-label compare-label-after">Depois</span><span class="comparison-line" aria-hidden="true"><span><svg viewBox="0 0 40 24"><path d="m15 4-8 8 8 8m10-16 8 8-8 8"/></svg></span></span><input type="range" min="0" max="100" value="50" aria-label="Arraste ou use as setas para comparar o telhado antes e depois" />{note}</div>'''


def faq_markup(items: list[tuple[str, str]]) -> str:
    return "".join(f'<details class="faq-item"><summary>{html.escape(q)}<span aria-hidden="true">+</span></summary><p>{html.escape(a)}</p></details>' for q, a in items)


def faq_schema(items: list[tuple[str, str]]) -> dict:
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def breadcrumbs(items: list[tuple[str, str]]) -> str:
    links = [f'<a href="{href}">{html.escape(label)}</a>' for label, href in items[:-1]]
    links.append(f'<span aria-current="page">{html.escape(items[-1][0])}</span>')
    return '<nav class="breadcrumbs" aria-label="Trilha de navegação">' + '<span aria-hidden="true">/</span>'.join(links) + '</nav>'


def crumb_schema(items: list[tuple[str, str]]) -> dict | None:
    if not SITE_URL:
        return None
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": label, "item": SITE_URL + href} for i, (label, href) in enumerate(items, 1)]}


def home() -> str:
    services = "".join(f'''<a class="service-row" href="/{s['slug']}/"><span class="service-number">0{i}</span><span><strong>{s['name']}</strong><small>{s['short']}</small></span>{arrow()}</a>''' for i, s in enumerate(SERVICES, 1))
    return f'''<section class="hero" aria-labelledby="hero-title"><div class="hero-grid"><div class="hero-copy"><p class="hero-location">Limpeza de telhados · São Leopoldo — RS</p><h1 id="hero-title">Seu telhado.<br/><span>Uma nova</span><br/>aparência.</h1><p class="hero-description">Limpeza profissional de telhados a seco e com jato, fachadas, calçadas e superfícies externas em São Leopoldo – RS.</p><div class="hero-actions">{wa_button("Solicitar orçamento gratuito", service="limpeza de telhado a seco")}<a class="btn btn-outline" href="#transformacoes">Veja nossas transformações{arrow()}</a></div></div><div class="hero-visual"><div class="hero-angle" aria-hidden="true"></div>{compare('demonstracao-telhado-antes.webp','demonstracao-telhado-depois.webp','Demonstração ilustrativa',True)}</div></div><div class="hero-baseline"><span>O cuidado certo muda a primeira impressão.</span><a href="#diferenciais">Role para descobrir <span aria-hidden="true">↓</span></a></div></section>
<section class="benefits" id="diferenciais" aria-label="Diferenciais"><div class="section-shell benefits-grid"><div><span class="benefit-mark" aria-hidden="true">◇</span><strong>Limpeza a seco</strong></div><div><span class="benefit-mark" aria-hidden="true">⌁</span><strong>Serviços especializados</strong></div><div><span class="benefit-mark" aria-hidden="true">▣</span><strong>Resultados reais</strong></div><div><span class="benefit-mark" aria-hidden="true">↗</span><strong>Orçamento gratuito</strong></div><div><span class="benefit-mark" aria-hidden="true">◎</span><strong>São Leopoldo – RS</strong></div></div></section>
<section class="transform section-shell" id="transformacoes"><div class="section-head" data-reveal><div><span class="eyebrow">Trabalhos realizados</span><h2>Transformações<br/><em>reais.</em></h2></div><p>Fotografias enviadas pela M.A. Telhado Mágico mostram o mesmo imóvel antes e depois do serviço. Veja a mudança na aparência do telhado.</p></div><div class="real-gallery" data-reveal><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}transformacao-real-antes.webp" data-lightbox-alt="Telhado antes do serviço realizado pela M.A. Telhado Mágico"><img src="{MEDIA}transformacao-real-antes.webp" width="917" height="780" loading="lazy" alt="Residência com telhado escurecido antes do serviço da M.A. Telhado Mágico"/><span aria-hidden="true">Ampliar +</span></button><figcaption><span>01 / ANTES</span><strong>O ponto de partida</strong></figcaption></figure><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}transformacao-real-depois.webp" data-lightbox-alt="Telhado depois do serviço realizado pela M.A. Telhado Mágico"><img src="{MEDIA}transformacao-real-depois.webp" width="918" height="781" loading="lazy" alt="Mesma residência com telhado mais claro após o serviço da M.A. Telhado Mágico"/><span aria-hidden="true">Ampliar +</span></button><figcaption><span>02 / DEPOIS</span><strong>Uma nova aparência</strong></figcaption></figure></div><div class="section-end"><p>Registro real cedido pela empresa. As condições de cada imóvel são diferentes.</p><a class="text-link" href="/antes-e-depois/">Ver mais registros {arrow()}</a></div></section>
<section class="services-section" id="servicos"><div class="section-shell"><div class="section-head light" data-reveal><div><span class="eyebrow">O que fazemos</span><h2>Superfícies bem cuidadas<br/><em>transformam espaços.</em></h2></div><p>Da cobertura às áreas externas, conheça os serviços oferecidos e escolha por onde começar.</p></div><div class="services-ledger">{services}</div></div></section>
<section class="dry-feature"><div class="dry-image"><img src="{MEDIA}transformacao-real-depois.webp" width="918" height="781" loading="lazy" alt="Fotografia real de telhado após serviço da M.A. Telhado Mágico"/></div><div class="dry-copy" data-reveal><span class="eyebrow">Nosso serviço em destaque</span><h2>Limpeza de telhado <em>a seco.</em></h2><p>Renove a aparência do seu telhado sem utilizar água durante a aplicação do método.</p><p>Cada cobertura tem suas particularidades. Envie fotos do imóvel para conversar sobre o atendimento e receber um orçamento gratuito.</p><a class="text-link" href="/limpeza-de-telhado-a-seco/">Entenda a limpeza a seco {arrow()}</a>{wa_button("Pedir orçamento para limpeza a seco",service="limpeza de telhado a seco")}</div></section>
<section class="process section-shell"><div class="section-head" data-reveal><div><span class="eyebrow">Do primeiro contato ao serviço</span><h2>Simples de começar.</h2></div><p>Um caminho direto para explicar o que você precisa e solicitar seu orçamento.</p></div><ol class="process-list"><li><span>01</span><strong>Entre em contato</strong><p>Chame a M.A. Telhado Mágico pelo WhatsApp.</p></li><li><span>02</span><strong>Envie as informações</strong><p>Compartilhe fotos e detalhes sobre o imóvel.</p></li><li><span>03</span><strong>Solicite o orçamento</strong><p>Informe o serviço desejado. O orçamento é gratuito.</p></li><li><span>04</span><strong>Combine os detalhes</strong><p>Converse com a equipe sobre a realização do serviço.</p></li></ol></section>
<section class="recognition" aria-labelledby="recognition-title"><div class="recognition-inner section-shell"><div class="recognition-main"><div class="recognition-copy" data-reveal><span class="eyebrow">Reconhecimento e excelência</span><h2 id="recognition-title">A qualidade do nosso trabalho <em>virou reconhecimento.</em></h2><div class="recognition-rule" aria-hidden="true"></div><div class="award-details"><div class="award-seal" aria-label="Melhores do Ano 2026"><svg viewBox="0 0 140 140" aria-hidden="true"><circle cx="70" cy="70" r="65"/><g class="laurel-left" transform="translate(-12 0)"><path d="M55 114C30 100 22 75 35 39"/><ellipse cx="38" cy="41" rx="5" ry="12" transform="rotate(-28 38 41)"/><ellipse cx="32" cy="56" rx="5" ry="11" transform="rotate(-42 32 56)"/><ellipse cx="30" cy="71" rx="5" ry="11" transform="rotate(-58 30 71)"/><ellipse cx="35" cy="86" rx="5" ry="11" transform="rotate(-72 35 86)"/><ellipse cx="44" cy="100" rx="5" ry="11" transform="rotate(-52 44 100)"/><ellipse cx="54" cy="110" rx="5" ry="10" transform="rotate(-40 54 110)"/></g><g class="laurel-right" transform="translate(152 0) scale(-1 1)"><path d="M55 114C30 100 22 75 35 39"/><ellipse cx="38" cy="41" rx="5" ry="12" transform="rotate(-28 38 41)"/><ellipse cx="32" cy="56" rx="5" ry="11" transform="rotate(-42 32 56)"/><ellipse cx="30" cy="71" rx="5" ry="11" transform="rotate(-58 30 71)"/><ellipse cx="35" cy="86" rx="5" ry="11" transform="rotate(-72 35 86)"/><ellipse cx="44" cy="100" rx="5" ry="11" transform="rotate(-52 44 100)"/><ellipse cx="54" cy="110" rx="5" ry="10" transform="rotate(-40 54 110)"/></g></svg><span>Melhores<br/>do Ano<strong>2026</strong></span></div><div class="award-text"><strong>Melhores do Ano 2026</strong><p>A M.A. Telhado Mágico recebeu o certificado e o troféu Melhores do Ano 2026. Uma conquista que representa nossa dedicação, nosso compromisso e o cuidado com cada serviço realizado.</p></div></div>{wa_button("Solicite seu orçamento", css="btn btn-gold", service="limpeza de telhado")}</div><figure class="recognition-photo"><div class="recognition-photo-frame"><img src="{MEDIA}reconhecimento-melhores-2026.webp" width="960" height="1280" loading="lazy" alt="Representante da M.A. Telhado Mágico segurando o certificado e o troféu Melhores do Ano 2026"/></div><figcaption>Fotografia original da premiação · 2026</figcaption></figure></div><div class="recognition-proof"><span><i aria-hidden="true">✦</i> Certificado e troféu</span><span><i aria-hidden="true">✦</i> Reconhecimento em 2026</span><span><i aria-hidden="true">✦</i> Cuidado em cada serviço</span></div></div></section>
<section class="about-local section-shell"><div data-reveal><span class="eyebrow">Sobre a M.A. Telhado Mágico</span><h2>Um olhar atento para o que protege a sua casa.</h2><p>Somos uma empresa especializada em limpeza de telhados e superfícies externas, com atendimento em São Leopoldo e região, no Rio Grande do Sul.</p><a class="text-link" href="/sobre/">Saiba mais sobre nós {arrow()}</a></div><div class="local-panel" data-reveal><span>ONDE ATENDEMOS</span><strong>São<br/>Leopoldo<br/>e região.</strong><p>Rio Grande do Sul. Confirme com a equipe o atendimento no seu endereço.</p></div></section>
<section class="faq-section" id="perguntas"><div class="section-shell faq-grid"><div data-reveal><span class="eyebrow">Dúvidas frequentes</span><h2>Respostas<br/>sem rodeios.</h2><p>Informações diretas para ajudar você a escolher o próximo passo.</p></div><div class="faq-list" data-reveal>{faq_markup(FAQ)}</div></div></section>
<section class="closing"><div class="section-shell closing-inner" data-reveal><span class="eyebrow">Vamos conversar?</span><h2>Seu próximo passo<br/>começa por aqui.</h2><p>Conte o que seu telhado ou sua área externa precisa. O orçamento é gratuito.</p><div>{wa_button("Solicitar orçamento gratuito")}<a class="btn btn-outline" href="/contato/">Preencher pedido detalhado {arrow()}</a></div></div></section><dialog class="lightbox" id="image-lightbox" aria-label="Visualização ampliada"><button type="button" class="lightbox-close" aria-label="Fechar imagem">×</button><img alt=""/></dialog>'''


def service_page(s: dict) -> str:
    route = f"/{s['slug']}/"
    crumbs = [("Início", "/"), ("Serviços", "/#servicos"), (s["name"], route)]
    paragraphs = "".join(f"<p>{html.escape(p)}</p>" for p in s["body"])
    media = f'''<figure class="detail-media"><img src="{MEDIA}{s['media']}" loading="lazy" alt="{s['media_alt']}"/><figcaption>{s.get('media_note','Fotografia fornecida pela empresa.')}</figcaption></figure>''' if s.get("media") else '<div class="detail-graphic" aria-hidden="true"><span>MA.</span></div>'
    related = "".join(f'<a href="/{other["slug"]}/">{other["name"]}{arrow()}</a>' for other in SERVICES if other is not s)[:10000]
    content = f'''<section class="page-hero service-hero"><div class="section-shell">{breadcrumbs(crumbs)}<span class="eyebrow">Serviços · São Leopoldo — RS</span><h1>{html.escape(s['name'])}<span class="period">.</span></h1><p>{html.escape(s['intro'])}</p>{wa_button("Solicitar orçamento gratuito",service=s['name'])}</div></section><section class="detail-section section-shell"><div class="detail-copy"><span class="eyebrow">Sobre este serviço</span><h2>O cuidado começa com a conversa certa.</h2>{paragraphs}<p>Atendemos São Leopoldo e região, no RS. Confirme a disponibilidade para o seu endereço.</p>{wa_button("Conversar sobre este serviço",service=s['name'])}</div>{media}</section><section class="detail-faq"><div class="section-shell"><span class="eyebrow">Perguntas frequentes</span><h2>O que você precisa saber.</h2><div class="faq-list">{faq_markup(s['questions'])}</div></div></section><section class="related section-shell"><span class="eyebrow">Explore outros serviços</span><h2>Mais formas de cuidar.</h2><div class="related-grid">{related}</div></section>'''
    schemas = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["short"], "provider": {"@type": "LocalBusiness", "name": BRAND, "telephone": f"+{PHONE}"}, "areaServed": {"@type": "City", "name": "São Leopoldo"}}, faq_schema(s["questions"])]
    crumb = crumb_schema(crumbs)
    if crumb:
        schemas.append(crumb)
    return page(f'{s["name"]} em São Leopoldo | {BRAND}', f'{s["intro"]} Solicite um orçamento gratuito pelo WhatsApp.', route, content, schemas)


def generic_page(route: str, title: str, desc: str, body: str, schema: list[dict] | None = None) -> str:
    return page(title, desc, route, body, schema)


def build() -> None:
    routes: dict[str, str] = {}
    routes["/"] = page(f"Limpeza de telhados em São Leopoldo | {BRAND}", "Limpeza de telhado a seco e com jato, fachadas, calçadas, muros e pintura mecanizada em São Leopoldo – RS. Veja registros reais e solicite orçamento gratuito.", "/", home(), [faq_schema(FAQ)], "/")
    for s in SERVICES:
        routes[f"/{s['slug']}/"] = service_page(s)

    crumbs = [("Início", "/"), ("Antes e Depois", "/antes-e-depois/")]
    before_after = f'''<section class="page-hero"><div class="section-shell">{breadcrumbs(crumbs)}<span class="eyebrow">Resultados documentados</span><h1>Transformações reais<span class="period">.</span></h1><p>Fotografias cedidas pela empresa mostram a mesma residência antes e depois do serviço. Compare os registros sem confundi-los com a demonstração ilustrativa da página inicial.</p></div></section><section class="section-shell detail-real"><div class="real-gallery"><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}transformacao-real-antes.webp" data-lightbox-alt="Registro real do telhado antes do serviço"><img src="{MEDIA}transformacao-real-antes.webp" width="917" height="780" alt="Telhado escurecido antes do serviço realizado pela M.A. Telhado Mágico"/><span>Ampliar +</span></button><figcaption>ANTES · Registro real</figcaption></figure><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}transformacao-real-depois.webp" data-lightbox-alt="Registro real do telhado após o serviço"><img src="{MEDIA}transformacao-real-depois.webp" width="918" height="781" alt="Mesmo telhado mais claro após o serviço realizado pela M.A. Telhado Mágico"/><span>Ampliar +</span></button><figcaption>DEPOIS · Registro real</figcaption></figure></div><h2>Acompanhamento enviado pela empresa</h2><p>Os registros abaixo foram identificados pela empresa como feitos após a aplicação e após a primeira chuva. As legendas originais permanecem nas imagens.</p><div class="followup-gallery"><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}acompanhamento-apos-aplicacao.webp" data-lightbox-alt="Registro enviado pela empresa após a aplicação"><img src="{MEDIA}acompanhamento-apos-aplicacao.webp" width="1200" height="1600" loading="lazy" alt="Residência fotografada após a aplicação, conforme legenda fornecida pela empresa"/><span>Ampliar +</span></button><figcaption>Após a aplicação · Registro fornecido</figcaption></figure><figure><button type="button" class="photo-open" data-lightbox="{MEDIA}acompanhamento-apos-chuva.webp" data-lightbox-alt="Registro enviado pela empresa após a primeira chuva"><img src="{MEDIA}acompanhamento-apos-chuva.webp" width="720" height="1600" loading="lazy" alt="Residência fotografada após a primeira chuva, conforme legenda fornecida pela empresa"/><span>Ampliar +</span></button><figcaption>Após a primeira chuva · Registro fornecido</figcaption></figure></div><p class="fine-print">As imagens mostram registros específicos, não uma promessa de resultado idêntico em todos os imóveis.</p></section><section class="closing compact"><div class="section-shell"><h2>Quer conversar sobre o seu telhado?</h2>{wa_button("Solicitar orçamento gratuito",service="limpeza de telhado")}</div></section><dialog class="lightbox" id="image-lightbox" aria-label="Visualização ampliada"><button type="button" class="lightbox-close" aria-label="Fechar imagem">×</button><img alt=""/></dialog>'''
    routes["/antes-e-depois/"] = generic_page("/antes-e-depois/", f"Antes e depois de limpeza de telhado | {BRAND}", "Veja fotografias reais de um serviço de telhado realizado pela M.A. Telhado Mágico e registros de acompanhamento enviados pela empresa.", before_after, [crumb_schema(crumbs)] if SITE_URL else [])

    crumbs = [("Início", "/"), ("Sobre Nós", "/sobre/")]
    about = f'''<section class="page-hero"><div class="section-shell">{breadcrumbs(crumbs)}<span class="eyebrow">A empresa</span><h1>O cuidado que transforma a primeira impressão<span class="period">.</span></h1><p>A M.A. Telhado Mágico é especializada em limpeza de telhados e superfícies externas, com atendimento em São Leopoldo e região, no RS.</p></div></section><section class="detail-section section-shell"><div class="detail-copy"><span class="eyebrow">Nossa atuação</span><h2>Do telhado às áreas externas.</h2><p>A empresa oferece limpeza de telhados a seco e com jato, limpeza de calçadas, fachadas, muros e paredes, além de pintura mecanizada. O método a seco, sem uso de água durante sua aplicação, é o principal serviço destacado pela marca.</p><p>O primeiro contato pode ser feito pelo WhatsApp, com fotos e informações do imóvel. O orçamento é gratuito.</p>{wa_button("Falar com a empresa")}</div><figure class="detail-media"><img src="{MEDIA}reconhecimento-melhores-2026.webp" width="960" height="1280" loading="lazy" alt="Representante da M.A. Telhado Mágico com certificado e troféu Melhores do Ano 2026"/><figcaption>Fomos o Melhor do Ano em 2026. Registro com certificado e troféu.</figcaption></figure></section><section class="local-about"><div class="section-shell"><span class="eyebrow">Onde encontrar a empresa</span><h2>São Leopoldo<br/>e região.</h2><p>{ADDRESS}</p><p>Para confirmar o atendimento no seu endereço, entre em contato com a equipe.</p><a href="tel:+{PHONE}">{PHONE_DISPLAY}</a></div></section>'''
    routes["/sobre/"] = generic_page("/sobre/", f"Sobre a M.A. Telhado Mágico | São Leopoldo – RS", "Conheça a M.A. Telhado Mágico, empresa de limpeza de telhados e superfícies externas em São Leopoldo – RS.", about, [crumb_schema(crumbs)] if SITE_URL else [])

    crumbs = [("Início", "/"), ("Contato", "/contato/")]
    options = "".join(f'<option value="{html.escape(s["name"], quote=True)}">{html.escape(s["name"])}</option>' for s in SERVICES)
    contact = f'''<section class="page-hero"><div class="section-shell">{breadcrumbs(crumbs)}<span class="eyebrow">Orçamento gratuito</span><h1>Conte o que seu imóvel precisa<span class="period">.</span></h1><p>Preencha os dados para abrir uma mensagem pronta no WhatsApp da M.A. Telhado Mágico. Nenhuma informação é armazenada neste site.</p></div></section><section class="contact-layout section-shell"><div class="contact-info"><span class="eyebrow">Contato direto</span><h2>Uma conversa é o primeiro passo.</h2><p>Atendemos São Leopoldo e região, no RS. Envie fotos e informações do local para explicar o serviço desejado.</p><a class="contact-phone" href="tel:+{PHONE}">{PHONE_DISPLAY}</a><p>{ADDRESS}</p>{wa_button("Abrir WhatsApp")}</div><form class="quote-form" id="quote-form" novalidate><h2>Solicitar orçamento</h2><p>Campos marcados com * são obrigatórios.</p><div class="form-field"><label for="quote-name">Nome *</label><input id="quote-name" name="name" autocomplete="name" required minlength="2" maxlength="80" /></div><div class="form-field"><label for="quote-phone">Telefone *</label><input id="quote-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required minlength="10" maxlength="25" /></div><div class="form-field"><label for="quote-city">Cidade *</label><input id="quote-city" name="city" autocomplete="address-level2" required maxlength="80" value="São Leopoldo" /></div><div class="form-field"><label for="quote-service">Serviço desejado *</label><select id="quote-service" name="service" required><option value="">Selecione um serviço</option>{options}</select></div><div class="form-field"><label for="quote-details">Informações adicionais</label><textarea id="quote-details" name="details" rows="4" maxlength="1200" placeholder="Conte um pouco sobre a área ou o telhado"></textarea></div><p class="form-privacy">Ao enviar, você será direcionado ao WhatsApp e poderá revisar a mensagem antes de compartilhar. Leia nossa <a href="/politica-de-privacidade/">política de privacidade</a>.</p><button class="btn btn-yellow" type="submit">Abrir mensagem no WhatsApp {arrow()}</button><p id="form-status" class="form-status" role="status" aria-live="polite"></p></form></section>'''
    routes["/contato/"] = generic_page("/contato/", f"Contato e orçamento gratuito | {BRAND}", "Peça um orçamento gratuito para limpeza de telhado e superfícies externas em São Leopoldo. Fale com a M.A. Telhado Mágico pelo WhatsApp.", contact, [crumb_schema(crumbs)] if SITE_URL else [])

    crumbs = [("Início", "/"), ("Política de privacidade", "/politica-de-privacidade/")]
    privacy = f'''<section class="page-hero"><div class="section-shell">{breadcrumbs(crumbs)}<h1>Política de privacidade<span class="period">.</span></h1><p>Como os dados são usados neste site institucional.</p></div></section><article class="legal section-shell"><h2>Contato e formulário</h2><p>O formulário de orçamento funciona no navegador: os dados digitados são usados para montar uma mensagem e abrir o WhatsApp da M.A. Telhado Mágico. O site não envia esses dados a um servidor próprio nem os armazena em banco de dados.</p><p>Ao optar por enviar a mensagem, o tratamento dentro do WhatsApp também segue as condições e a política de privacidade da plataforma. A empresa utiliza as informações recebidas para responder ao pedido de orçamento e tratar do serviço solicitado.</p><h2>Dados informados</h2><p>O formulário solicita nome, telefone, cidade, serviço desejado e informações adicionais opcionais. Evite incluir dados sensíveis ou informações que não sejam necessárias para o atendimento.</p><h2>Cookies e medição</h2><p>Esta versão do site não instala ferramentas de publicidade, analytics ou cookies não essenciais. Se esses recursos forem ativados futuramente, esta política e os controles de privacidade deverão ser revistos antes da ativação.</p><h2>Seus direitos e contato</h2><p>Para pedir informações, correção ou exclusão dos dados compartilhados diretamente com a empresa, entre em contato pelo telefone/WhatsApp <a href="tel:+{PHONE}">{PHONE_DISPLAY}</a>. O atendimento informado é em São Leopoldo e região, no RS.</p><h2>Atualizações</h2><p>Esta política descreve o funcionamento da versão atual do site e deve ser atualizada quando a operação de dados mudar.</p></article>'''
    routes["/politica-de-privacidade/"] = generic_page("/politica-de-privacidade/", f"Política de privacidade | {BRAND}", "Veja como o site da M.A. Telhado Mágico trata as informações enviadas para solicitar orçamento pelo WhatsApp.", privacy, [crumb_schema(crumbs)] if SITE_URL else [])

    for route, content in routes.items():
        target = ROOT / route.lstrip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print(route, "->", target.relative_to(ROOT))

    not_found = '<section class="page-hero not-found"><div class="section-shell"><span class="eyebrow">Erro 404</span><h1>Esta página saiu do caminho<span class="period">.</span></h1><p>Volte ao início ou fale com a M.A. Telhado Mágico.</p><a class="btn btn-yellow" href="/">Ir para o início' + arrow() + '</a></div></section>'
    (ROOT / "404.html").write_text(page(f"Página não encontrada | {BRAND}", "A página solicitada não foi encontrada.", "/404.html", not_found), encoding="utf-8")

    robots = "User-agent: *\nAllow: /\n"
    if SITE_URL:
        robots += f"Sitemap: {SITE_URL}/sitemap.xml\n"
        urls = "".join(f"<url><loc>{html.escape(SITE_URL + route)}</loc></url>" for route in routes)
        sitemap = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + '</urlset>'
        (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    elif (ROOT / "sitemap.xml").exists():
        (ROOT / "sitemap.xml").unlink()
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    # O diretório publicado contém apenas os arquivos necessários ao site.
    output = ROOT / "dist"
    if output.exists() and output.resolve().parent != ROOT.resolve():
        raise RuntimeError("O destino de publicação não está dentro do projeto")
    output.mkdir(exist_ok=True)
    for route in routes:
        source = ROOT / route.lstrip("/") / "index.html"
        target = output / route.lstrip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    for name in ("404.html", "robots.txt", "styles.css", "script.js", "_headers", "googleb170bdad2fa9668d.html", "google6b9cce978c6b5b90.html"):
        shutil.copy2(ROOT / name, output / name)
    if SITE_URL:
        shutil.copy2(ROOT / "sitemap.xml", output / "sitemap.xml")
    elif (output / "sitemap.xml").exists():
        (output / "sitemap.xml").unlink()
    shutil.copytree(ROOT / "assets" / "media", output / "assets" / "media", dirs_exist_ok=True)
    (output / "assets" / "fonts").mkdir(exist_ok=True)
    for font in ("manrope-latin.woff2", "sora-latin.woff2"):
        shutil.copy2(ROOT / "assets" / "fonts" / font, output / "assets" / "fonts" / font)
    shutil.copy2(ROOT / "assets" / "favicon.png", output / "assets" / "favicon.png")


if __name__ == "__main__":
    build()
