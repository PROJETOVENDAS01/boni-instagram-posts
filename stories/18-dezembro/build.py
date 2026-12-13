from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
from playwright.sync_api import sync_playwright
AQUI = Path(__file__).resolve().parent; REPO = AQUI.parents[1]; KIT = REPO
def grade(arq, fx=.5, tint=.4, brilho=1.0):
    im = Image.open(REPO/'fundos'/f'{arq}.png').convert('RGB')
    w, h = im.size; k = max(1080/w, 1920/h); nw, nh = int(w*k+.5), int(h*k+.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw-1080)*fx); y = int((nh-1920)*.5); im = im.crop((x, y, x+1080, y+1920)).filter(ImageFilter.UnsharpMask(1.5, 50, 2))
    a = np.asarray(im).astype(float)/255; g = a.mean(2, keepdims=True)
    t = a*(1-tint) + (g*np.array([1, .82, .5])*1.1)*tint
    t = np.clip((t**.9)*brilho*np.array([1.04, 1.0, .9]), 0, 1)
    t = np.clip(t + np.random.default_rng(5).normal(0, .012, t.shape), 0, 1)
    dest = AQUI/f'_bg-{arq}.jpg'; Image.fromarray((t*255).astype('uint8')).save(dest, quality=93); return dest.as_uri()
CSS = """
@font-face{font-family:P;font-weight:500;src:url('FONTES/Poppins-Medium.ttf')}
@font-face{font-family:P;font-weight:700;src:url('FONTES/Poppins-Bold.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;background:#000;font-family:P,sans-serif;color:#fff}
.bg{position:absolute;left:0;top:0;width:1080px}
.ov{position:absolute;inset:0}
.lg{position:absolute;left:50%;top:190px;height:130px;transform:translateX(-50%);mix-blend-mode:lighten;z-index:3}
.gold{background:linear-gradient(100deg,#c98a1a,#ffe27a 45%,#f5b82e 70%,#d98f1a);-webkit-background-clip:text;color:transparent}
.blk{position:absolute;left:80px;right:80px;z-index:3}
.blk::before{content:'';position:absolute;inset:-170px -90px -150px;background:radial-gradient(ellipse at center,rgba(0,0,0,.82) 0%,rgba(0,0,0,.7) 45%,rgba(0,0,0,0) 78%);z-index:-1}
.tag{font-size:30px;font-weight:700;letter-spacing:9px;color:#ffe27a;text-align:center}
.h{margin-top:22px;font-size:84px;font-weight:700;line-height:1.1;text-align:center;text-wrap:balance;text-shadow:0 4px 30px rgba(0,0,0,.7)}
.l{margin:30px auto;width:160px;height:8px;border-radius:5px;background:linear-gradient(90deg,#c98a1a,#ffe27a)}
.p{font-size:38px;font-weight:500;line-height:1.36;color:#f0e6cc;text-align:center;text-shadow:0 2px 16px rgba(0,0,0,.8)}
.btn{display:block;margin:44px auto 0;width:fit-content;padding:28px 66px;border-radius:80px;background:linear-gradient(100deg,#c98a1a,#ffe27a 50%,#e0a12a);color:#1a1205;font-size:42px;font-weight:700}
.av{position:absolute;left:90px;right:90px;bottom:360px;z-index:3;font-size:25px;line-height:1.3;color:#d9cfb5;text-align:center;text-shadow:0 2px 10px #000}
"""
AV = 'Carências, rede e valores variam por operadora e produto.'
def tela(bg, gi, corpo, av):
    return (f'<div class="s"><img class="bg" src="{bg}"><div class="ov" style="background:linear-gradient(180deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,.4) 12%,rgba(0,0,0,0) 24%,rgba(0,0,0,0) {gi-14}%,rgba(0,0,0,.88) {gi+14}%,rgba(0,0,0,.97) 100%)"></div>'
            f'<img class="lg" src="MARCA/logo-horizontal.png">{corpo}' + (f'<div class="av">{AV}</div>' if av else '') + '</div>')
def B(top, tag, h, p='', btn=''):
    return (f'<div class="blk" style="top:{top}px"><div class="tag">{tag}</div><div class="h">{h}</div><div class="l"></div>'
            + (f'<div class="p">{p}</div>' if p else '') + (f'<div class="btn">{btn}</div>' if btn else '') + '</div>')
G = lambda t: f'<span class="gold">{t}</span>'

