import struct
import zlib
import os

# 8x8 Bitmap Font (Basic ASCII 32-126)
FONT_8X8 = {
    32: [0,0,0,0,0,0,0,0], # space
    33: [24,60,60,24,24,0,24,0], # !
    34: [102,102,36,0,0,0,0,0], # "
    35: [36,36,126,36,126,36,36,0], # #
    36: [24,62,32,60,4,62,24,0], # $
    37: [98,100,8,16,32,71,38,0], # %
    38: [28,54,28,58,108,108,56,0], # &
    39: [48,48,24,0,0,0,0,0], # '
    40: [12,24,48,48,48,24,12,0], # (
    41: [48,24,12,12,12,24,48,0], # )
    42: [0,36,24,126,24,36,0,0], # *
    43: [0,24,24,126,24,24,0,0], # +
    44: [0,0,0,0,0,24,24,48], # ,
    45: [0,0,0,126,0,0,0,0], # -
    46: [0,0,0,0,0,24,24,0], # .
    47: [2,4,8,16,32,64,128,0], # /
    48: [60,102,102,102,102,102,60,0], # 0
    49: [24,56,24,24,24,24,126,0], # 1
    50: [60,102,6,28,96,96,126,0], # 2
    51: [60,102,6,28,6,102,60,0], # 3
    52: [6,22,38,70,126,6,6,0], # 4
    53: [126,96,124,6,6,102,60,0], # 5
    54: [28,48,96,124,102,102,60,0], # 6
    55: [126,6,12,24,48,48,48,0], # 7
    56: [60,102,102,60,102,102,60,0], # 8
    57: [60,102,102,62,6,12,56,0], # 9
    58: [0,24,24,0,0,24,24,0], # :
    59: [0,24,24,0,0,24,24,48], # ;
    60: [12,24,48,96,48,24,12,0], # <
    61: [0,0,126,0,126,0,0,0], # =
    62: [48,24,12,6,12,24,48,0], # >
    63: [60,102,6,12,24,0,24,0], # ?
    64: [60,102,110,118,110,96,60,0], # @
    65: [24,60,102,126,102,102,102,0], # A
    66: [124,102,102,124,102,102,124,0], # B
    67: [60,102,96,96,96,102,60,0], # C
    68: [120,108,102,102,102,108,120,0], # D
    69: [126,96,96,124,96,96,126,0], # E
    70: [126,96,96,124,96,96,96,0], # F
    71: [60,102,96,110,102,102,60,0], # G
    72: [102,102,102,126,102,102,102,0], # H
    73: [60,24,24,24,24,24,60,0], # I
    74: [30,12,12,12,12,102,60,0], # J
    75: [102,108,120,112,120,108,102,0], # K
    76: [96,96,96,96,96,96,126,0], # L
    77: [99,119,127,107,99,99,99,0], # M
    78: [102,110,118,122,114,102,102,0], # N
    79: [60,102,102,102,102,102,60,0], # O
    80: [124,102,102,124,96,96,96,0], # P
    81: [60,102,102,102,110,102,58,0], # Q
    82: [124,102,102,124,120,108,102,0], # R
    83: [60,102,96,60,6,102,60,0], # S
    84: [126,24,24,24,24,24,24,0], # T
    85: [102,102,102,102,102,102,60,0], # U
    86: [102,102,102,102,102,60,24,0], # V
    87: [99,99,99,107,127,119,99,0], # W
    88: [102,102,60,24,60,102,102,0], # X
    89: [102,102,102,60,24,24,24,0], # Y
    90: [126,6,12,24,48,96,126,0], # Z
    91: [60,48,48,48,48,48,60,0], # [
    92: [64,32,16,8,4,2,1,0], # backslash
    93: [60,12,12,12,12,12,60,0], # ]
    94: [24,60,102,0,0,0,0,0], # ^
    95: [0,0,0,0,0,0,0,126], # _
    96: [48,24,12,0,0,0,0,0], # `
    97: [0,0,60,6,62,102,62,0], # a
    98: [96,96,124,102,102,102,124,0], # b
    99: [0,0,60,96,96,96,60,0], # c
    100: [6,6,62,102,102,102,62,0], # d
    101: [0,0,60,102,126,96,60,0], # e
    102: [28,48,120,48,48,48,48,0], # f
    103: [0,0,62,102,102,62,6,60], # g
    104: [96,96,124,102,102,102,102,0], # h
    105: [24,0,56,24,24,24,60,0], # i
    106: [12,0,28,12,12,12,102,60], # j
    107: [96,96,108,120,120,108,102,0], # k
    108: [56,24,24,24,24,24,60,0], # l
    109: [0,0,220,118,118,118,118,0], # m
    110: [0,0,124,102,102,102,102,0], # n
    111: [0,0,60,102,102,102,60,0], # o
    112: [0,0,124,102,102,124,96,96], # p
    113: [0,0,62,102,102,62,6,6], # q
    114: [0,0,124,102,96,96,96,0], # r
    115: [0,0,60,96,60,6,124,0], # s
    116: [48,48,126,48,48,48,30,0], # t
    117: [0,0,102,102,102,102,62,0], # u
    118: [0,0,102,102,102,60,24,0], # v
    119: [0,0,99,107,127,119,99,0], # w
    120: [0,0,102,60,24,60,102,0], # x
    121: [0,0,102,102,102,62,12,112], # y
    122: [0,0,126,12,24,48,126,0], # z
    123: [12,24,24,112,24,24,12,0], # {
    124: [24,24,24,0,24,24,24,0], # |
    125: [48,24,24,14,24,24,48,0], # }
    126: [64,112,34,0,0,0,0,0], # ~
}

