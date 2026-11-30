"""Prepara os ativos do site a partir do pacote de identidade (pasta da Drive).

Uso:
  python3 scripts/prepare-assets.py <Logo_arvore_cerebro.png> <Composicao_consultorio_no_site.png> <pasta de saída>

Gera: simbolo.svg (logótipo vetorizado), favicon.svg, hero-consultorio.webp/.jpg
"""
import sys
from pathlib import Path

import numpy as np
import potrace
from PIL import Image

logo_path, comp_path, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
out_dir.mkdir(parents=True, exist_ok=True)

NAVY = "#08294B"
LEAF = "#40688E"

# ---------- símbolo (árvore-cérebro) ----------
SYMBOL_BOX = (403, 93, 1059, 709)  # caixa do símbolo no PNG original, sem o texto
SCALE = 3
PAD = 8

sym = Image.open(logo_path).convert("RGBA").crop(SYMBOL_BOX)
sym = sym.resize((sym.width * SCALE, sym.height * SCALE), Image.LANCZOS)
arr = np.asarray(sym).astype(float)
alpha = arr[..., 3]
lum = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
opaque = alpha >= 128
masks = {NAVY: opaque & (lum < 62), LEAF: opaque & (lum >= 62)}


def trace(mask):
    # a biblioteca inverte a máscara à entrada (True = fundo), por isso passa-se o negativo
    bm = potrace.Bitmap(~mask)
    plist = bm.trace(turdsize=40, alphamax=1.1, opticurve=True, opttolerance=0.4)
    parts = []
    for curve in plist:
        s = curve.start_point
        parts.append(f"M{s.x / SCALE + PAD:.1f} {s.y / SCALE + PAD:.1f}")
        for seg in curve.segments:
            if seg.is_corner:
                parts.append(
                    f"L{seg.c.x / SCALE + PAD:.1f} {seg.c.y / SCALE + PAD:.1f}"
                    f"L{seg.end_point.x / SCALE + PAD:.1f} {seg.end_point.y / SCALE + PAD:.1f}"
                )
            else:
                parts.append(
                    f"C{seg.c1.x / SCALE + PAD:.1f} {seg.c1.y / SCALE + PAD:.1f} "
                    f"{seg.c2.x / SCALE + PAD:.1f} {seg.c2.y / SCALE + PAD:.1f} "
                    f"{seg.end_point.x / SCALE + PAD:.1f} {seg.end_point.y / SCALE + PAD:.1f}"
                )
        parts.append("Z")
    return "".join(parts)


w = SYMBOL_BOX[2] - SYMBOL_BOX[0] + 2 * PAD
h = SYMBOL_BOX[3] - SYMBOL_BOX[1] + 2 * PAD
paths = "".join(
    f'<path fill="{color}" fill-rule="evenodd" d="{trace(mask)}"/>' for color, mask in masks.items()
)
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
    f'aria-label="Símbolo de Tânia Fonseca, Psicóloga: uma árvore cuja copa é um cérebro">{paths}</svg>'
)
(out_dir / "simbolo.svg").write_text(svg, encoding="utf-8")

side = max(w, h) + 60
fav = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}">'
    f'<rect width="{side}" height="{side}" rx="{side * 0.2:.0f}" fill="#F7F3EF"/>'
    f'<g transform="translate({(side - w) / 2:.1f} {(side - h) / 2:.1f})">{paths}</g></svg>'
)
(out_dir / "favicon.svg").write_text(fav, encoding="utf-8")

# ---------- imagem principal (composição do consultório) ----------
HERO_BOX = (650, 128, 1536, 694)  # zona da fotografia no mockup aprovado
hero = Image.open(comp_path).convert("RGB").crop(HERO_BOX)
hero.save(out_dir / "hero-consultorio.webp", "WEBP", quality=88, method=6)
hero.save(out_dir / "hero-consultorio.jpg", "JPEG", quality=86, optimize=True, progressive=True)

print("simbolo.svg", w, "x", h, len(svg), "bytes | hero", hero.size)
