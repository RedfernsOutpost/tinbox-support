#!/usr/bin/env python3
"""Renders the Shelf covers (shelf/covers/<id>.png) in the Tin style.

    python shelf/tools/make_covers.py            # every title in shelf/titles.json
    python shelf/tools/make_covers.py some-id    # just one

A title with a picture in shelf/art/<id>.png (a screen of the game itself, at
its own size) gets a 720x720 cover made from it: the picture, enlarged by whole
pixels, over a dark blur of itself, with the author, the year and the system
stamp above. The art is the game's own, under the game's licence (SOURCES.md).

A title without one gets a 720x720 index label: the title, a rule, and the
system, year, size, author and licence in two columns, with the same stamp in the
corner. Needs Pillow.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SHELF = os.path.dirname(HERE)
SIZE = 720

# Tin, as in the app (App/TinTheme.swift).
LABEL = (0x14, 0x17, 0x14)
RULE = (0x68, 0x70, 0x60)
TEXT = (0xEE, 0xF0, 0xE6)
MUTED = (0xA3, 0xA9, 0x99)


def font(size, bold=True):
    candidates = []
    if bold:
        candidates += ['C:/Windows/Fonts/bahnschrift.ttf', 'C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/SFCompact.ttf']
    else:
        candidates += ['C:/Windows/Fonts/bahnschrift.ttf', 'C:/Windows/Fonts/arial.ttf']
    for path in candidates:
        if os.path.exists(path):
            f = ImageFont.truetype(path, size)
            if 'bahnschrift' in path:
                try:
                    f.set_variation_by_name('SemiBold' if bold else 'Regular')
                except Exception:
                    pass
            return f
    return ImageFont.load_default()


def mono(size):
    for path in ['C:/Windows/Fonts/consolab.ttf', 'C:/Windows/Fonts/consola.ttf', 'C:/Windows/Fonts/cour.ttf']:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ''
    for w in words:
        trial = (line + ' ' + w).strip()
        if draw.textlength(trial, font=fnt) <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def stamp(draw, system):
    """The system in the top right corner. Returns its left edge."""
    f = mono(32)
    left = SIZE - 36 - draw.textlength(system, font=f) - 32
    draw.rounded_rectangle((left, 26, SIZE - 36, 74), radius=8, fill=(0, 0, 0, 120), outline=(235, 235, 225, 130), width=3)
    draw.text((left + 16, 51), system, font=f, fill=(235, 235, 225, 235), anchor='lm')
    return left


def file_size(size):
    """Counted in thousands, as the app does."""
    return f'{size / 1e6:.1f} MB' if size >= 1e6 else f'{max(1, round(size / 1e3))} KB'


def render(entry, dest):
    img = Image.new('RGB', (SIZE, SIZE), LABEL)
    draw = ImageDraw.Draw(img, 'RGBA')
    system = entry['system'].upper()
    stamp(draw, system)

    # Title: shrink until it fits in three lines.
    for size in (76, 68, 60, 52, 44):
        tf = font(size)
        lines = wrap(draw, entry['title'], tf, SIZE - 72)
        if len(lines) <= 3:
            break
    y = 118
    for line in lines:
        draw.text((36, y), line, font=tf, fill=TEXT)
        y += int(size * 1.12)

    # The facts, from the bottom up, names left and values right.
    facts = [('SYS', system), ('YEAR', str(entry['year']))]
    if entry.get('size'):
        facts.append(('SIZE', file_size(entry['size'])))
    facts += [('AUTHOR', entry['author']), ('LICENCE', entry['licence'])]
    pitch = 46
    y = SIZE - 36 - pitch * len(facts)
    draw.rectangle((36, y - 16, SIZE - 36, y - 14), fill=RULE)
    for name, value in facts:
        draw.text((36, y + pitch / 2), name, font=mono(30), fill=MUTED, anchor='lm')
        for size in (30, 26, 22):
            vf = mono(size)
            if draw.textlength(value, font=vf) <= SIZE - 72 - 170:
                break
        draw.text((SIZE - 36, y + pitch / 2), value, font=vf, fill=TEXT, anchor='rm')
        y += pitch

    img.save(dest, optimize=True)


ART_TOP = 96


def render_art(entry, art_path, dest):
    from PIL import ImageEnhance, ImageFilter
    art = Image.open(art_path).convert('RGB')
    w, h = art.size

    # Backdrop: the middle of the picture, blown up, blurred and darkened.
    side = min(w, h)
    back = art.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))
    back = back.resize((SIZE, SIZE), Image.BICUBIC).filter(ImageFilter.GaussianBlur(46))
    img = ImageEnhance.Brightness(back).enhance(0.38)

    # The picture itself, whole pixels only so it stays sharp.
    scale = max(1, min(SIZE // w, (SIZE - ART_TOP) // h))
    big = art.resize((w * scale, h * scale), Image.NEAREST)
    x = (SIZE - big.width) // 2
    y = ART_TOP + (SIZE - ART_TOP - big.height) // 2
    if big.width < SIZE:
        y = min(y, SIZE - big.height - x)
    img.paste(big, (x, y))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Stamped, not lit: the picture is the only thing on the cover with colour.
    px = stamp(draw, entry['system'].upper())

    # Who made it. Several licences ask for the name next to the art.
    credit = f"{entry['author']} · {entry['year']}"
    for size in (30, 27):
        cf = font(size)
        if draw.textlength(credit, font=cf) <= px - 60:
            break
    lines = wrap(draw, credit, cf, px - 60)[:2]
    cy = 50 - (len(lines) - 1) * size * 0.58
    for line in lines:
        draw.text((36, cy), line, font=cf, fill=(255, 255, 255, 225), anchor='lm')
        cy += size * 1.16

    img.save(dest, optimize=True)


def main():
    with open(os.path.join(SHELF, 'titles.json'), encoding='utf-8') as f:
        titles = json.load(f)['titles']
    # File sizes are worked out by build_catalog.py; a brand new title has none yet.
    with open(os.path.join(SHELF, 'catalog.json'), encoding='utf-8') as f:
        sizes = {t['id']: t['size'] for t in json.load(f)['titles']}
    only = set(sys.argv[1:])
    out = os.path.join(SHELF, 'covers')
    os.makedirs(out, exist_ok=True)
    for entry in titles:
        if only and entry['id'] not in only:
            continue
        dest = os.path.join(out, entry['id'] + '.png')
        art = os.path.join(SHELF, 'art', entry['id'] + '.png')
        if os.path.exists(art):
            render_art(entry, art, dest)
        else:
            render({**entry, 'size': sizes.get(entry['id'])}, dest)
        print('wrote', os.path.relpath(dest, SHELF))


if __name__ == '__main__':
    main()
