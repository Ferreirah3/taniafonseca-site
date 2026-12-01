"""Tratamento das fotografias da Tânia para o site.
Retratos de estúdio: recorte da pessoa, fundo novo nas cores da marca, acerto de tons e ampliação.
Uso: python3 tratar_fotos.py <pasta orig> <pasta trab> ensaio|final
Não altera o rosto: só fundo, luz, cor, enquadramento e nitidez.
"""
import sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageFilter, ImageEnhance
from rembg import new_session, remove
from pymatting import estimate_foreground_ml

orig, trab, modo = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sessao = new_session("isnet-general-use")

def mascara(im):
    m = np.asarray(remove(im, session=sessao, only_mask=True)).astype(np.float32) / 255.0
    return m

def fundo(w, h, centro, borda, foco=(0.5, 0.36), raio=0.85):
    """Fundo com luz suave atrás da cabeça: cor 'centro' no foco e 'borda' nos cantos."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx / w - foco[0]) * 1.15) ** 2 + ((yy / h - foco[1])) ** 2) / raio
    t = np.clip(d, 0, 1)[..., None] ** 1.4
    c, b = np.array(centro, np.float32), np.array(borda, np.float32)
    f = c * (1 - t) + b * t
    ruido = np.random.default_rng(7).normal(0, 1.1, (h, w, 1)).astype(np.float32)  # grão leve, para não parecer plástico
    return np.clip(f + ruido, 0, 255)

def tons(rgb, saturacao=0.93, calor=-0.018, sombras=0.05):
    """Acerto leve: menos saturação, um pouco menos de amarelo, sombras ligeiramente abertas."""
    x = rgb.astype(np.float32) / 255.0
    x = x + sombras * (1 - x) ** 3 * 0.6
    x[..., 0] *= 1 + calor; x[..., 2] *= 1 - calor
    hsv = cv2.cvtColor(np.clip(x, 0, 1), cv2.COLOR_RGB2HSV)
    hsv[..., 1] *= saturacao
    return np.clip(cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB) * 255, 0, 255)

def alfa_fundo_preto(im, m):
    """O fundo original é preto: tudo o que tem luz é pessoa. Junta essa chave de luz à máscara do modelo,
    para não deixar zonas claras (camisola, pele) meio transparentes."""
    lum = np.asarray(im.convert("L")).astype(np.float32)
    chave = np.clip((lum - 16) / 30, 0, 1)
    perto = cv2.dilate((m > 0.3).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0   # só junto à pessoa
    a = np.maximum(m, chave * perto)
    # zonas de sombra dentro do corpo (dobras da camisola) não são fundo: fecham-se os buracos
    from scipy.ndimage import binary_fill_holes
    cheio = binary_fill_holes(cv2.morphologyEx((a > 0.5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8)) > 0)
    dentro = cv2.erode(cheio.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    return np.where(dentro, 1.0, a).astype(np.float32)

def compor(nome, cores, escala=2):
    """Como o fundo original é preto, a fotografia já é a pessoa «sobre nada»: basta somar o fundo novo
    onde não há pessoa. Assim os cabelos soltos mantêm-se, sem contorno recortado."""
    im = Image.open(orig / nome).convert("RGB")
    a = alfa_fundo_preto(im, mascara(im))
    W, H = im.size[0] * escala, im.size[1] * escala
    frente = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32)
    alfa = np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(np.float32) / 255.0
    alfa = cv2.GaussianBlur(alfa, (0, 0), 0.8)[..., None]
    frente = tons(frente) * (0.25 + 0.75 * np.clip(alfa * 4, 0, 1))      # apaga o cinzento residual do fundo antigo
    out = frente + fundo(W, H, *cores) * (1 - alfa)
    res = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    return res.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))

def evento(caixa=(320, 300, 820, 925)):
    """Fotografia tirada num evento: recorte só à Tânia, fundo menos saturado e um pouco mais frio,
    para os tons de madeira não chocarem com os azuis do site."""
    im = Image.open(orig / "evento.jpg").convert("RGB")
    m = mascara(im)
    m = cv2.GaussianBlur(m, (0, 0), 3.0)[..., None]
    rgb = np.asarray(im).astype(np.float32)
    hsv = cv2.cvtColor(rgb / 255.0, cv2.COLOR_RGB2HSV); hsv[..., 1] *= 0.55
    fundo_ = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB) * 255.0
    fundo_[..., 0] *= 0.96; fundo_[..., 2] *= 1.05                       # um pouco mais frio
    pessoa = tons(rgb, saturacao=0.96, calor=-0.008, sombras=0.03)
    out = pessoa * m + fundo_ * (1 - m)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).crop(caixa)

MARINHO = ((52, 92, 132), (12, 46, 82))        # azul das folhas no foco, azul-noite nas bordas

def lado_a_lado(pares, destino, altura=560):
    pecas = []
    for antes, depois in pares:
        for x in (antes, depois):
            pecas.append(x.resize((round(x.size[0] * altura / x.size[1]), altura), Image.LANCZOS))
    W = sum(p.size[0] for p in pecas) + 10 * (len(pecas) + 1)
    folha = Image.new("RGB", (W, altura + 20), "#f7f3ef"); x = 10
    for p_ in pecas:
        folha.paste(p_, (x, 10)); x += p_.size[0] + 10
    folha.save(destino, quality=90); return folha.size

retrato = compor("estudio3.jpg", MARINHO)
rosto = compor("estudio1.jpg", MARINHO)
ev = evento()
w, h = retrato.size
retrato34 = retrato.crop((0, 36, w, 36 + round(w * 4 / 3)))                # 3:4, 814 x 1085
rw, rh = rosto.size
quadrado = rosto.crop((rw // 2 - 350, 24, rw // 2 + 350, 724))            # cabeça e ombros, 700 x 700
if modo == "ensaio":
    o3 = Image.open(orig / "estudio3.jpg").convert("RGB"); o1 = Image.open(orig / "estudio1.jpg").convert("RGB")
    oe = Image.open(orig / "evento.jpg").convert("RGB")
    print(lado_a_lado([(o3, retrato34), (o1, quadrado), (oe, ev)], trab / "antes_depois.jpg"))
else:
    final = Path(sys.argv[4]); final.mkdir(parents=True, exist_ok=True)
    for nome, img in [("tania-fonseca", retrato34), ("tania-fonseca-rosto", quadrado.resize((480, 480), Image.LANCZOS)), ("tania-fonseca-formacao", ev)]:
        img.save(final / f"{nome}.jpg", quality=88, optimize=True); img.save(final / f"{nome}.webp", quality=84, method=6)
        print(nome, img.size, (final / f"{nome}.jpg").stat().st_size // 1024, "KB jpg,", (final / f"{nome}.webp").stat().st_size // 1024, "KB webp")
    retrato34.resize((407, 543), Image.LANCZOS).save(final / "tania-fonseca-407.webp", quality=84, method=6)
    o3 = Image.open(orig / "estudio3.jpg").convert("RGB"); o1 = Image.open(orig / "estudio1.jpg").convert("RGB"); oe = Image.open(orig / "evento.jpg").convert("RGB")
    print(lado_a_lado([(o3, retrato34), (o1, quadrado), (oe, ev)], final / "Antes_e_depois.jpg"))
