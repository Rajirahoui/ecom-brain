"""Calinuage v2 : genere toutes les pages du site avec un habillage commun pense mobile d'abord.

En-tete : menu deroulant (mega-menu sur ordinateur, tiroir sur mobile), recherche, panier.
Pied : colonnes sur ordinateur, accordeons sur mobile.
Sources : AccueilV2 et FicheV2 (corps ecrits a la main, dans sources/), les autres corps dans gen_pages.py.
Sortie : project/*.dc.html + project/canvas.json.
"""
import json
import re
from pathlib import Path

import gen_pages as g
import pages_extra as E

ICI = Path(__file__).parent


def bord_nuage(fill, w=1440, step=60, h=34):
    d = f"M0 {h} V18 "
    x = 0
    while x < w:
        d += f"Q{x + step / 2} 0 {x + step} 18 "
        x += step
    d += f"V{h}Z"
    return f'<svg class="cloud-edge" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" fill="{fill}"></path></svg>'

P = ICI
SRC = ICI / "sources"
IMG = g.IMG

# ------------------------------------------------------------------ styles
CSS = """<style>
body{margin:0}
a{color:inherit;text-decoration:none}
@view-transition{navigation:auto}
.cn{font-family:'Nunito',system-ui,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased;position:relative;overflow-x:hidden}
.serif{font-family:'Fraunces',Georgia,serif;font-variation-settings:'SOFT' 100;letter-spacing:-.01em}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px;box-sizing:border-box}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.pdp{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:56px;align-items:start}
.thumbs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.side{display:grid;grid-template-columns:260px minmax(0,1fr);gap:48px;align-items:start}
.cartg{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:40px;align-items:start}
.h1{font-size:64px;line-height:1.05;margin:0}
.h1s{font-size:50px}
.h2{font-size:42px;line-height:1.1;margin:0}
.kick{margin:0 0 8px;font-weight:800;font-size:14px;letter-spacing:.08em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;border-radius:999px;font-weight:800;font-size:16px;box-sizing:border-box;border:0;cursor:pointer;font-family:inherit;transition:transform .2s ease,box-shadow .2s ease;text-align:center}
.btn:hover{transform:translateY(-2px);box-shadow:0 12px 26px rgba(39,52,68,.16)}
.btn:active{transform:scale(.97)}
.card{border-radius:28px;overflow:hidden}
.lift{transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s ease}
.lift:hover{transform:translateY(-6px);box-shadow:0 22px 44px rgba(61,106,142,.16)}
.photo{width:100%;height:100%;object-fit:cover;display:block}
.stage{view-transition-name:doudou-photo}
.castelet{width:480px;max-width:100%;background:#ffffff;border-radius:240px 240px 30px 30px;padding:14px 14px 0;box-shadow:0 34px 80px rgba(61,106,142,.22);box-sizing:border-box}
.cast-scene{position:relative;aspect-ratio:1 / 1.02;border-radius:226px 226px 0 0;overflow:hidden;background:#CFE3F2}
.cast-cur{position:absolute;top:0;bottom:0;width:52%;z-index:2;background:repeating-linear-gradient(90deg,#3D6A8E 0 18px,#4F7CA1 18px 30px,#36607F 30px 40px);box-shadow:inset 0 -24px 30px rgba(0,0,0,.14)}
.cast-cur.l{left:0;border-bottom-right-radius:70% 40%;animation:castL 1.5s cubic-bezier(.6,0,.2,1) .5s forwards}
.cast-cur.r{right:0;border-bottom-left-radius:70% 40%;animation:castR 1.5s cubic-bezier(.6,0,.2,1) .5s forwards}
@keyframes castL{to{transform:translateX(-84%)}}
@keyframes castR{to{transform:translateX(84%)}}
.cast-val{position:absolute;top:0;left:0;width:100%;height:56px;z-index:3;display:block}
.cast-board{position:relative;height:58px;margin:0 -14px;border-radius:0 0 30px 30px;background:#EAF3FA}
.cast-board::after{content:"";position:absolute;left:22px;right:22px;top:14px;bottom:14px;border:2px dashed rgba(61,106,142,.3);border-radius:14px}
.cloud-edge{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:34px;display:block;z-index:1}
.trait{font-size:14px;line-height:1.4;font-style:italic;opacity:.8}
.chip{min-height:44px;padding:0 18px;border-radius:999px;border:2px solid #E3DDD2;background:#ffffff;font-family:inherit;font-weight:800;font-size:15px;color:#273444;cursor:pointer;transition:background .2s ease,border-color .2s ease,color .2s ease;display:inline-flex;align-items:center;white-space:nowrap}
.chip[aria-pressed="true"]{background:#273444;border-color:#273444;color:#ffffff}
.chiprow{display:flex;gap:10px;flex-wrap:wrap}
.prose{max-width:720px;margin:0 auto}
.prose h2{font-family:'Fraunces',Georgia,serif;font-variation-settings:'SOFT' 100;font-weight:600;font-size:30px;line-height:1.2;margin:44px 0 12px}
.prose p,.prose li{font-size:18px;line-height:1.75}
.field{display:flex;flex-direction:column;gap:6px;font-weight:800;font-size:15px}
.field input,.field textarea,.field select{font-family:inherit;font-size:16px;padding:14px 16px;border-radius:16px;border:2px solid #E3DDD2;background:#ffffff;color:#273444}
.opt{transition:border-color .2s ease,background .2s ease}
.acc-body{display:grid;transition:grid-template-rows .35s ease}
@keyframes drift{0%{transform:translateX(-30px)}50%{transform:translateX(30px)}100%{transform:translateX(-30px)}}
@keyframes twinkle{0%,100%{opacity:.25;transform:scale(.75)}50%{opacity:1;transform:scale(1)}}
@keyframes breathe{0%,100%{transform:scale(1)}50%{transform:scale(1.035)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes rise{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes fadein{from{opacity:0}to{opacity:1}}
@keyframes fly{0%{opacity:1;transform:translate(0,0) scale(1)}70%{opacity:1;transform:translate(34vw,-66vh) scale(.5)}100%{opacity:0;transform:translate(36vw,-70vh) scale(.2)}}
@keyframes bump{0%,100%{transform:scale(1)}40%{transform:scale(1.35)}70%{transform:scale(.9)}}
@keyframes slidein{from{transform:translateX(100%)}to{transform:none}}
@keyframes slideL{from{transform:translateX(-100%)}to{transform:none}}
@keyframes slideup{from{transform:translateY(100%)}to{transform:none}}
@keyframes megain{from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}}
@keyframes toast{0%{opacity:0;transform:translate(-50%,20px)}12%,85%{opacity:1;transform:translate(-50%,0)}100%{opacity:0;transform:translate(-50%,10px)}}
.cloud{animation:drift 24s ease-in-out infinite}
.star{animation:twinkle 3.4s ease-in-out infinite}
.star.d1{animation-delay:-1.2s}
.breathe{animation:breathe 9s ease-in-out infinite}
.floaty{animation:float 6s ease-in-out infinite}
.fade{animation:fadein .45s ease both}
.reveal{animation:rise .9s cubic-bezier(.2,.8,.2,1) both}
@supports (animation-timeline: view()){.reveal{animation:rise linear both;animation-timeline:view();animation-range:entry 0% cover 22%}}
.flyer{position:fixed;left:40%;bottom:24%;z-index:60;animation:fly .9s cubic-bezier(.5,0,.3,1) forwards;pointer-events:none}
.bump{animation:bump .6s ease .75s}
.drawer{animation:slidein .45s cubic-bezier(.2,.8,.2,1) .7s both}
.veil{animation:fadein .4s ease .7s both}
.toast{position:fixed;left:50%;bottom:28px;z-index:95;background:#273444;color:#ffffff;font-weight:800;font-size:15px;padding:14px 20px;border-radius:999px;box-shadow:0 14px 30px rgba(39,52,68,.25);animation:toast 2.4s ease both;white-space:nowrap}
.hdr-in{display:flex;align-items:center;justify-content:space-between;height:78px;gap:12px}
.navd{display:flex;gap:26px;align-items:center;font-weight:700;font-size:15px}
.navd button{background:none;border:0;font:inherit;font-weight:700;color:#273444;cursor:pointer;display:inline-flex;gap:6px;align-items:center;padding:8px 0}
.navl{display:flex;gap:26px;align-items:center;list-style:none;margin:0;padding:0}
.navdd{display:flex;align-items:center;gap:2px}
.navchev{background:none;border:0;color:#273444;cursor:pointer;width:28px;height:36px;display:flex;align-items:center;justify-content:center;padding:0}
.navchev[aria-expanded="true"] svg{transform:rotate(180deg)}
.navchev svg{transition:transform .25s ease}
.mega{display:none;position:absolute;left:0;right:0;top:100%;background:#FBF8F2;border-bottom:1px solid #E3DDD2;box-shadow:0 30px 60px rgba(39,52,68,.12)}
.mega.on{display:block;animation:megain .25s ease both}
.megag{display:grid;grid-template-columns:repeat(3,minmax(0,1fr)) minmax(0,1.3fr);gap:32px;padding-top:30px;padding-bottom:34px;align-items:start}
.mtitle{margin:0 0 10px;font-weight:800;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#3D6A8E}
.mlist{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px}
.mlist a{display:block;padding:6px 0;font-weight:700}
.mlist a:hover{color:#3D6A8E}
.mul,.msubl{list-style:none;margin:0;padding:0}
.msubl{display:none;background:#ffffff}
.msubl.on{display:block}
.spanel{position:absolute;left:0;right:0;top:100%;background:#FBF8F2;border-bottom:1px solid #E3DDD2;box-shadow:0 30px 60px rgba(39,52,68,.12);animation:megain .25s ease both}
.mveil{display:none;position:fixed;inset:0;background:rgba(39,52,68,.4);z-index:85}
.mveil.on{display:block;animation:fadein .3s ease both}
.mdrawer{display:none;position:fixed;top:0;left:0;bottom:0;width:86vw;max-width:380px;background:#FBF8F2;z-index:90;flex-direction:column;overflow-y:auto}
.mdrawer.on{display:flex;animation:slideL .35s cubic-bezier(.2,.8,.2,1) both}
.mdrawer>*,.sheet>*{flex-shrink:0}
.mlink{display:flex;justify-content:space-between;align-items:center;min-height:56px;padding:0 22px;border-bottom:1px solid #E3DDD2;font-weight:800;font-size:18px;background:none;border-left:0;border-right:0;border-top:0;width:100%;font-family:inherit;color:#273444;cursor:pointer;text-align:left;box-sizing:border-box}
.msub{display:flex;align-items:center;min-height:48px;padding:0 22px 0 38px;font-weight:700;font-size:16px;border-bottom:1px solid #EFEAE1}
.burger{display:none !important}
.bar-m{display:none}
.fcols{display:grid;grid-template-columns:1.3fr repeat(3,minmax(0,1fr));gap:32px}
.fcol-h{background:none;border:0;color:#ffffff;font:inherit;font-weight:800;padding:0;text-align:left;cursor:default;display:flex;justify-content:space-between;width:100%;margin-bottom:12px}
.fcol-sign{display:none}
.fcol-body{display:flex;flex-direction:column;gap:4px;font-size:15px}
.mfilter{display:none}
.sortbtn{display:inline-flex;align-items:center;gap:10px;min-height:46px;padding:0 16px 0 20px;border-radius:999px;border:2px solid #E3DDD2;background:#ffffff;font-family:inherit;font-size:15px;color:#273444;cursor:pointer;transition:border-color .2s ease,box-shadow .2s ease}
.sortbtn:hover,.sortbtn[aria-expanded="true"]{border-color:#3D6A8E}
.sortbtn:focus{outline:none}
.sortbtn:focus-visible{box-shadow:0 0 0 4px #CFE3F2}
.sortbtn svg{transition:transform .25s ease}
.sortbtn[aria-expanded="true"] svg{transform:rotate(180deg)}
.sortpop{position:absolute;right:0;top:calc(100% + 8px);min-width:250px;background:#ffffff;border:1px solid #E3DDD2;border-radius:20px;box-shadow:0 20px 44px rgba(39,52,68,.14);padding:8px;z-index:20;animation:megain .2s ease both}
.sortopt{display:flex;justify-content:space-between;align-items:center;gap:12px;width:100%;min-height:46px;padding:0 14px;border:0;border-radius:14px;background:transparent;font-family:inherit;font-size:15px;font-weight:700;color:#273444;cursor:pointer;text-align:left}
.sortopt:hover{background:#EAF3FA}
.sortopt[aria-selected="true"]{color:#3D6A8E;background:#F4F8FC}
.sheet{position:fixed;left:0;right:0;bottom:0;max-height:86vh;overflow-y:auto;background:#FBF8F2;z-index:90;border-radius:28px 28px 0 0;animation:slideup .35s cubic-bezier(.2,.8,.2,1) both;box-shadow:0 -20px 50px rgba(0,0,0,.18)}
.sticky-m{display:none}
.show-m{display:none}
.pcard{flex-wrap:nowrap}
@media (prefers-reduced-motion: reduce){.cast-cur.l{animation:none;transform:translateX(-84%)}.cast-cur.r{animation:none;transform:translateX(84%)}.cloud,.star,.breathe,.floaty,.fade,.reveal,.flyer,.bump,.drawer,.veil,.mdrawer,.mveil,.mega,.spanel,.sheet,.toast{animation:none}.lift,.btn,.acc-body,.opt,.chip{transition:none}}
@media (max-width:820px){
.cn{font-size:16px}
.wrap{padding:0 20px}
.hero,.split,.pdp,.side,.cartg{grid-template-columns:minmax(0,1fr);gap:24px}
.g3{grid-template-columns:minmax(0,1fr);gap:18px}
.g4{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.navd{display:none}
.burger{display:flex !important}
.bar-d{display:none}
.bar-m{display:inline}
.hdr-in{height:62px}
.logo-t{font-size:24px !important}
.logo-c{width:36px}
.h1{font-size:38px}
.h1s{font-size:34px}
.h2{font-size:28px}
.title{font-size:32px !important}
.prose h2{font-size:24px}
.prose p,.prose li{font-size:17px}
.btn{width:100%}
.rail-m{display:flex !important;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px !important;margin:0 -20px;padding:0 20px 12px;scrollbar-width:none}
.rail-m::-webkit-scrollbar{display:none}
.rail-m>*{flex:0 0 78%;scroll-snap-align:start;min-width:0}
.rail-m.sm>*{flex-basis:64%}
.chiprow{flex-wrap:nowrap;overflow-x:auto;margin:0 -20px;padding:0 20px 6px;scrollbar-width:none}
.chiprow::-webkit-scrollbar{display:none}
.cn [style*="padding-top: 96px"],.cn [style*="padding-top: 88px"],.cn [style*="padding-top: 80px"],.cn [style*="padding-top: 72px"],.cn [style*="padding-top: 64px"]{padding-top:44px !important}
.cn [style*="padding-bottom: 112px"],.cn [style*="padding-bottom: 96px"],.cn [style*="padding-bottom: 88px"],.cn [style*="padding-bottom: 80px"],.cn [style*="padding-bottom: 72px"]{padding-bottom:44px !important}
.cn .card[style*="padding: 56px"],.cn .card[style*="padding: 48px"],.cn .card[style*="padding: 44px"],.cn .card[style*="padding: 40px"]{padding:22px !important}
.cn .hero{padding-top:24px !important;padding-bottom:36px !important}
.cn .hero .breathe{width:290px !important;max-width:100%;margin:0 auto}
.cn .hero .castelet{width:310px;margin:0 auto;border-radius:155px 155px 24px 24px;padding:10px 10px 0}
.cn .hero .cast-scene{border-radius:145px 145px 0 0}
.cn .hero .cast-board{height:46px;margin:0 -10px}
.cloud-edge{height:22px}
.fcols{grid-template-columns:minmax(0,1fr);gap:0}
.fcol{border-bottom:1px solid rgba(255,255,255,.15)}
.fcol-h{cursor:pointer;min-height:54px;align-items:center;margin:0}
.fcol-sign{display:inline;font-size:22px}
.fcol-body{display:none;padding-bottom:14px}
.fcol-body.on{display:flex}
.side nav{position:static !important;flex-direction:row !important;overflow-x:auto;gap:8px !important;margin:0 -20px;padding:0 20px 6px;scrollbar-width:none}
.side nav button{white-space:nowrap;flex:none;border:2px solid #E3DDD2 !important}
.dfilter{display:none !important}
.mfilter{display:flex}
.sticky-m{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50}
.has-sticky{padding-bottom:84px}
.hide-m{display:none !important}
.gal{position:static !important}
.show-m{display:inline !important}
.steps-m>*{display:grid !important;grid-template-columns:auto minmax(0,1fr);column-gap:16px;row-gap:2px !important;padding:18px !important;align-items:center}
.steps-m>*>span:first-child{grid-row:span 2;font-size:34px !important}
.pcard{flex-wrap:wrap !important}
.pcard>a{flex:1 1 100%}
.cartg aside{position:static !important}
.cimg{width:68px !important;height:68px !important}
}
</style>"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..700,100&amp;family=Nunito:wght@400;600;700;800&amp;display=swap" rel="stylesheet">"""

