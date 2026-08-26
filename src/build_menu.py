# -*- coding: utf-8 -*-
import html as H

import os
HERE = os.path.dirname(os.path.abspath(__file__))
logo = open(os.path.join(HERE,'logo.b64')).read().strip()

def esc(s): return H.escape(s, quote=True)

# ---- data -------------------------------------------------------------
# item = (name, desc, price)  price is a display string already formatted
sections = [
 dict(id="crudi", label="I Crudi",
      note="Battute e carpacci, tagliati al momento",
      cols=2, flame=False, items=[
        ("Tartare di Scottona","","18"),
        ("Tartare di Cavallo","","18"),
        ("Carpaccio di Scottona","","15"),
        ("Carpaccio di Cavallo","","15"),
        ("Carpaccio di Angus Affumicato","","18"),
      ]),
 dict(id="antipasti", label="Taglieri & Antipasti", note="", cols=1, flame=False, items=[
        ("Tagliere di Salumi e Formaggi","Selezione della macelleria","25"),
        ("Piatto Capocollo e Burratina","","15"),
        ("Piatto di Porchetta","Fonduta cacio e pepe","15"),
        ("Mortadella Santo e Provolone di Recco","","10"),
        ("Mortadella Arrosto e Caciocavallo Fuso","","12"),
        ("’Ntrame di Cavallo al Sugo","","12"),
        ("Pezzetti di Cavallo","","13"),
      ]),
 dict(id="polpette", label="Le Polpette", note="", cols=1, flame=False, items=[
        ("Polpette di Carne","","8"),
        ("Polpette di Melanzane","","6"),
        ("Polpette di Asino","","10"),
        ("Polpette di Agnello","","12"),
        ("Polpette Pulled","Cheddar, salsa bbq","12"),
      ]),
 dict(id="sfizi", label="Fritti & Sfizi", note="", cols=2, flame=False, items=[
        ("Patatine Fritte","","4"),
        ("Panzerotti di Patate","","6"),
      ]),
 dict(id="brace", label="La Brace", note="Le nostre carni alla griglia, dal bancone alla brace", cols=1, flame=True, items=[
        ("Costata di Scottona","","al kg"),
        ("Costata di Cavallo","","al kg"),
        ("Costata di Maiale","","12&nbsp;<small>/ pz</small>"),
        ("Costine BBQ","","20&nbsp;<small>/ pz</small>"),
        ("Fettina di Scottona","","15&nbsp;<small>/ pz</small>"),
        ("Fettina di Cavallo","","15&nbsp;<small>/ pz</small>"),
        ("Tagliata di Scottona","Rucola, grana a scaglie, olio extravergine","18"),
        ("Tagliata di Cavallo","Rucola, grana a scaglie, olio extravergine","18"),
        ("Tagliata di Pollo","Rucola, grana a scaglie, olio extravergine","15"),
        ("Brisket di Scottona","In piatto, con patate al forno","18"),
        ("Salsiccia","","10&nbsp;<small>/ pz</small>"),
        ("Bombette Miste","","15"),
        ("Involtini di Agnello","","12"),
        ("Arrosticini di Diaframma di Scottona","","12"),
        ("Arrosticini di Asino","","12"),
        ("Arrosticini di Agnello","","12"),
        ("Hamburger di Scottona","","10"),
        ("Hamburger di Cavallo","","10"),
        ("Hamburger di Maiale","","8"),
        ("Straccetti di Maiale BBQ","Salsa cheddar","13"),
        ("Straccetti di Cavallo Cacio e Pepe","","13"),
      ]),
 dict(id="panini", label="I Panini", note="Buns e ciabattine, pane artigianale", cols=1, flame=False, items=[
        ("Buns Hamburger di Scottona","Hamburger di scottona 200 g, caciocavallo, pomodoro confit, cetriolo, zucchine, salsa bbq white","14"),
        ("Buns Hamburger di Cavallo","Hamburger di cavallo 200 g, caciocavallo, cipolla caramellata, pomodoro confit, cetriolo, salsa bbq","14"),
        ("Buns con Brisket","Brisket di scottona, cheddar, insalata coleslaw, patate al forno, salsa bbq whisky","16"),
        ("Buns con Pulled Pork","Pulled pork, cheddar, insalata coleslaw, salsa bbq","16"),
        ("Buns Hamburger di Maialino","Hamburger di maiale 180 g, formaggio, lattuga, pomodoro, patatine, ketchup, maionese","10"),
        ("Buns Hamburger di Pollo","Hamburger di pollo 180 g, cheddar, lattuga, pomodoro, salsa yogurt alle erbe","10"),
        ("Ciabattina Porchetta","Porchetta artigianale, caciocavallo, cipolla caramellata, pomodoro confit, patate al forno","12"),
        ("Ciabattina Bombette","Bombette miste, caciocavallo, insalata, pomodoro confit","12"),
        ("Ciabattina Capocollo di Maiale","Fettina di capocollo, formaggio, insalata, pomodoro, patatine, ketchup, maionese","9"),
        ("Ciabattina Fettina di Scottona","Fettina di scottona, formaggio, lattuga, pomodoro, patatine, ketchup, maionese","9"),
        ("Ciabattina Fettina di Cavallo","Fettina di cavallo, formaggio, lattuga, pomodoro, patatine, ketchup, maionese","9"),
        ("Ciabattina Salsiccia Dolce","Salsiccia dolce, formaggio, insalata, pomodoro, patatine, ketchup, maionese","9"),
        ("Ciabattina Salsiccia Piccante","Salsiccia piccante, formaggio, insalata, pomodoro, patatine, ketchup, maionese","9"),
        ("Ciabattina Pezzetti al Sugo","","7"),
      ]),
 dict(id="contorni", label="Contorni di Verdure", note="", cols=2, flame=False, items=[
        ("Insalata Verde","","4"),
        ("Insalata Mista","","4"),
        ("Patate al Forno","","6"),
        ("Verdure Grigliate","","8"),
      ]),
 dict(id="dolci", label="Dolci", note="", cols=2, flame=False, items=[
        ("Tiramisù","","6"),
        ("Delizia al Limone","","6"),
        ("Soufflé al Cioccolato","","6"),
        ("Sorbetto al Limone","","4"),
      ]),
 dict(id="birre", label="Birre", note="", cols=2, flame=False, items=[
        ("Solare — Ambrata","33cl / 75cl","6&nbsp;<small>/ 12</small>"),
        ("Zefira — Bionda","33cl / 75cl","6&nbsp;<small>/ 12</small>"),
        ("Messina Cristalli di Sale","","5"),
        ("Ichnusa","","4"),
        ("Ichnusa Non Filtrata","","4"),
        ("Peroni","","3"),
        ("Beck’s","","3"),
        ("Heineken","","3"),
      ]),
 dict(id="bevande", label="Bevande", note="", cols=2, flame=False, items=[
        ("Acqua Naturale","50cl / 1L","1,50&nbsp;<small>/ 2,50</small>"),
        ("Acqua Frizzante","50cl / 1L","1,50&nbsp;<small>/ 2,50</small>"),
        ("Coca Cola","","3"),
        ("Coca Cola Zero","","3"),
        ("Fanta","","3"),
        ("Estathè Limone","","3"),
        ("Estathè Pesca","","3"),
      ]),
]

