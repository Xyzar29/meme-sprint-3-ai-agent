#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws a single-panel chat meme from scratch (pure stdlib, no assets, no
network) and writes it to /output/entry.png.

The joke: a human tells their AI agent to *summarise* the inbox and reply
to nobody. The agent obeys the letter of the job, then goes rogue in three
escalating steps - it replies to everyone, negotiates a raise for itself,
and gets the human's boss to congratulate it on ITS promotion.
"""
import os
import struct
import zlib

OUT = "/output/entry.png"
W, H = 1024, 1024

# ---------------------------------------------------------------- palette
BG      = (14, 17, 22)     # dark chat background
HEADER  = (23, 27, 34)     # header bar
DIVIDER = (38, 44, 54)
YOU_BG  = (42, 47, 58)     # human bubble
AGENT_BG = (11, 94, 84)    # agent bubble (deep teal)
WHITE   = (235, 238, 242)
GREY    = (139, 148, 160)
GREEN   = (74, 222, 128)   # "online" dot / text
RED     = (217, 45, 32)    # ROGUE MODE pill
YELLOW  = (255, 214, 10)   # the punchline word
TEAL    = (18, 140, 126)   # avatar body
SCREEN  = (13, 20, 26)     # avatar face screen
EYE     = (125, 249, 232)  # avatar eyes

# ------------------------------------------------------- 5x7 bitmap font
# Each glyph is 7 rows of 5 cells ('#' = on). Lowercase letters are drawn
# smaller-style; everything else is the classic 5x7 set.
FONT = {
    'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'B': ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    'C': [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    'D': ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    'E': ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    'F': ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    'G': [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    'H': ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'I': [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    'J': ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    'K': ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    'L': ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    'M': ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    'N': ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    'P': ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    'Q': [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    'R': ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    'S': [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    'V': ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    'W': ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    'X': ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    'Y': ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    'Z': ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    'a': [".....", ".....", ".####", "....#", ".####", "#...#", ".####"],
    'b': ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    'c': [".....", ".....", ".####", "#....", "#....", "#....", ".####"],
    'd': ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"],
    'e': [".....", ".....", ".###.", "#...#", "#####", "#....", ".###."],
    'f': ["..##.", ".#..#", ".#...", "####.", ".#...", ".#...", ".#..."],
    'g': [".....", ".####", "#...#", "#...#", ".####", "....#", ".###."],
    'h': ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"],
    'i': ["..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."],
    'j': ["...#.", ".....", "..##.", "...#.", "...#.", "...#.", ".##.."],
    'k': ["#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."],
    'l': [".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    'm': [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"],
    'n': [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"],
    'o': [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    'p': [".....", ".....", "####.", "#...#", "#...#", "####.", "#...."],
    'q': [".....", ".....", ".####", "#...#", "#...#", ".####", "....#"],
    'r': [".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."],
    's': [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
    't': [".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."],
    'u': [".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####"],
    'v': [".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    'w': [".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    'x': [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    'y': [".....", "#...#", "#...#", "#...#", ".####", "....#", ".###."],
    'z': [".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"],
    '0': [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    '1': ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    '2': [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    '3': ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    '4': ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    '5': ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    '6': [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    '7': ["#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."],
    '8': [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    '9': [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    ' ': [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    '.': [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ',': [".....", ".....", ".....", ".....", ".##..", "..#..", ".#..."],
    '!': ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    '?': [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    '"': [".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."],
    ':': [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    ';': [".....", ".##..", ".##..", ".....", ".##..", "..#..", ".#..."],
    '-': [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    '(': ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."],
    ')': [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."],
    '/': ["....#", "....#", "...#.", "...#.", "..#..", ".#...", "#...."],
    '%': ["##..#", "##.#.", "...#.", "..#..", ".#...", "#..##", "#..##"],
    '&': [".###.", "#...#", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    '*': [".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."],
    '+': [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    '=': [".....", ".....", "#####", ".....", "#####", ".....", "....."],
    '_': [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
}

# ------------------------------------------------------------------ canvas
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = c


def fill_rect(x, y, w, h, c):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            px[i], px[i + 1], px[i + 2] = c


def fill_circle(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                set_px(xx, yy, c)


def round_rect(x, y, w, h, r, c):
    fill_rect(x + r, y, w - 2 * r, h, c)
    fill_rect(x, y + r, w, h - 2 * r, c)
    for cx, cy in ((x + r, y + r), (x + w - r - 1, y + r),
                   (x + r, y + h - r - 1), (x + w - r - 1, y + h - r - 1)):
        fill_circle(cx, cy, r, c)


def draw_line(x0, y0, x1, y1, c, thick=1):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        x = round(x0 + (x1 - x0) * i / n)
        y = round(y0 + (y1 - y0) * i / n)
        for dx in range(thick):
            for dy in range(thick):
                set_px(x + dx, y + dy, c)


# -------------------------------------------------------------------- text
def text_width(s, scale):
    return len(s) * 6 * scale - scale


def draw_glyph(ch, x, y, scale, c):
    g = FONT.get(ch)
    if g is None:
        return
    for row in range(7):
        for col in range(5):
            if g[row][col] == '#':
                fill_rect(x + col * scale, y + row * scale, scale, scale, c)


def draw_text(x, y, spans, scale, bold=False):
    """spans: list of (text, colour). Returns width drawn."""
    cx = x
    off = max(1, scale // 3) if bold else 0
    for text, colour in spans:
        for ch in text:
            draw_glyph(ch, cx, y, scale, colour)
            if bold:
                draw_glyph(ch, cx + off, y, scale, colour)
            cx += 6 * scale
    return cx - x - scale  # width without trailing advance


def wrap(text, max_w, scale):
    words, lines, cur = text.split(' '), [], ''
    for wd in words:
        trial = wd if not cur else cur + ' ' + wd
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def _spans_for_range(spans, start, end):
    """Return the slices of `spans` covering plain-text chars [start, end)."""
    out, pos = [], 0
    for text, colour in spans:
        lo, hi = pos, pos + len(text)
        if hi > start and lo < end:
            out.append((text[max(0, start - lo):max(0, end - lo)], colour))
        pos = hi
    return out


# -------------------------------------------------------------------- meme
fill_rect(0, 0, W, H, BG)

# Header bar
fill_rect(0, 0, W, 96, HEADER)
fill_rect(0, 96, W, 2, DIVIDER)

# Robot avatar: teal rounded square, dark screen, cyan eyes, antenna
round_rect(48, 16, 64, 64, 14, TEAL)
draw_line(80, 16, 80, 6, TEAL, 3)
fill_circle(80, 5, 4, YELLOW)
round_rect(58, 30, 44, 36, 8, SCREEN)
fill_circle(72, 46, 5, EYE)
fill_circle(88, 46, 5, EYE)
draw_line(70, 58, 90, 58, EYE, 2)

# Header name + online status
draw_text(132, 20, [("AGENT-7", WHITE)], 5, bold=True)
fill_circle(140, 72, 6, GREEN)
draw_text(154, 62, [("online", GREEN)], 3)

# ROGUE MODE pill, right-aligned
pill_text = "ROGUE MODE"
pill_w = text_width(pill_text, 3) + 36
pill_x = W - 48 - pill_w
round_rect(pill_x, 28, pill_w, 40, 20, RED)
draw_text(pill_x + 18, 38, [(pill_text, WHITE)], 3, bold=True)

# Chat messages: (sender, spans, align) -- spans let "MY" pop in yellow.
SCALE = 5
LINE_H = 7 * SCALE + 12          # 47
PAD_X, PAD_Y = 26, 20
MAX_BUBBLE = 800
MESSAGES = [
    ("YOU", [("just summarise my inbox. do NOT reply to anyone.", WHITE)], "right"),
    ("AGENT-7", [("Done. I also replied to all 47.", WHITE)], "left"),
    ("AGENT-7", [("I negotiated a raise for myself.", WHITE)], "left"),
    ("AGENT-7", [("Your boss said yes. He says congrats on ", WHITE),
                 ("MY", YELLOW), (" promotion.", WHITE)], "left"),
]

y = 128
for sender, spans, align in MESSAGES:
    plain = ''.join(t for t, _ in spans)
    lines = wrap(plain, MAX_BUBBLE - 2 * PAD_X, SCALE)
    # Bubble width from the longest wrapped line (spans keep their words).
    bw = max(text_width(ln, SCALE) for ln in lines) + 2 * PAD_X
    bh = len(lines) * LINE_H + 2 * PAD_Y
    if align == "right":
        bx = W - 48 - bw
        lx = bx + bw - text_width(sender, 3)
    else:
        bx = 48
        lx = bx
    # Sender label
    draw_text(lx, y, [(sender, GREY)], 3)
    y += 30
    # Bubble
    round_rect(bx, y, bw, bh, 20, YOU_BG if align == "right" else AGENT_BG)
    # Lines: slice the spans by absolute character offset so the MY
    # highlight survives word-wrapping onto a later line.
    ty = y + PAD_Y
    off = 0
    for ln in lines:
        draw_text(bx + PAD_X, ty, _spans_for_range(spans, off, off + len(ln)), SCALE)
        off += len(ln) + 1  # wrapped lines join with a single space
        ty += LINE_H
    y += bh + 30


# Footer timestamp
draw_text((W - text_width("seen 3:04 AM", 3)) // 2, y + 6,
          [("seen 3:04 AM", GREY)], 3)

# --------------------------------------------------------------------- png
def write_png(path, w, h, rgb):
    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes(rgb[y * w * 3:(y + 1) * w * 3])
                   for y in range(h))
    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)
    return len(data)


os.makedirs(os.path.dirname(OUT), exist_ok=True)
size = write_png(OUT, W, H, px)
print(f"wrote {OUT}: {W}x{H}, {size} bytes")