LOGO = '<svg class="logo-c" width="44" height="30" viewBox="0 0 44 30" aria-hidden="true"><path d="M11 28h22a9 9 0 0 0 1.5-17.9A11 11 0 0 0 13.6 8.4 8 8 0 0 0 11 28z" fill="#CFE3F2" stroke="#3D6A8E" stroke-width="2"></path></svg>'
CHEV = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg>'
ICO = 'style="width: 44px; height: 44px; border: 0; background: transparent; color: #273444; display: flex; align-items: center; justify-content: center; cursor: pointer; position: relative"'

HEADER = """<div style="background: #3D6A8E; color: #ffffff; font-size: 14px; font-weight: 700; text-align: center; padding: 10px 16px"><span class="bar-d">Livraison offerte · Retours sous 14 jours · Norme CE et EN 71 indiquée sur chaque fiche</span><span class="bar-m">Livraison offerte · Retours sous 14 jours</span></div>

<header style="background: #FBF8F2; position: sticky; top: 0; z-index: 40; border-bottom: 1px solid #E3DDD2" onMouseLeave="{{closeMega}}">
<div class="wrap hdr-in">
<div style="display: flex; align-items: center; gap: 4px">
<button class="burger" aria-label="Ouvrir le menu" aria-controls="menu-mobile" aria-expanded="{{navMenuOpen}}" onClick="{{openMenu}}" ICO><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></button>
<a href="AccueilV2.dc.html" data-url="/" style="display: flex; align-items: center; gap: 10px" aria-label="Calinuage, accueil">LOGO<span class="serif logo-t" style="font-size: 28px; font-weight: 600">Calinuage</span></a>
</div>
<nav class="navd" aria-label="Menu principal">
<ul class="navl">
<li class="navdd"><a href="CollectionV2.dc.html" data-url="/collections/doudou" onMouseEnter="{{openMega}}">Doudous</a><button class="navchev" aria-label="Afficher le menu Doudous" aria-controls="mega-doudous" aria-expanded="{{navMegaOpen}}" onClick="{{toggleMega}}">CHEV</button></li>
<li><a href="CollectionLapinV2.dc.html" data-url="/collections/doudou-lapin">Doudou lapin</a></li>
<li><a href="CollectionOursV2.dc.html" data-url="/collections/ours-en-peluche">Ours en peluche</a></li>
<li><a href="CollectionCadeauV2.dc.html" data-url="/collections/cadeau-naissance">Cadeau de naissance</a></li>
<li><a href="CollectionPersoV2.dc.html" data-url="/collections/doudou-personnalise">Doudou personnalisé</a></li>
<li><a href="BlogV2.dc.html" data-url="/blogs/conseils">Conseils</a></li>
</ul>
</nav>
<div style="display: flex; gap: 2px; align-items: center">
<button aria-label="Rechercher" aria-expanded="{{navSearchOpen}}" onClick="{{toggleSearch}}" ICO><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg></button>
<button aria-label="Panier, {{cartCount}} article" onClick="{{openCart}}" ICO><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l-1 12H7L6 8z"></path><path d="M9 8a3 3 0 0 1 6 0"></path></svg>
<sc-if value="{{hasCart}}" hint-placeholder-val="{{ false }}"><span class="{{bumpClass}}" style="position: absolute; top: 4px; right: 2px; min-width: 18px; height: 18px; border-radius: 999px; background: #3D6A8E; color: #ffffff; font-size: 11px; font-weight: 800; display: flex; align-items: center; justify-content: center">{{cartCount}}</span></sc-if>
</button>
</div>
</div>
<div id="mega-doudous" class="mega {{megaCls}}">
<div class="wrap megag">
<div><p class="mtitle">Doudous et peluches</p><ul class="mlist"><li><a href="CollectionV2.dc.html" data-url="/collections/doudou">Doudou bébé</a></li><li><a href="CollectionPersoV2.dc.html" data-url="/collections/doudou-personnalise">Doudou personnalisé</a></li><li><a href="CollectionLapinV2.dc.html" data-url="/collections/doudou-lapin">Doudou lapin</a></li><li><a href="CollectionOursV2.dc.html" data-url="/collections/ours-en-peluche">Ours en peluche</a></li><li><a href="CollectionPlatsV2.dc.html" data-url="/collections/doudou-plat">Doudou plat</a></li></ul></div>
<div><p class="mtitle">Cadeau de naissance</p><ul class="mlist"><li><a href="CollectionCadeauV2.dc.html" data-url="/collections/cadeau-naissance">Idées de cadeau de naissance</a></li><li><a href="CollectionGarconV2.dc.html" data-url="/collections/cadeau-naissance-garcon">Cadeau de naissance garçon</a></li><li><a href="CoffretV2.dc.html" data-url="/collections/coffret-naissance">Coffret naissance</a></li></ul></div>
<div><p class="mtitle">Conseils</p><ul class="mlist"><li><a href="GuideV2.dc.html" data-url="/blogs/conseils/choisir-premier-doudou">Choisir le premier doudou</a></li><li><a href="GuideV2.dc.html" data-url="/blogs/conseils/laver-un-doudou">Laver un doudou</a></li><li><a href="SecuriteV2.dc.html" data-url="/pages/securite-doudou">Sécurité de nos doudous</a></li></ul></div>
<a href="CoffretV2.dc.html" data-url="/collections/coffret-naissance" class="card lift" style="display: flex; gap: 16px; align-items: center; background: #CFE3F2; padding: 14px"><span style="flex: none; width: 112px; height: 112px; border-radius: 18px; overflow: hidden"><img class="photo" src="IMG_COFFRET" alt="Coffret naissance avec un doudou ours, un plaid bébé bleu ciel et une carte" loading="lazy" width="112" height="112"></span><span style="display: flex; flex-direction: column; gap: 6px"><span class="serif" style="font-size: 19px; font-weight: 600; line-height: 1.2">Le coffret naissance, prêt à offrir</span><span style="font-weight: 800; color: #3D6A8E">Composer un coffret</span></span></a>
</div>
</div>
<sc-if value="{{navSearchOpen}}" hint-placeholder-val="{{ false }}">
<div class="spanel">
<div class="wrap" style="padding-top: 18px; padding-bottom: 24px; display: flex; flex-direction: column; gap: 16px">
<form role="search" action="#" style="display: flex; align-items: center; gap: 10px; background: #ffffff; border: 2px solid #E3DDD2; border-radius: 999px; padding: 0 18px; min-height: 52px"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#3D6A8E" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg><input type="search" name="q" aria-label="Rechercher" placeholder="Un doudou, un coffret…" style="border: 0; outline: 0; font-family: inherit; font-size: 16px; flex: 1; background: transparent; color: #273444"></form>
<div style="display: flex; flex-direction: column; gap: 8px"><strong style="font-size: 14px">Recherches fréquentes</strong>
<a href="RechercheV2.dc.html" data-url="/search" style="font-weight: 800; color: #3D6A8E">Voir tous les résultats</a>
<div class="chiprow"><a class="chip" href="CollectionLapinV2.dc.html">Doudou lapin</a><a class="chip" href="CollectionOursV2.dc.html">Ours en peluche</a><a class="chip" href="CollectionCadeauV2.dc.html">Cadeau de naissance</a><a class="chip" href="CoffretV2.dc.html">Coffret naissance</a></div></div>
</div>
</div>
</sc-if>
</header>

<div class="mveil {{menuCls}}" onClick="{{closeMenu}}"></div>
<nav id="menu-mobile" class="mdrawer {{menuCls}}" aria-label="Menu">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 10px 12px 10px 22px; border-bottom: 1px solid #E3DDD2">
<span style="display: flex; align-items: center; gap: 8px">LOGO<span class="serif" style="font-size: 24px; font-weight: 600">Calinuage</span></span>
<button aria-label="Fermer le menu" onClick="{{closeMenu}}" style="width: 48px; height: 48px; border: 0; background: transparent; font-size: 30px; color: #273444; cursor: pointer">×</button>
</div>
<ul class="mul">
<li><button class="mlink" aria-controls="sous-doudous" aria-expanded="{{navSubOpen}}" onClick="{{toggleSub}}">Doudous et peluches<span style="font-size: 24px; color: #3D6A8E">{{navSubSign}}</span></button>
<ul id="sous-doudous" class="msubl {{subCls}}">
<li><a class="msub" href="CollectionV2.dc.html" data-url="/collections/doudou">Doudou bébé</a></li>
<li><a class="msub" href="CollectionPersoV2.dc.html" data-url="/collections/doudou-personnalise">Doudou personnalisé</a></li>
<li><a class="msub" href="CollectionLapinV2.dc.html" data-url="/collections/doudou-lapin">Doudou lapin</a></li>
<li><a class="msub" href="CollectionOursV2.dc.html" data-url="/collections/ours-en-peluche">Ours en peluche</a></li>
<li><a class="msub" href="CollectionPlatsV2.dc.html" data-url="/collections/doudou-plat">Doudou plat</a></li>
</ul></li>
<li><a class="mlink" href="CollectionCadeauV2.dc.html" data-url="/collections/cadeau-naissance">Cadeau de naissance</a></li>
<li><a class="mlink" href="CollectionGarconV2.dc.html" data-url="/collections/cadeau-naissance-garcon">Cadeau de naissance garçon</a></li>
<li><a class="mlink" href="CoffretV2.dc.html" data-url="/collections/coffret-naissance">Coffret naissance</a></li>
<li><a class="mlink" href="SecuriteV2.dc.html" data-url="/pages/securite-doudou">Sécurité de nos doudous</a></li>
<li><a class="mlink" href="BlogV2.dc.html" data-url="/blogs/conseils">Conseils</a></li>
<li><a class="mlink" href="AideV2.dc.html" data-url="/pages/aide">Aide et contact</a></li>
</ul>
<a href="CoffretV2.dc.html" data-url="/collections/coffret-naissance" style="margin: 20px 22px 0; border-radius: 22px; overflow: hidden; background: #CFE3F2; display: flex; flex-direction: column">
<span style="display: block; aspect-ratio: 16 / 9; overflow: hidden"><img class="photo" src="IMG_COFFRET" alt="Coffret naissance avec un doudou ours, un plaid bébé bleu ciel et une carte" loading="lazy" width="336" height="189"></span>
<span style="padding: 14px 16px; display: flex; flex-direction: column; gap: 4px"><span class="serif" style="font-size: 19px; font-weight: 600">Le coffret naissance, prêt à offrir</span><span style="font-weight: 800; color: #3D6A8E">Composer un coffret</span></span>
</a>
<div style="padding: 20px 22px 28px; display: flex; flex-direction: column; gap: 8px; font-size: 14px; font-weight: 700">
<span>Livraison offerte</span><span>Retours sous 14 jours</span><span>Norme CE et EN 71 sur chaque fiche</span>
</div>
</nav>""".replace("ICO", ICO).replace("LOGO", LOGO).replace("CHEV", CHEV).replace("IMG_COFFRET", IMG["coffret"])