def render_item(name, desc, price, flame):
    fl = ' <span class="flame">&#9650;</span>' if flame else ''
    d = f'<p class="desc">{esc(desc)}</p>' if desc else ''
    pr = price  # price may contain markup (small)
    cls = "price" if price[:1].isdigit() else "price price--txt"
    return (f'<div class="item"><div class="item-top">'
            f'<span class="name">{esc(name)}{fl}</span>'
            f'<span class="dots"></span>'
            f'<span class="{cls}">{pr}</span></div>{d}</div>')

def render_section(s):
    head = f'<span class="eyebrow">{esc(s["label"])}<span class="fleur">&#9670;</span></span>'
    note = f'<p class="sec-note">{esc(s["note"])}</p>' if s["note"] else ''
    items = ''.join(render_item(n,d,p,s["flame"]) for (n,d,p) in s["items"])
    wrap_open = '<div class="grid">' if s["cols"]==2 else '<div class="list">'
    return (f'<section id="{s["id"]}"><div class="sec-head">{head}{note}</div>'
            f'{wrap_open}{items}</div></section>')

nav_links = [f'<a href="#{s["id"]}">{esc(s["label"])}</a>' for s in sections]
nav_links.append('<a href="#recensioni">Recensioni</a>')
nav = ' <span class="nav-sep">&#9670;</span> '.join(nav_links)

featured = (
 '<section id="grillday"><div class="featured">'
 '<p class="feat-kicker">La proposta della casa</p>'
 '<h2 class="feat-title">Menù Grill Day</h2>'
 '<p class="feat-desc">Menù singolo, a persona &middot; misto di carne alla brace, '
 'contorni di verdure grigliate e patate al forno</p>'
 '<p class="feat-price">25</p>'
 '</div></section>'
)

sections_html = ''.join(render_section(s) for s in sections[:7]) + featured + ''.join(render_section(s) for s in sections[7:])

tpl = open(os.path.join(HERE,'frame.html')).read()
out = tpl.replace('__LOGO__', logo).replace('__NAV__', nav).replace('__SECTIONS__', sections_html)
open(os.path.join(HERE,'..','index.html'),'w').write(out)
print("built", len(out), "chars; sections:", len(sections)+1)