def get_char_bitmap(c):
    return FONT_8X8.get(ord(c), FONT_8X8.get(32))

class ImageCanvas:
    def __init__(self, width=1024, height=1024, bg=(253, 251, 247)):
        self.width = width
        self.height = height
        self.pixels = bytearray([bg[0], bg[1], bg[2]] * (width * height))

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            idx = (y * self.width + x) * 3
            self.pixels[idx] = color[0]
            self.pixels[idx+1] = color[1]
            self.pixels[idx+2] = color[2]

    def draw_rect(self, x, y, w, h, fill_color=None, border_color=None, border_width=1):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)

        for py in range(y0, y1):
            for px in range(x0, x1):
                is_border = (border_color and border_width and 
                             (py < y0 + border_width or py >= y1 - border_width or 
                              px < x0 + border_width or px >= x1 - border_width))
                if is_border:
                    self.set_pixel(px, py, border_color)
                elif fill_color:
                    self.set_pixel(px, py, fill_color)

    def draw_line(self, x0, y0, x1, y1, color, width=1):
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        
        cx, cy = x0, y0
        while True:
            for wx in range(-width//2, width//2 + 1):
                for wy in range(-width//2, width//2 + 1):
                    self.set_pixel(cx + wx, cy + wy, color)
            if cx == x1 and cy == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                cx += sx
            if e2 < dx:
                err += dx
                cy += sy

    def draw_char(self, x, y, char, scale=1, color=(20, 20, 20)):
        bm = get_char_bitmap(char)
        for row_idx, row_val in enumerate(bm):
            for col_idx in range(8):
                if (row_val & (1 << (7 - col_idx))):
                    for sx in range(scale):
                        for sy in range(scale):
                            self.set_pixel(x + col_idx * scale + sx, y + row_idx * scale + sy, color)

    def draw_string(self, x, y, text, scale=1, color=(20, 20, 20)):
        cx = x
        for char in text:
            if char == '\n':
                y += 8 * scale + 4
                cx = x
                continue
            self.draw_char(cx, y, char, scale, color)
            cx += 8 * scale

    def draw_wrapped_string(self, x, y, text, max_width, scale=1, color=(20, 20, 20), line_spacing=4):
        words = text.split(' ')
        char_w = 8 * scale
        line_h = 8 * scale + line_spacing
        
        current_line = []
        current_width = 0
        
        lines = []
        for word in words:
            word_w = len(word) * char_w + char_w # + space
            if current_width + word_w <= max_width or not current_line:
                current_line.append(word)
                current_width += word_w
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
                current_width = word_w
        if current_line:
            lines.append(' '.join(current_line))
            
        cy = y
        for line in lines:
            self.draw_string(x, cy, line, scale, color)
            cy += line_h
        return cy - y

def build_front_page():
    canvas = ImageCanvas(1024, 1024, (252, 249, 240))
    
    margin = 8
    canvas.draw_rect(margin, margin, 1024 - 2*margin, 1024 - 2*margin, fill_color=None, border_color=(50, 50, 50), border_width=2)
    
    # 1. Masthead
    canvas.draw_string(20, 16, "THE WORLD IN ONE DAY", scale=2, color=(120, 30, 30))
    canvas.draw_line(20, 36, 1004, 36, (50, 50, 50), width=2)
    
    # Huge headline >= 54px: scale=7 gives 56px height per line. Split into two lines to fit width.
    canvas.draw_string(20, 44, "SATURDAY 5", scale=7, color=(20, 20, 20))
    canvas.draw_string(20, 104, "DECEMBER 2026", scale=7, color=(20, 20, 20))
    
    # Lede shortened to fit cleanly with plenty of margin
    lede = "TODAY: Papua riots kill 62; Putin G20 absence; Ukraine struck."
    canvas.draw_string(20, 168, lede, scale=2, color=(60, 60, 60))
    canvas.draw_line(20, 188, 1004, 188, (150, 150, 150), width=1)
    
    # 2. Stat boxes row
    stats = [
        ("ASIA", "7"),
        ("MIDDLE EAST", "1"),
        ("EUROPE", "4"),
        ("AFRICA", "2"),
        ("AMERICAS", "2"),
        ("OCEANIA", "1"),
        ("GLOBAL", "8")
    ]
    box_w = 138
    box_h = 32
    start_x = 16
    start_y = 194
    for i, (region, count) in enumerate(stats):
        bx = start_x + i * (box_w + 2)
        canvas.draw_rect(bx, start_y, box_w, box_h, fill_color=(242, 238, 225), border_color=(180, 175, 165), border_width=1)
        canvas.draw_string(bx + 4, start_y + 10, region, scale=1, color=(80, 80, 80))
        canvas.draw_string(bx + box_w - 20, start_y + 8, count, scale=2, color=(160, 40, 40))
        
    canvas.draw_line(20, 232, 1004, 232, (50, 50, 50), width=2)
    
    # 3. Three BIG story cards (headlines shortened to leave >= 8px gap after last char)
    big_stories = [
        ("ASIA", "PAPUA RIOTS 62", 
         "Riots over Papua self-rule kill 62 in Indonesia; security forces deploy as unrest spreads.",
         (220, 210, 210)),
        ("GLOBAL", "PUTIN SKIPS G20", 
         "Trump says Putin unlikely to attend Florida G20 summit; Russia will send top official instead.",
         (210, 215, 225)),
        ("EUROPE", "UKRAINE HIT", 
         "Ukraine hit in new wave of strikes as Russia criticizes UK and France; German embassy damaged.",
         (210, 225, 210))
    ]
    
    card_w = 324
    card_h = 165
    card_y = 240
    for i, (tag, title, text, bg_col) in enumerate(big_stories):
        cx = 16 + i * (card_w + 14)
        canvas.draw_rect(cx, card_y, card_w, card_h, fill_color=bg_col, border_color=(100, 100, 100), border_width=1)
        canvas.draw_string(cx + 8, card_y + 8, tag, scale=2, color=(120, 40, 40))
        canvas.draw_string(cx + 8, card_y + 26, title, scale=2, color=(20, 20, 20))
        canvas.draw_line(cx + 8, card_y + 46, cx + card_w - 8, card_y + 46, (150, 150, 150), width=1)
        
        canvas.draw_wrapped_string(cx + 8, card_y + 54, text, max_width=card_w - 16, scale=2, color=(40, 40, 40), line_spacing=4)

    canvas.draw_line(20, 412, 1004, 412, (50, 50, 50), width=2)
    
    # 4. Grid of medium cards (10 cards: 3x3 + 1 extra)
    med_stories = [
        ("AFRICA", "The Gambia holds its presidential election — more than 1.14 million voters at 1,773 polling stations."),
        ("ASIA", "Kim Jong Un returns home by train after red-carpet state visit to China."),
        ("AMERICAS", "Nvidia CEO Jensen Huang faces Senate hearing over AI chips smuggled into China."),
        ("GLOBAL", "UN appeals for $2.8 billion to fight hunger in the Horn of Africa."),
        ("MIDDLE EAST", "Saudi-led coalition intercepts a cruise missile over Riyadh."),
        ("GLOBAL", "Torrential winter rains flood displacement camps in Gaza, deepening crisis."),
        ("EUROPE", "Vatican report finds many nuns and friars abused by superiors."),
        ("ASIA", "Hong Kong activist Wong appeals his 10-year prison sentence."),
        ("GLOBAL", "Number of billionaires tops 3,000 for the first time, wealth near $20 trillion."),
        ("GLOBAL", "Bitcoin tumbles to a two-year low as Wall Street zigzags with Nvidia's stock.")
    ]
    
    grid_start_y = 420
    grid_w = 324
    grid_h = 60
    for idx, (tag, title) in enumerate(med_stories):
        row = idx // 3
        col = idx % 3
        gx = 16 + col * (grid_w + 14)
        gy = grid_start_y + row * (grid_h + 6)
        
        canvas.draw_rect(gx, gy, grid_w, grid_h, fill_color=(245, 243, 235), border_color=(180, 175, 165), border_width=1)
        canvas.draw_string(gx + 6, gy + 4, f"[{tag}]", scale=1, color=(100, 40, 40))
        canvas.draw_wrapped_string(gx + 6, gy + 15, title, max_width=grid_w - 12, scale=1, color=(30, 30, 30), line_spacing=2)

    canvas.draw_line(20, 686, 1004, 686, (50, 50, 50), width=2)
    
    # 5. Bottom Section: Left = Map, Right = Also On
    map_x = 16
    map_y = 694
    map_w = 480
    map_h = 216
    canvas.draw_rect(map_x, map_y, map_w, map_h, fill_color=(245, 243, 235), border_color=(160, 155, 145), border_width=1)
    canvas.draw_string(map_x + 10, map_y + 8, "WHERE IT HAPPENED", scale=2, color=(20, 20, 20))
    canvas.draw_line(map_x + 10, map_y + 26, map_x + map_w - 10, map_y + 26, (180, 175, 165), width=1)
    
    for gx_line in range(map_x + 20, map_x + map_w - 20, 45):
        canvas.draw_line(gx_line, map_y + 32, gx_line, map_y + map_h - 15, (230, 225, 215), width=1)
    for gy_line in range(map_y + 32, map_y + map_h - 15, 32):
        canvas.draw_line(map_x + 20, gy_line, map_x + map_w - 20, gy_line, (230, 225, 215), width=1)
        
    # Map labels and dots: render label text first, then dot 6px after last character on same baseline
    map_labels_dots = [
        ("Washington", 18, 45),
        ("Havana", 18, 80),
        ("Banjul", 90, 115),
        ("Geneva", 140, 45),
        ("Vatican", 140, 75),
        ("Kyiv", 220, 45),
        ("Gaza", 220, 95),
        ("Nairobi", 260, 135),
        ("Hong Kong", 250, 110),
        ("Riyadh", 330, 90),
        ("Jakarta", 350, 165),
        ("Pyongyang", 350, 50),
        ("Sydney", 380, 185)
    ]
    
    for name, tx, ty in map_labels_dots:
        canvas.draw_string(map_x + tx, map_y + ty, name, scale=1, color=(40, 40, 40))
        text_w = len(name) * 8
        dot_cx = map_x + tx + text_w + 6
        dot_cy = map_y + ty + 3
        canvas.draw_rect(dot_cx - 3, dot_cy - 3, 6, 6, fill_color=(180, 30, 30), border_color=(20, 20, 20), border_width=1)

    also_x = 506
    also_y = 694
    also_w = 502
    also_h = 216
    canvas.draw_rect(also_x, also_y, also_w, also_h, fill_color=(245, 243, 235), border_color=(160, 155, 145), border_width=1)
    # Header shortened to fit inside also_w with ample margin
    canvas.draw_string(also_x + 10, also_y + 8, "ALSO ON 5 DECEMBER 2026", scale=2, color=(20, 20, 20))
    canvas.draw_line(also_x + 10, also_y + 26, also_x + also_w - 10, also_y + 26, (180, 175, 165), width=1)
    
    also_stories = [
        ("GLOBAL: Doha Forum opens — 126 countries debate wars, trade & AI.", "ASIA: Trump hints at possible meeting with Kim in Washington."),
        ("EUROPE: Le Pen would revoke Palestinian state recognition.", "AMERICAS: Jet speeds over Havana; Cuba condemns violation."),
        ("ASIA: India says 20 seafarers killed in M.E. conflicts.", "EUROPE: Macron urges firms to keep hiring youth despite AI."),
        ("GLOBAL: WMO warns El Niño could continue into 2027.", "ASIA: Japan court recognizes overseas same-sex marriage."),
        ("GLOBAL: World Soil Day marked worldwide.", "ASIA: Gukesh draws game 8 in Geneva, still trailing."),
        ("AFRICA: Kenya's Ruto begins 10-day tour in 9 counties.", "OCEANIA: WBBL 2026 Final — Sydney Sixers face Perth Scorchers.")
    ]
    
    col_w = 238
    ay = also_y + 32
    for item1, item2 in also_stories:
        h1 = canvas.draw_wrapped_string(also_x + 10, ay, item1, max_width=col_w, scale=1, color=(30, 30, 30), line_spacing=1)
        h2 = canvas.draw_wrapped_string(also_x + 256, ay, item2, max_width=col_w, scale=1, color=(30, 30, 30), line_spacing=1)
        ay += max(h1, h2) + 3

    canvas.draw_line(20, 914, 1004, 914, (50, 50, 50), width=2)
    
    # 6. Footer Section
    footer_y = 920
    footer_text1 = "DATE CHECK: Every story on this page happened, or was first reported, on Saturday 5 December 2026."
    footer_text2 = "Sources: Reuters, AP, AFP, BBC, Al Jazeera, The Manila Times, Jiji Press, BusinessMirror, Nation.africa, Africa Kompas, The West Australian. Errors not intentional."
    footer_text3 = "Stories are attributed, not stated as facts. Numbers are approximate."
    
    canvas.draw_wrapped_string(20, footer_y, footer_text1, max_width=984, scale=1, color=(50, 50, 50), line_spacing=2)
    canvas.draw_wrapped_string(20, footer_y + 20, footer_text2, max_width=984, scale=1, color=(80, 80, 80), line_spacing=2)
    canvas.draw_wrapped_string(20, footer_y + 55, footer_text3, max_width=984, scale=1, color=(80, 80, 80), line_spacing=2)
    
    return canvas.pixels, 1024, 1024

def generate_image_file(filename):
    pixels, w, h = build_front_page()
    
    raw_data = bytearray()
    row_size = w * 3
    for y in range(h):
        raw_data.append(0)
        start = y * row_size
        raw_data.extend(pixels[start:start+row_size])
        
    compressed = zlib.compress(bytes(raw_data), level=6)
    
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)
        
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    png_bytes = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', compressed) + chunk(b'IEND', b'')
    
    with open(filename, 'wb') as f:
        f.write(png_bytes)
    return len(png_bytes)

if __name__ == '__main__':
    size = generate_image_file('entry.png')
    print(f"Generated entry.png successfully, size: {size} bytes")