FOOTER = """<footer style="background: #273444; color: #ffffff">
<div class="wrap" style="padding-top: 56px; padding-bottom: 36px; display: flex; flex-direction: column; gap: 28px">
<div class="fcols">
<div style="display: flex; flex-direction: column; gap: 12px; padding-bottom: 16px"><span class="serif" style="font-size: 28px; font-weight: 600">Calinuage</span><span style="font-size: 15px; opacity: .8">Doudous et peluches tout doux, dès la naissance.</span></div>
<sc-for list="{{footCols}}" as="f" hint-placeholder-count="3">
<div class="fcol">
<button class="fcol-h" onClick="{{f.toggle}}" aria-expanded="{{f.open}}">{{f.title}}<span class="fcol-sign">{{f.sign}}</span></button>
<div class="fcol-body {{f.cls}}"><sc-for list="{{f.links}}" as="l" hint-placeholder-count="3"><a href="{{l.href}}" style="min-height: 34px; display: flex; align-items: center; opacity: .9">{{l.label}}</a></sc-for></div>
</div>
</sc-for>
</div>
<span style="font-size: 13px; opacity: .65">© Calinuage. Prix TTC. Livraison offerte. Rétractation 14 jours.</span>
</div>
</footer>"""

NAV_JS = """
  navVals() {
    const s = this.state;
    const F = [
      { title: 'Boutique', links: [{ label: 'Doudou bébé', href: 'CollectionV2.dc.html' }, { label: 'Doudou personnalisé', href: 'CollectionPersoV2.dc.html' }, { label: 'Doudou lapin', href: 'CollectionLapinV2.dc.html' }, { label: 'Ours en peluche', href: 'CollectionOursV2.dc.html' }, { label: 'Doudou plat', href: 'CollectionPlatsV2.dc.html' }, { label: 'Cadeau de naissance', href: 'CollectionCadeauV2.dc.html' }, { label: 'Cadeau de naissance garçon', href: 'CollectionGarconV2.dc.html' }, { label: 'Coffret naissance', href: 'CoffretV2.dc.html' }] },
      { title: 'Aide', links: [{ label: 'Livraison', href: 'AideV2.dc.html' }, { label: 'Retours', href: 'AideV2.dc.html' }, { label: 'Sécurité de nos doudous', href: 'SecuriteV2.dc.html' }, { label: 'Conseils', href: 'BlogV2.dc.html' }, { label: 'Contact', href: 'AideV2.dc.html' }] },
      { title: 'Informations', links: [{ label: 'Mentions légales', href: 'LegalV2.dc.html' }, { label: 'CGV', href: 'LegalV2.dc.html' }, { label: 'Confidentialité', href: 'LegalV2.dc.html' }, { label: 'Droit de rétractation', href: 'LegalV2.dc.html' }] }
    ];
    return {
      navMenuOpen: s.navMenu, menuCls: s.navMenu ? 'on' : '', openMenu: () => this.setState({ navMenu: true, navSearch: false, navMega: false }), closeMenu: () => this.setState({ navMenu: false }),
      navMegaOpen: s.navMega, megaCls: s.navMega ? 'on' : '', openMega: () => this.setState({ navMega: true, navSearch: false }), closeMega: () => this.setState({ navMega: false }), toggleMega: () => this.setState({ navMega: !s.navMega, navSearch: false }),
      navSearchOpen: s.navSearch, toggleSearch: () => this.setState({ navSearch: !s.navSearch, navMega: false }),
      navSubOpen: s.navSub, subCls: s.navSub ? 'on' : '', navSubSign: s.navSub ? '\\u2212' : '+', toggleSub: () => this.setState({ navSub: !s.navSub }),
      footCols: F.map((f, i) => ({ ...f, open: s.navFoot === i, sign: s.navFoot === i ? '\\u2212' : '+', cls: s.navFoot === i ? 'on' : '', toggle: () => this.setState({ navFoot: s.navFoot === i ? -1 : i }) })),
      cartCount: 0, hasCart: false, bumpClass: '', openCart: () => {}
    };
  }"""