WA = 'Me chame no WhatsApp com a palavra'
Z = '(21) 96422-5920'
def S(top, tag, h, p, btn): return B(top, tag, h, p, btn)
# nome: (fundo, foco-x, brilho, gradiente, corpo, aviso)
T0 = {
 '01-sex-11-18h': ('dez-dermatoscopio', .5, .95, 80, S(330, 'HOJE 19H30 NO FEED', f'Quanto custa investigar uma {G("pinta suspeita?")}', 'Hoje às 19h30: a conta no particular, contando por baixo. Dezembro Laranja.', 'Confira às 19h30'), 0),
 '02-sab-12-18h': ('st-dez-calendario', .5, .95, 80, S(300, 'REAJUSTE DE JANEIRO', f'3 coisas sobre o {G("reajuste")} que ninguém te conta', 'Abaixo de 30 vidas, o % é o mesmo para todos os contratos da operadora. Com 30 ou mais, conta o uso do grupo. E a empresa pode pedir o cálculo.', 'Mande REAJUSTE no WhatsApp'), 1),
 '03-dom-13-18h': ('st-dez-cartoes', .5, .95, 80, S(330, 'NOVO NO FEED', f'5 perguntas antes do {G("reajuste")}', 'Saiu carrossel novo no feed. Salve para conferir antes de renovar.', 'Veja no feed'), 0),
 '04-qua-16-18h': ('uti-leito', .5, .95, 80, S(330, 'HOJE 19H30 NO FEED', f'Quanto custa a {G("UTI")} sem plano?', 'Hoje às 19h30: a conta da diária, contando por baixo. Só a diária.', 'Confira às 19h30'), 0),
 '05-ter-15-18h': ('st-dez-escritorio30', .5, .95, 80, S(300, 'EMPRESA', f'{G("30 vidas")} ou mais: sem carência', 'Contrato empresarial com 30 vidas ou mais (funcionários + dependentes) não tem carência. Abaixo disso, varia por operadora.', 'Mande VIDAS no WhatsApp'), 1),
 '06-seg-14-18h': ('ex-ressonancia', .5, .95, 80, S(330, 'HOJE 19H30 NO FEED', f'Quanto custa um {G("exame de imagem?")}', 'Hoje às 19h30: ressonância, tomografia e ultrassom no particular, contando por baixo.', 'Confira às 19h30'), 0),
 '07-qui-17-18h': ('st-dez-balcao', .5, .95, 80, S(330, 'PME E MEI', f'Plano {G("PME")} a partir de 1 vida', 'Vale até para MEI, com CNPJ ativo há 180 dias. Outras condições variam por operadora.', 'Mande PME no WhatsApp'), 1),
 '08-sex-18-18h': ('dez-consulta', .5, .95, 80, S(330, 'HOJE 19H30 NO FEED', f'Quanto custa um {G("check-up")} no particular?', 'Hoje às 19h30: consulta e exames, contando por baixo. Fim de ano é hora de se cuidar.', 'Confira às 19h30'), 0),
 '09-sab-19-18h': ('st-dez-demissao', .5, .95, 80, S(300, 'E SE FOR DEMITIDO?', f'Perdeu o emprego, perdeu o {G("plano?")}', 'Quem só tem plano pela empresa pode ficar sem nada. Vale pensar num plano à parte para uma emergência.', 'Mande DEMISSAO no WhatsApp'), 1),
 '10-dom-20-18h': ('st-dez-gestante', .5, .95, 80, S(300, 'QUER ENGRAVIDAR?', f'O plano vem {G("antes")}', 'A carência para parto pode chegar a 300 dias. Entrar grávida pode deixar o parto de fora.', 'Mande GESTANTE no WhatsApp'), 1),
 '12-ter-22-18h': ('st-dez-calculadora', .5, .95, 80, S(300, 'REAJUSTE', f'A empresa pode pedir o {G("cálculo")} do reajuste', 'Em contratos de 30 vidas ou mais, o reajuste é negociado. Vale pedir a conta e conferir.', 'Mande REAJUSTE no WhatsApp'), 1),
 '14-qui-24-18h': ('st-dez-natal', .5, .95, 80, S(330, 'EQUIPE BONI', f'Boas {G("festas!")}', f'Que o Natal traga saúde e tranquilidade para você e sua família. Qualquer dúvida sobre o seu plano, estou no WhatsApp {Z}.', ''), 0),
 '17-ter-29-18h': ('st-dez-agenda', .5, .95, 80, S(300, 'ANTES DE 2027', f'Confira o seu {G("plano")}', 'Reajuste, rede e carência: três pontos para olhar no seu contrato antes do ano virar.', 'Mande ESCOLHA no WhatsApp'), 1),
 '18-qua-30-18h': ('st-dez-agenda2027', .5, .95, 80, S(300, 'OBRIGADO, 2026', f'2027 com o plano {G("certo para você")}', 'Obrigado por acompanhar a BONI. Se quiser rever o seu plano, estou no WhatsApp.', 'Mande ESCOLHA no WhatsApp'), 1),
 '19-qui-31-18h': ('st-dez-fogos', .5, .95, 80, S(330, 'EQUIPE BONI', f'Feliz {G("2027!")}', f'Que seja um ano de muita saúde. Qualquer dúvida sobre o seu plano, estou no WhatsApp {Z}.', ''), 0),
}
T = {k: v for k, v in T0.items() if (REPO/'fundos'/f'{v[0]}.png').exists()}
css = CSS.replace('FONTES', (KIT/'fontes').as_uri())
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    import os
    ONLY = os.environ.get('ONLY', '').split(',')
    for nome, (f, fx, br, gi, corpo, av) in T.items():
        if ONLY != [''] and nome not in ONLY: continue
        h = AQUI/f'_{nome}.html'
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{tela(grade(f, fx, brilho=br), gi, corpo, av).replace("MARCA/", (KIT/"marca").as_uri()+"/")}</body></html>', encoding='utf-8')
        pg.goto(h.as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(AQUI/f'{nome}.png'))
    b.close()
print('ok', len(T))