NAV_STATE = "navMenu: false, navMega: false, navSearch: false, navSub: true, navFoot: -1, "


def injecter(js):
    """Ajoute l'etat et les valeurs de navigation a la logique d'une page."""
    if "constructor(props)" in js:
        assert js.count("this.state = {") == 1
        js = js.replace("this.state = {", "this.state = { " + NAV_STATE, 1)
    else:
        js = "  constructor(props) { super(props); this.state = { " + NAV_STATE.rstrip(", ") + " }; }\n" + js
    i = js.index("renderVals()")
    j = js.index("return {", i)
    js = js[:j] + "return { ...this.navVals(), " + js[j + len("return {"):]
    return js + NAV_JS


def page(nom, titre, corps, js, overlays="", cn_class=""):
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
{CSS}
</helmet>
<div class="cn {cn_class}" style="background: #FBF8F2; color: #273444">

{HEADER}

{corps}

{FOOTER}

{overlays}

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":3000}}}}'>
class Component extends DCLogic {{
{injecter(js)}
}}
</script>
</body>
</html>
"""
    assert "—" not in html, nom
    (P / f"{nom}.dc.html").write_text(html)


def page_nue(nom, titre, corps, js):
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
{CSS}
</helmet>
<div class="cn" style="background: #FBF8F2; color: #273444">

{corps}

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":900}}}}'>
class Component extends DCLogic {{
{js}
}}
</script>
</body>
</html>
"""
    assert "\u2014" not in html, nom
    (P / f"{nom}.dc.html").write_text(html)


def mobile(nom, titre, h=3000):
    (P / f"{nom}Mobile.dc.html").write_text(f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}, mobile</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div>
<dc-import name="{nom}" hint-size="100%,{h}px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
""")


# ------------------------------------------------------------------ pages ecrites a la main
def decouper(nom):
    s = (SRC / f"{nom}.dc.html").read_text()
    corps = s.split("</header>", 1)[1].split("<footer", 1)[0].strip()
    apres = s.split("</footer>", 1)[1]
    overlays = apres.split("</x-dc>", 1)[0].rsplit("</div>", 1)[0].strip()
    js = s.split("class Component extends DCLogic {", 1)[1].rsplit("}", 1)[0].rstrip()
    return corps, overlays, js


TRAITS = {'Nuage': 'Il adore les siestes au soleil et les câlins du soir.', 'Plume': 'Elle écoute tout avec ses grandes oreilles, surtout les berceuses.', 'Céleste': 'Il flotte d\u2019un rêve à l\u2019autre sans jamais se presser.', 'Cacao': 'Toujours partant pour les aventures du dimanche.'}

CASTELET = """<div class="castelet">
<div class="cast-scene">
<img class="photo" src="{{img.hero}}" alt="Un doudou ourson crème posé dans un berceau blanc, devant un mur bleu ciel">
<div class="cast-cur l" aria-hidden="true"></div><div class="cast-cur r" aria-hidden="true"></div>
<svg class="cast-val" viewBox="0 0 400 56" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H400V32 Q387 54 375 32 Q362 54 350 32 Q337 54 325 32 Q312 54 300 32 Q287 54 275 32 Q262 54 250 32 Q237 54 225 32 Q212 54 200 32 Q187 54 175 32 Q162 54 150 32 Q137 54 125 32 Q112 54 100 32 Q87 54 75 32 Q62 54 50 32 Q37 54 25 32 Q12 54 0 32Z" fill="#9CC0DE"></path><path d="M0 22H400" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="8 6"></path></svg>
</div>
<div class="cast-board"></div>
</div>"""


def accueil():
    corps, ov, js = decouper("AccueilV2")
    R = [
        ('<div class="wrap g4" style="padding-top: 26px; padding-bottom: 26px">', '<div class="wrap g4 rail-m sm" style="padding-top: 22px; padding-bottom: 22px">'),
        ('<div class="g3">\n<sc-for list="{{ages}}"', '<div class="g3 rail-m">\n<sc-for list="{{ages}}"'),
        ('<div class="g4">\n<sc-for list="{{proofs}}"', '<div class="g4 rail-m sm">\n<sc-for list="{{proofs}}"'),
        ('<div class="g3">\n<sc-for list="{{guides}}"', '<div class="g3 rail-m">\n<sc-for list="{{guides}}"'),
    ]
    R.append(('<svg class="star d1"', '<svg class="star d1 hide-m"'))
    R.append(('<a href="GuideV2.dc.html" style="font-weight: 800; color: #3D6A8E">Tous les guides</a>', '<a href="BlogV2.dc.html" data-url="/blogs/conseils" style="font-weight: 800; color: #3D6A8E">Tous les guides</a>'))
    R.append(('''<div class="breathe" style="width: 500px; max-width: 100%; aspect-ratio: 1 / 1; border-radius: 46% 54% 50% 50% / 52% 48% 52% 48%; overflow: hidden; box-shadow: 0 34px 80px rgba(61,106,142,.22); border: 10px solid #ffffff">
<img class="photo" src="{{img.hero}}" alt="Un doudou ourson crème posé dans un berceau blanc, devant un mur bleu ciel">
</div>''', CASTELET))
    R.append(('<span style="font-size: 16px">{{a.sub}}</span>', '<span style="font-size: 16px">{{a.sub}}</span>'))
    R.append(('<div style="display: flex; flex-direction: column"><strong style="font-size: 17px">{{p.name}}</strong>', '<div style="display: flex; flex-direction: column"><strong style="font-size: 17px">{{p.name}}</strong><span class="trait">{{p.trait}}</span>'))
    R.append(('</section>\n\n<section style="background: #ffffff; border-bottom: 1px solid #E3DDD2">', bord_nuage("#ffffff") + '\n</section>\n\n<section style="background: #ffffff; border-bottom: 1px solid #E3DDD2">'))
    for a, b in R:
        assert corps.count(a) == 1, a
        corps = corps.replace(a, b)
    for nom, trait in TRAITS.items():
        a = "{ name: '" + nom
        assert js.count(a) >= 1, nom
        js = js.replace(a + ", l\u2019ourson', bg", a + ", l\u2019ourson', trait: '" + trait + "', bg")
        js = js.replace(a + ", l’ourson', bg", a + ", l’ourson', trait: '" + trait + "', bg")
        js = js.replace(a + ", le lapin', bg", a + ", le lapin', trait: '" + trait + "', bg")
        js = js.replace(a + ", le nuage', bg", a + ", le nuage', trait: '" + trait + "', bg")
    assert js.count("trait: '") == 4, js.count("trait: '")
    return corps, ov, js


def fiche():
    corps, ov, js = decouper("FicheV2")
    a = "<p style=\"margin: 0; font-size: 18px\">Un petit ourson à serrer fort pour s'endormir, avec une frimousse qui rassure dès le premier câlin.</p>"
    assert corps.count(a) == 1
    corps = corps.replace(a, a + '\n<div style="display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap"><span class="serif" style="font-size: 32px; font-weight: 600">{{packPrice}}</span><span style="font-size: 14px; font-weight: 700; opacity: .75">TTC · Livraison offerte</span></div>')
    qui = '<div style="display: flex; gap: 14px; align-items: center; background: #EAF3FA; border-radius: 20px; padding: 14px 18px"><span style="flex: none; width: 48px; height: 48px; border-radius: 50%; background: #ffffff; display: flex; align-items: center; justify-content: center"><svg width="34" viewBox="0 0 200 200" aria-hidden="true"><circle cx="58" cy="52" r="22" fill="#EADBC6"></circle><circle cx="142" cy="52" r="22" fill="#EADBC6"></circle><circle cx="100" cy="100" r="62" fill="#EADBC6"></circle><circle cx="80" cy="92" r="7" fill="#273444"></circle><circle cx="120" cy="92" r="7" fill="#273444"></circle><ellipse cx="100" cy="114" rx="9" ry="6" fill="#273444"></ellipse></svg></span><span style="display: flex; flex-direction: column; line-height: 1.4"><strong class="serif" style="font-size: 18px; font-weight: 600">Qui est Nuage ?</strong><span style="font-size: 15px">' + TRAITS["Nuage"] + '</span></span></div>'
    b = 'TTC · Livraison offerte</span></div>'
    assert corps.count(b) == 1
    corps = corps.replace(b, b + '\n' + qui)
    # la galerie colle en haut sur ordinateur, jamais sur mobile
    corps = corps.replace('<div style="display: flex; flex-direction: column; gap: 14px; position: sticky; top: 100px">',
                          '<div class="gal" style="display: flex; flex-direction: column; gap: 14px; position: sticky; top: 100px">')
    # retouche de Raji dans le canvas (16/10) : phrase sous le titre supprimée, titre à 42 px
    corps = corps.replace("<p style=\"margin: 0; font-size: 18px\">Un petit ourson à serrer fort pour s'endormir, avec une frimousse qui rassure dès le premier câlin.</p>\n", "")
    corps = corps.replace('<h1 class="serif title" style="font-size: 46px;', '<h1 class="serif title" style="font-size: 42px;')
    a = '>Ajouter au panier · {{packPrice}}</button>'
    assert corps.count(a) == 1
    corps = corps.replace(a, '>Ajouter au panier</button>')
    return corps, ov, js


# ------------------------------------------------------------------ collections
PRODS = """const PRODS = [
      { name: 'Nuage, l\\u2019ourson', trait: 'Il adore les siestes au soleil et les câlins du soir.', type: 'peluche', animal: 'Ourson', color: 'Crème', bg: '#EAF3FA', fill: '#EADBC6', isBear: true, isBunny: false, isCloud: false },
      { name: 'Plume, le lapin', trait: 'Elle écoute tout avec ses grandes oreilles, surtout les berceuses.', type: 'plat', animal: 'Lapin', color: 'Crème', bg: '#F4EEE4', fill: '#F1E9DE', isBear: false, isBunny: true, isCloud: false },
      { name: 'Céleste, le nuage', trait: 'Il flotte d\\u2019un rêve à l\\u2019autre sans jamais se presser.', type: 'plat', animal: 'Nuage', color: 'Bleu ciel', bg: '#E2EEF7', fill: '#ffffff', isBear: false, isBunny: false, isCloud: true },
      { name: 'Cacao, l\\u2019ourson', trait: 'Toujours partant pour les aventures du dimanche.', type: 'peluche', animal: 'Ourson', color: 'Cacao', bg: '#F7EBE7', fill: '#C9A98A', isBear: true, isBunny: false, isCloud: false },
      { name: 'Nuage, l\\u2019ourson', trait: 'Il adore les siestes au soleil et les câlins du soir.', type: 'peluche', animal: 'Ourson', color: 'Bleu ciel', bg: '#EAF3FA', fill: '#E4EEF6', isBear: true, isBunny: false, isCloud: false },
      { name: 'Plume, le lapin', trait: 'Elle écoute tout avec ses grandes oreilles, surtout les berceuses.', type: 'plat', animal: 'Lapin', color: 'Cacao', bg: '#F4EEE4', fill: '#C9A98A', isBear: false, isBunny: true, isCloud: false },
""" + E.perso_js_items() + """
    ];"""

from cats_seo import CATS, ORDRE

FILTRES = """<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">Animal</strong>
<div class="chiprow"><sc-for list="{{animalChips}}" as="c" hint-placeholder-count="4"><button class="chip" aria-pressed="{{c.on}}" onClick="{{c.pick}}">{{c.label}}</button></sc-for></div></div>
<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">Coloris</strong>
<div class="chiprow"><sc-for list="{{colorChips}}" as="c" hint-placeholder-count="4"><button class="chip" aria-pressed="{{c.on}}" onClick="{{c.pick}}"><span style="display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: {{c.dot}}; margin-right: 8px; border: 1px solid #E3DDD2"></span>{{c.label}}</button></sc-for></div></div>"""


def collection(cat):
    c = CATS[cat]
    nom, h1, sous = c["nom"], c["h1"], c["sous"]
    tabs = "".join(
        f'<a class="chip" aria-pressed="{"true" if k == cat else "false"}" href="{CATS[k]["nom"]}.dc.html" data-url="{CATS[k]["url"]}">{CATS[k]["tab"]}</a>'
        for k in ORDRE) + '<a class="chip" aria-pressed="false" href="CoffretV2.dc.html" data-url="/collections/coffret-naissance">Coffret naissance</a>'
    autres = "".join(f'<a class="chip" href="{CATS[k]["nom"]}.dc.html" data-url="{CATS[k]["url"]}">{CATS[k]["court"]}</a>' for k in ORDRE if k != cat)
    faqjs = json.dumps([{"q": q, "a": r} for q, r in c["faq"]], ensure_ascii=False)
    texte = "".join(f'<p style="margin: 0 0 14px; font-size: 17px; line-height: 1.75">{t}</p>' for t in c["texte"])
    idees = ""
    if cat == "cadeau":
        cartes = [("Le coffret naissance", "Un doudou, un plaid bébé et votre carte, prêts à offrir.", "CoffretV2.dc.html", "/collections/coffret-naissance", IMG["coffret"], "Coffret naissance ouvert avec un doudou ours et un plaid bébé"),
                  ("Le doudou en double", "Le même doudou, un pour la maison, un pour la crèche.", "FicheV2.dc.html", "/products/nuage-ourson", IMG["double"], "Deux doudous ours identiques, l'un dans un berceau, l'autre dans un sac à dos"),
                  ("Un doudou lapin", "Le grand classique aux longues oreilles.", "CollectionLapinV2.dc.html", "/collections/doudou-lapin", IMG["a0"], "Doudou plat lapin sur une couverture tricotée"),
                  ("Un ours en peluche", "Le premier nounours, à serrer pour s'endormir.", "CollectionOursV2.dc.html", "/collections/ours-en-peluche", IMG["a1"], "Ours en peluche crème sur un oreiller bleu ciel")]
        idees = '<section class="wrap" style="padding-top: 32px"><h2 class="serif h2" style="font-weight: 600; font-size: 30px; margin-bottom: 18px">Nos idées de cadeau de naissance</h2><div class="g4 rail-m">' + "".join(
            f'<a href="{h}" data-url="{u}" class="card lift" style="background: #ffffff; border: 1px solid #E3DDD2; display: flex; flex-direction: column"><span style="display: block; aspect-ratio: 4 / 3; overflow: hidden"><img class="photo" src="{im}" alt="{al}" loading="lazy" width="400" height="300"></span><span style="padding: 16px 18px; display: flex; flex-direction: column; gap: 4px"><strong class="serif" style="font-size: 20px; font-weight: 600">{t}</strong><span style="font-size: 15px">{d}</span></span></a>'
            for t, d, h, u, im, al in cartes) + '</div></section>'
    seo = f"""<section class="wrap" style="padding-top: 48px; padding-bottom: 24px">
<div class="split" style="align-items: start">
<div class="reveal" style="display: flex; flex-direction: column"><h2 class="serif h2" style="font-weight: 600; font-size: 32px; margin-bottom: 16px">{c["h2"]}</h2>{texte}
<p style="margin: 6px 0 10px; font-weight: 800; font-size: 15px">À découvrir aussi</p><nav class="chiprow" aria-label="Collections liées">{autres}</nav></div>
<div style="display: flex; flex-direction: column; gap: 10px">
<sc-for list="{{{{faqC}}}}" as="f" hint-placeholder-count="3">
<div style="background: #ffffff; border: 1px solid #E3DDD2; border-radius: 18px; padding: 2px 20px">
<button onClick="{{{{f.toggle}}}}" aria-expanded="{{{{f.open}}}}" style="width: 100%; min-height: 56px; display: flex; justify-content: space-between; align-items: center; gap: 12px; background: transparent; border: 0; font-family: inherit; font-size: 16px; font-weight: 800; color: #273444; cursor: pointer; padding: 0; text-align: left">{{{{f.q}}}}<span style="flex: none; font-size: 22px; color: #3D6A8E">{{{{f.sign}}}}</span></button>
<div class="acc-body" style="grid-template-rows: {{{{f.rows}}}}"><div style="overflow: hidden"><p style="margin: 0 0 16px; font-size: 15px">{{{{f.a}}}}</p></div></div>
</div>
</sc-for>
</div>
</div>
</section>"""
    fil = f'<nav aria-label="Fil d\'Ariane" style="font-size: 14px; font-weight: 700; color: #3D6A8E"><a href="AccueilV2.dc.html" data-url="/">Accueil</a> / {c["court"]}</nav>'
    titre = g.titre_page("Collection", h1, sous)
    titre = titre[:titre.rindex("</section>")] + bord_nuage("#FBF8F2") + "\n</section>"
    corps = titre.replace('<p class="kick" style="color: #3D6A8E; margin: 0">Collection</p>', fil) + idees + f"""
<section class="wrap" style="padding-top: 24px; display: flex; flex-direction: column; gap: 18px">
<nav class="chiprow" aria-label="Catégories">{tabs}</nav>
<div class="dfilter" style="display: flex; flex-direction: column; gap: 16px">{FILTRES}</div>
<div class="mfilter" style="position: sticky; top: 62px; z-index: 30; background: #FBF8F2; margin: 0 -20px; padding: 10px 20px; justify-content: space-between; align-items: center; gap: 12px; border-bottom: 1px solid #E3DDD2">
<button onClick="{{{{openSheet}}}}" style="min-height: 46px; padding: 0 18px; border-radius: 999px; border: 2px solid #273444; background: #ffffff; font-family: inherit; font-weight: 800; font-size: 15px; color: #273444; cursor: pointer; display: inline-flex; gap: 8px; align-items: center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"></path></svg>{{{{filterLabel}}}}</button>
<span style="font-weight: 800; font-size: 15px" aria-live="polite">{{{{countLabel}}}}</span>
</div>
<div class="dfilter" style="display: flex; justify-content: space-between; align-items: center; gap: 12px; border-top: 1px solid #E3DDD2; padding-top: 16px">
<span style="font-weight: 800" aria-live="polite">{{{{countLabel}}}}</span>
<div style="position: relative">
<button class="sortbtn" onClick="{{{{toggleSortMenu}}}}" aria-haspopup="listbox" aria-expanded="{{{{sortMenuOpen}}}}"><span style="font-weight: 700; opacity: .7">Trier par</span><strong>{{{{sortLabel}}}}</strong><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#3D6A8E" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></button>
<sc-if value="{{{{sortMenuOpen}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="sortpop" role="listbox" aria-label="Trier par"><sc-for list="{{{{sorts}}}}" as="o" hint-placeholder-count="3"><button class="sortopt" role="option" aria-selected="{{{{o.on}}}}" onClick="{{{{o.pick}}}}">{{{{o.label}}}}<sc-if value="{{{{o.on}}}}" hint-placeholder-val="{{{{ false }}}}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#3D6A8E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg></sc-if></button></sc-for></div></sc-if>
</div>
</div>
</section>
<section class="wrap" style="padding-top: 20px; padding-bottom: 40px">
<div class="g4">
<sc-for list="{{{{shown}}}}" as="p" hint-placeholder-count="6">
<div class="reveal" style="display: flex; flex-direction: column; gap: 10px">
<a href="{{{{p.href}}}}" class="card lift" style="aspect-ratio: 4 / 5; background: {{{{p.bg}}}}; display: flex; align-items: center; justify-content: center; position: relative">
{E.illus_tout()}
<span style="position: absolute; top: 12px; left: 12px; background: #ffffff; font-size: 12px; font-weight: 800; padding: 5px 10px; border-radius: 999px; color: #3D6A8E">{{{{p.typeLabel}}}}</span>
</a>
<div style="display: flex; justify-content: space-between; gap: 8px; align-items: flex-start">
<div style="display: flex; flex-direction: column; min-width: 0"><strong style="font-size: 16px; line-height: 1.3">{{{{p.name}}}}</strong><span class="trait" style="font-size: 13px">{{{{p.trait}}}}</span><span style="font-size: 13px; opacity: .75">{{{{p.color}}}}</span><span style="font-weight: 800">{{{{p.prix}}}}</span></div>
<button aria-label="Ajouter {{{{p.name}}}} au panier" onClick="{{{{p.add}}}}" style="flex: none; width: 44px; height: 44px; border-radius: 50%; border: 0; background: #3D6A8E; color: #ffffff; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg></button>
</div>
</div>
</sc-for>
</div>
<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 40px; text-align: center; display: flex; flex-direction: column; gap: 14px; align-items: center"><strong class="serif" style="font-size: 26px; font-weight: 600">Aucun doudou pour ce choix</strong><button class="btn" onClick="{{{{reset}}}}" style="background: #3D6A8E; color: #ffffff">Voir tous les doudous</button></div></sc-if>
</section>
{seo}
<section class="wrap" style="padding-top: 24px; padding-bottom: 88px">
<div class="card split reveal" style="background: #CFE3F2; padding: 40px; box-sizing: border-box">
<div style="aspect-ratio: 4 / 3; border-radius: 24px; overflow: hidden; border: 8px solid #ffffff"><img class="photo" src="{IMG['coffret']}" alt="Coffret ouvert avec un doudou ourson, un plaid bébé bleu ciel plié et une carte" loading="lazy"></div>
<div style="display: flex; flex-direction: column; gap: 16px">
<p class="kick" style="margin: 0; opacity: .8">Cadeau de naissance</p>
<h2 class="serif h2" style="font-weight: 600">Le coffret naissance, prêt à offrir</h2>
<p style="margin: 0; font-size: 18px">Un doudou, un plaid bébé tout doux et une carte avec votre message, dans une boîte qui se garde.</p>
<a class="btn" href="CoffretV2.dc.html" style="align-self: flex-start; background: #3D6A8E; color: #ffffff">Composer un coffret</a>
</div>
</div>
</section>"""
    overlays = f"""<sc-if value="{{{{sheetOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="mveil" onClick="{{{{closeSheet}}}}"></div>
<div class="sheet" role="dialog" aria-label="Filtrer et trier">
<div style="display: flex; justify-content: center; padding-top: 10px"><span style="width: 44px; height: 5px; border-radius: 99px; background: #E3DDD2"></span></div>
<div style="display: flex; justify-content: space-between; align-items: center; padding: 8px 12px 8px 20px"><strong class="serif" style="font-size: 24px; font-weight: 600">Filtrer et trier</strong><button aria-label="Fermer" onClick="{{{{closeSheet}}}}" style="width: 48px; height: 48px; border: 0; background: transparent; font-size: 28px; cursor: pointer; color: #273444">×</button></div>
<div style="padding: 4px 20px 20px; display: flex; flex-direction: column; gap: 20px">
{FILTRES}
<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">Trier par</strong>
<sc-for list="{{{{sorts}}}}" as="o" hint-placeholder-count="3"><button onClick="{{{{o.pick}}}}" role="radio" aria-checked="{{{{o.on}}}}" style="display: flex; align-items: center; gap: 12px; min-height: 48px; background: transparent; border: 0; font-family: inherit; font-size: 16px; font-weight: 700; color: #273444; cursor: pointer; padding: 0; text-align: left"><span style="width: 22px; height: 22px; border-radius: 50%; border: 2px solid #3D6A8E; display: flex; align-items: center; justify-content: center"><span style="width: 12px; height: 12px; border-radius: 50%; background: {{{{o.dot}}}}"></span></span>{{{{o.label}}}}</button></sc-for>
</div>
</div>
<div style="position: sticky; bottom: 0; background: #FBF8F2; border-top: 1px solid #E3DDD2; padding: 14px 20px; display: flex; gap: 12px">
<button onClick="{{{{reset}}}}" style="min-height: 52px; padding: 0 18px; border-radius: 999px; border: 2px solid #E3DDD2; background: #ffffff; font-family: inherit; font-weight: 800; cursor: pointer; color: #273444">Effacer</button>
<button class="btn" onClick="{{{{closeSheet}}}}" style="flex: 1; background: #3D6A8E; color: #ffffff">{{{{viewLabel}}}}</button>
</div>
</div>
</sc-if>
<sc-if value="{{{{toastOn}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="toast" role="status">{{{{toastText}}}}</div></sc-if>"""
    js = f"""  constructor(props) {{ super(props); this.state = {{ animal: '', color: '', sort: 0, sortMenu: false, faq: 0, sheet: false, cart: 0, toast: '', tk: 0 }}; }}
  componentWillUnmount() {{ clearTimeout(this._t); }}
  renderVals() {{
    const s = this.state;
    const CAT = '{cat}';
    {PRODS}
    const TYPES = {{ plat: 'Doudou plat', peluche: 'Peluche', perso: 'Brodé au prénom' }};
    const ANIMAUX = ['Ourson', 'Lapin', 'Nuage'];
    const COLORS = [{{ label: 'Crème', dot: '#EADBC6' }}, {{ label: 'Bleu ciel', dot: '#E4EEF6' }}, {{ label: 'Cacao', dot: '#C9A98A' }}];
    const SORTS = ['Nouveautés', 'Prix croissant', 'Prix décroissant'];
    const base = PRODS.filter((p) => {c['filtre']});
    const FAQ = {faqjs};
    const shown = base.filter((p) => (!s.animal || p.animal === s.animal) && (!s.color || p.color === s.color)).map((p) => ({{ ...p, typeLabel: TYPES[p.type], href: p.href || 'FicheV2.dc.html', prix: p.type === 'perso' ? '29,90 €' : '[PRIX] €', add: () => {{ this.setState({{ cart: s.cart + 1, toast: p.name, tk: s.tk + 1 }}); clearTimeout(this._t); this._t = setTimeout(() => this.setState({{ toast: '' }}), 2400); }} }}));
    const n = (s.animal ? 1 : 0) + (s.color ? 1 : 0);
    return {{
      cartCount: s.cart, hasCart: s.cart > 0, bumpClass: s.tk % 2 ? 'bump' : 'bump ', openCart: () => {{}},
      animalChips: [{{ label: 'Tous', on: !s.animal, pick: () => this.setState({{ animal: '' }}) }}].concat(ANIMAUX.filter((a) => base.some((p) => p.animal === a)).map((a) => ({{ label: a, on: s.animal === a, pick: () => this.setState({{ animal: a }}) }}))),
      colorChips: [{{ label: 'Tous', dot: '#ffffff', on: !s.color, pick: () => this.setState({{ color: '' }}) }}].concat(COLORS.map((c) => ({{ ...c, on: s.color === c.label, pick: () => this.setState({{ color: c.label }}) }}))),
      sorts: SORTS.map((label, i) => ({{ label, on: s.sort === i, dot: s.sort === i ? '#3D6A8E' : 'transparent', pick: () => this.setState({{ sort: i, sortMenu: false }}) }})),
      sortLabel: SORTS[s.sort], sortMenuOpen: s.sortMenu, toggleSortMenu: () => this.setState({{ sortMenu: !s.sortMenu }}),
      shown, empty: shown.length === 0,
      countLabel: shown.length + (shown.length > 1 ? ' doudous' : ' doudou'),
      filterLabel: 'Filtrer et trier' + (n ? ' (' + n + ')' : ''),
      viewLabel: 'Voir ' + shown.length + (shown.length > 1 ? ' doudous' : ' doudou'),
      sheetOpen: s.sheet, openSheet: () => this.setState({{ sheet: true }}), closeSheet: () => this.setState({{ sheet: false }}),
      reset: () => this.setState({{ animal: '', color: '', sort: 0 }}),
      toastOn: !!s.toast, toastText: s.toast ? s.toast + ' ajouté au panier' : '',
      faqC: FAQ.map((f, i) => ({{ ...f, open: s.faq === i, sign: s.faq === i ? '\\u2212' : '+', rows: s.faq === i ? '1fr' : '0fr', toggle: () => this.setState({{ faq: s.faq === i ? -1 : i }}) }}))
    }};
  }}"""
    return nom, c["title"], corps, js, overlays


def coffret_sticky():
    return """<div class="sticky-m" style="background: #FBF8F2; border-top: 1px solid #E3DDD2; padding: 12px 16px; gap: 12px; align-items: center; box-shadow: 0 -10px 30px rgba(39,52,68,.08)">
<div style="display: flex; flex-direction: column; line-height: 1.2"><strong style="font-size: 14px">Coffret naissance</strong><span style="font-weight: 800">[PRIX] €</span></div>
<a class="btn" href="#composer" style="flex: 1; min-height: 52px; background: #3D6A8E; color: #ffffff">Composer le coffret</a>
</div>"""


def construire():
    pages = []
    c, ov, js = accueil()
    pages.append(("AccueilV2", "Calinuage v2, accueil", c, js, ov, ""))
    c, ov, js = fiche()
    pages.append(("FicheV2", "Calinuage v2, fiche produit", c, js, ov, "has-sticky"))
    for cat in ORDRE:
        nom, titre, c, js, ov = collection(cat)
        pages.append((nom, titre, c, js, ov, ""))
    coff = g.COFF.replace('<div class="g3">\n<sc-for list="{{inside}}"', '<div class="g3 rail-m">\n<sc-for list="{{inside}}"')
    coff = coff.replace('<div class="g3">\n<sc-for list="{{howto}}"', '<div class="g3 steps-m">\n<sc-for list="{{howto}}"')
    coff = coff.replace('<svg class="cloud" style="position: absolute; top: 30px; left: 3%', '<svg class="cloud hide-m" style="position: absolute; top: 30px; left: 3%')
    assert 'steps-m' in coff and 'cloud hide-m' in coff
    pages.append(("CoffretV2", "Calinuage v2, coffret naissance", coff, g.COFF_JS, coffret_sticky(), "has-sticky"))
    secu = g.SECU.replace('<div class="g4">\n<sc-for list="{{norms}}"', '<div class="g4 rail-m sm">\n<sc-for list="{{norms}}"')
    pages.append(("SecuriteV2", "Calinuage v2, sécurité", secu, g.SECU_JS, "", ""))
    aide = g.AIDE.replace('<section class="wrap" style="padding-top: 48px; padding-bottom: 24px">\n<div class="g4">', '<section class="wrap hide-m" style="padding-top: 48px; padding-bottom: 24px">\n<div class="g4">')
    pages.append(("AideV2", "Calinuage v2, aide", aide, g.AIDE_JS, "", ""))
    guide = g.GUIDE.replace('<div class="g3">\n<sc-for list="{{more}}"', '<div class="g3 rail-m">\n<sc-for list="{{more}}"')
    guide = guide.replace('<div class="card" style="background: #EAF3FA; padding: 22px; display: flex; gap: 18px; align-items: center; margin: 28px 0">', '<div class="card pcard" style="background: #EAF3FA; padding: 22px; display: flex; gap: 18px; align-items: center; margin: 28px 0">')
    assert 'pcard' in guide
    pages.append(("GuideV2", "Calinuage v2, guide", guide, g.GUIDE_JS, "", ""))
    pan = g.PAN.replace('<strong style="font-size: 17px">[PRIX] €</strong>\n</div>\n</sc-for>', '<strong class="hide-m" style="font-size: 17px">[PRIX] €</strong>\n</div>\n</sc-for>')
    pan = pan.replace('<span style="font-size: 14px; opacity: .75">{{l.detail}}</span>', '<span style="font-size: 14px; opacity: .75">{{l.detail}}</span><strong class="show-m">[PRIX] €</strong>')
    pan = pan.replace('<span style="flex: none; width: 96px; height: 96px; border-radius: 20px; background: {{l.bg}}', '<span class="cimg" style="flex: none; width: 96px; height: 96px; border-radius: 20px; background: {{l.bg}}')
    assert pan.count('hide-m') == 1 and 'show-m' in pan and 'cimg' in pan
    pan_sticky = '''<sc-if value="{{hasLines}}" hint-placeholder-val="{{ true }}"><div class="sticky-m" style="background: #FBF8F2; border-top: 1px solid #E3DDD2; padding: 12px 16px; gap: 12px; align-items: center; box-shadow: 0 -10px 30px rgba(39,52,68,.08)">
<div style="display: flex; flex-direction: column; line-height: 1.2"><strong style="font-size: 14px">Total TTC</strong><span style="font-weight: 800">[PRIX] €</span></div>
<button class="btn" style="flex: 1; min-height: 52px; background: #3D6A8E; color: #ffffff">Commander</button>
</div></sc-if>'''
    pages.append(("PanierV2", "Calinuage v2, panier", pan, g.PAN_JS, pan_sticky, "has-sticky"))
    pages.append(("PersoV2", "Plume, doudou lapin brodé au prénom | Calinuage", E.PERSO, E.PERSO_JS, E.PERSO_OV, "has-sticky"))
    pages.append(("BlogV2", "Conseils de parents | Calinuage", E.BLOG, E.BLOG_JS, "", ""))
    arts = json.dumps([{"tag": t, "title": ti, "url": u} for t, ti, im, al, u in E.ARTICLES], ensure_ascii=False).replace("\\\\u2019", "\\u2019")
    rech_js = E.RECH_JS.replace("PRODS_ICI", PRODS.replace("{{", "{").replace("}}", "}")).replace("ARTICLES_ICI", arts)
    pages.append(("RechercheV2", "Recherche | Calinuage", E.RECH.replace("ILLUS", E.illus_tout()), rech_js, "", ""))
    pages.append(("LegalV2", "Calinuage v2, pages légales", g.LEGAL, g.LEGAL_JS, "", ""))
    pages.append(("Page404V2", "Calinuage v2, page 404", g.P404, g.P404_JS, "", ""))
    hm = json.loads((ICI / "hauteurs.json").read_text()) if (ICI / "hauteurs.json").exists() else {}
    page_nue("MotDePasseV2", "Calinuage ouvre bientôt", E.MDP.replace("CASTELET_ICI", CASTELET), E.MDP_JS)
    mobile("MotDePasseV2", "Calinuage ouvre bientôt", 1100)
    for nom, titre, c, js, ov, cls in pages:
        # les pages generees par gen_pages portent deja les valeurs panier factices : navVals les fournit
        js = js.replace("      cartCount: 0, hasCart: false, bumpClass: '', openCart: () => {},\n", "")
        js = js.replace("return { cartCount: 0, hasCart: false, bumpClass: '', openCart: () => {}, };", "return { };")
        page(nom, titre, c, js, ov, cls)
        mobile(nom, titre, int(hm.get(nom, {}).get("390", 3000)) + 40)
    return [p[0] for p in pages] + ["MotDePasseV2"]


def canvas(noms):
    hm = json.loads((ICI / "hauteurs.json").read_text())
    for n in noms:
        hm.setdefault(n, {"390": 3200, "1440": 2600})
    cv = json.loads((P / "canvas.json").read_text())
    for k in [k for k in cv["boards"] if "V2" in k]:
        del cv["boards"][k]
    titres = {"AccueilV2": "Accueil", "FicheV2": "Fiche produit", "CollectionV2": "Collection : doudou bébé", "CollectionPlatsV2": "Collection : doudou plat",
              "CollectionGarconV2": "Collection : cadeau naissance garçon", "CollectionLapinV2": "Collection : doudou lapin", "CollectionOursV2": "Collection : ours en peluche", "CollectionCadeauV2": "Collection : cadeau de naissance", "CoffretV2": "Coffret naissance", "SecuriteV2": "Sécurité", "AideV2": "Aide",
              "GuideV2": "Guide", "PanierV2": "Panier", "PersoV2": "Fiche personnalisée", "BlogV2": "Conseils", "RechercheV2": "Recherche", "CollectionPersoV2": "Collection : doudou personnalisé", "LegalV2": "Pages légales", "Page404V2": "404", "MotDePasseV2": "Mot de passe"}
    y0 = 11500
    ordre = []
    for i, n in enumerate(noms):
        cv["boards"][f"{n}Mobile.dc.html"] = {"x": i * 450, "y": y0, "w": 390, "h": int(hm[n]["390"]) + 40,
                                               "title": f"v2 mobile · {titres[n]}", "expand": "fill", "is_interactive": True}
        ordre.append(f"{n}Mobile.dc.html")
    y1 = y0 + max(int(v["390"]) for v in hm.values()) + 300
    x = 0; y = y1; rang = 0
    for i, n in enumerate(noms):
        h = int(hm[n]["1440"]) + 40
        cv["boards"][f"{n}.dc.html"] = {"x": (i % 4) * 1520, "y": y, "w": 1440, "h": h, "title": f"v2 ordinateur · {titres[n]}", "expand": "fill", "is_interactive": True}
        rang = max(rang, h)
        if i % 4 == 3:
            y += rang + 200; rang = 0
        ordre.append(f"{n}.dc.html")
    cv["order"] = ordre + [o for o in cv["order"] if "V2" not in o]
    (P / "canvas.json").write_text(json.dumps(cv, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    noms = construire()
    canvas(noms)
    print("\n".join(noms))
