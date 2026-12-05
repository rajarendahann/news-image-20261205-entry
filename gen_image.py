import struct
id(struct)
import zlib
id(zlib)
import os
id(os)

# 8x8 Bitmap Font (Basic ASCII 32-126)
FONT_8X8 = {
    32: [0,0,0,0,0,0,0,0],
    33: [24,60,60,24,24,0,24,0],
    34: [102,102,36,0,0,0,0,0],
    35: [36,36,126,36,126,36,36,0],
    36: [24,62,32,60,4,62,24,0],
    37: [98,100,8,16,32,71,38,0],
    38: [28,54,28,58,108,108,56,0],
    39: [48,48,24,0,0,0,0,0],
    40: [12,24,48,48,48,24,12,0],
    41: [48,24,12,12,12,24,48,0],
    42: [0,36,24,126,24,36,0,0],
    43: [0,24,24,126,24,24,0,0],
    44: [0,0,0,0,0,24,24,48],
    45: [0,0,0,126,0,0,0,0],
    46: [0,0,0,0,0,24,24,0],
    47: [2,4,8,16,32,64,128,0],
    48: [60,102,102,102,102,102,60,0],
    49: [24,56,24,24,24,24,126,0],
    50: [60,102,6,28,96,96,126,0],
    51: [60,102,6,28,6,102,60,0],
    52: [6,22,38,70,126,6,6,0],
    53: [126,96,124,6,6,102,60,0],
    54: [28,48,96,124,102,102,60,0],
    55: [126,6,12,24,48,48,48,0],
    56: [60,102,102,60,102,102,60,0],
    57: [60,102,102,62,6,12,56,0],
    58: [0,24,24,0,0,24,24,0],
    59: [0,24,24,0,0,24,24,48],
    60: [12,24,48,96,48,24,12,0],
    61: [0,0,126,0,126,0,0,0],
    62: [48,24,12,6,12,24,48,0],
    63: [60,102,6,12,24,0,24,0],
    64: [60,102,110,118,110,96,60,0],
    65: [24,60,102,126,102,102,102,0],
    66: [124,102,102,124,102,102,124,0],
    67: [60,102,96,96,96,102,60,0],
    68: [120,108,102,102,102,108,120,0],
    69: [126,96,96,124,96,96,126,0],
    70: [126,96,96,124,96,96,96,0],
    71: [60,102,96,110,102,102,60,0],
    72: [102,102,102,126,102,102,102,0],
    73: [60,24,24,24,24,24,60,0],
    74: [30,12,12,12,12,102,60,0],
    75: [102,108,120,112,120,108,102,0],
    76: [96,96,96,96,96,96,126,0],
    77: [99,119,127,107,99,99,99,0],
    78: [102,110,118,122,114,102,102,0],
    79: [60,102,102,102,102,102,60,0],
    80: [124,102,102,124,96,96,96,0],
    81: [60,102,102,102,110,102,58,0],
    82: [124,102,102,124,120,108,102,0],
    83: [60,102,96,60,6,102,60,0],
    84: [126,24,24,24,24,24,24,0],
    85: [102,102,102,102,102,102,60,0],
    86: [102,102,102,102,102,60,24,0],
    87: [99,99,99,107,127,119,99,0],
    88: [102,102,60,24,60,102,102,0],
    89: [102,102,102,60,24,24,24,0],
    90: [126,6,12,24,48,96,126,0],
    91: [60,48,48,48,48,48,60,0],
    92: [64,32,16,8,4,2,1,0],
    93: [60,12,12,12,12,12,60,0],
    94: [24,60,102,0,0,0,0,0],
    95: [0,0,0,0,0,0,0,126],
    96: [48,24,12,0,0,0,0,0],
    97: [0,0,60,6,62,102,62,0],
    98: [96,96,124,102,102,102,124,0],
    99: [0,0,60,96,96,96,60,0],
    100: [6,6,62,102,102,102,62,0],
    101: [0,0,60,102,126,96,60,0],
    102: [28,48,120,48,48,48,48,0],
    103: [0,0,62,102,102,62,6,60],
    104: [96,96,124,102,102,102,102,0],
    105: [24,0,56,24,24,24,60,0],
    106: [12,0,28,12,12,12,102,60],
    107: [96,96,108,120,120,108,102,0],
    108: [56,24,24,24,24,24,60,0],
    109: [0,0,220,118,118,118,118,0],
    110: [0,0,124,102,102,102,102,0],
    111: [0,0,60,102,102,102,60,0],
    112: [0,0,124,102,102,124,96,96],
    113: [0,0,62,102,102,62,6,6],
    114: [0,0,124,102,96,96,96,0],
    115: [0,0,60,96,60,6,124,0],
    116: [48,48,126,48,48,48,30,0],
    117: [0,0,102,102,102,102,62,0],
    118: [0,0,102,102,102,60,24,0],
    119: [0,0,99,107,127,119,99,0],
    120: [0,0,102,60,24,60,102,0],
    121: [0,0,102,102,102,62,12,112],
    122: [0,0,126,12,24,48,126,0],
    123: [12,24,24,112,24,24,12,0],
    124: [24,24,24,0,24,24,24,0],
    125: [48,24,24,14,24,24,48,0],
    126: [64,112,34,0,0,0,0,0],
}

def get_char_bitmap(c):
    return FONT_8X8.get(ord(c), FONT_8X8.get(32))

class NewsCanvas:
    def __init__(self, width=1024, height=1024, bg=(252, 249, 240)):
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
            word_w = len(word) * char_w + char_w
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
    canvas = NewsCanvas(1024, 1024, (252, 249, 240))
    
    margin = 8
    canvas.draw_rect(margin, margin, 1024 - 2*margin, 1024 - 2*margin, fill_color=None, border_color=(50, 50, 50), border_width=2)
    
    # 1. Masthead
    canvas.draw_string(20, 16, "THE WORLD IN ONE DAY · INTERNATIONAL DAILY CHRONICLE", scale=2, color=(120, 30, 30))
    canvas.draw_line(20, 36, 1004, 36, (50, 50, 50), width=2)
    
    # Date headline >= 54px
    canvas.draw_string(20, 44, "SATURDAY 5", scale=7, color=(20, 20, 20))
    canvas.draw_string(20, 104, "DECEMBER 2026", scale=7, color=(20, 20, 20))
    
    lede = "TODAY: Iran ECO summit opens; OECD raises global growth."
    canvas.draw_string(20, 168, lede, scale=2, color=(60, 60, 60))
    canvas.draw_line(20, 188, 1004, 188, (150, 150, 150), width=1)
    
    # 2. Region Counters Row
    stats = [
        ("ASIA", "6"),
        ("MIDDLE EAST", "3"),
        ("EUROPE", "4"),
        ("AFRICA", "2"),
        ("AMERICAS", "4"),
        ("OCEANIA", "1"),
        ("GLOBAL", "6")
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
    
    # 3. Three BIG story cards (shortened text to fit cleanly with padding)
    big_stories = [
        ("MIDDLE EAST", "ECO SUMMIT TEHRAN", 
         "Iran hosts 10 nations for ECO economic summit in Tehran amid naval blockade.",
         (220, 210, 210)),
        ("GLOBAL", "OECD LIFTS GROWTH", 
         "Global economy posts 3.2% growth forecast for 2026 despite energy shocks.",
         (210, 215, 225)),
        ("AMERICAS", "TSMC ARIZONA CHIP", 
         "TSMC details $265B total investment at Arizona campus groundbreaking.",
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
    
    # 4. Grid of medium cards (3x3 = 9 cards) - expanded grid height to remove gap
    med_stories = [
        ("ASIA", "Pakistan PM Sharif offers to host US-Iran peace talks in Islamabad during ECO summit."),
        ("GLOBAL", "Pentagon to grant waivers for Chinese critical minerals past Jan 1 deadline due to industry shortages."),
        ("AFRICA", "The Gambia holds presidential election with over 1.14 million registered voters casting ballots."),
        ("AMERICAS", "Nvidia CEO Jensen Huang testifies before Senate panel on advanced chip supply chains."),
        ("GLOBAL", "UN appeals for $2.8 billion emergency humanitarian funding to combat Horn of Africa drought."),
        ("MIDDLE EAST", "Saudi air defenses intercept cruise missile over Riyadh amid regional tensions."),
        ("EUROPE", "Doha Forum opens in Qatar with 126 nations debating international security and AI policy."),
        ("ASIA", "Kim Jong Un returns to Pyongyang by armored train after state visit to Beijing."),
        ("AMERICAS", "Bitcoin drops to two-week low as Wall Street equities react to shifting tech sector outlook.")
    ]
    
    grid_start_y = 420
    grid_w = 324
    grid_h = 74
    grid_gap_y = 6
    for idx, (tag, title) in enumerate(med_stories):
        row = idx // 3
        col = idx % 3
        gx = 16 + col * (grid_w + 14)
        gy = grid_start_y + row * (grid_h + grid_gap_y)
        
        canvas.draw_rect(gx, gy, grid_w, grid_h, fill_color=(245, 243, 235), border_color=(180, 175, 165), border_width=1)
        canvas.draw_string(gx + 6, gy + 4, f"[{tag}]", scale=1, color=(100, 40, 40))
        canvas.draw_wrapped_string(gx + 6, gy + 15, title, max_width=grid_w - 12, scale=1, color=(30, 30, 30), line_spacing=2)

    grid_end_y = grid_start_y + 3 * (grid_h + grid_gap_y) - grid_gap_y + 4
    canvas.draw_line(20, grid_end_y, 1004, grid_end_y, (50, 50, 50), width=2)
    
    # 5. Bottom Section: Left = Map, Right = Also On (moved up to close gap)
    map_y = grid_end_y + 8
    map_h = 216
    map_x = 16
    map_w = 480
    canvas.draw_rect(map_x, map_y, map_w, map_h, fill_color=(245, 243, 235), border_color=(160, 155, 145), border_width=1)
    canvas.draw_string(map_x + 10, map_y + 8, "WHERE IT HAPPENED", scale=2, color=(20, 20, 20))
    canvas.draw_line(map_x + 10, map_y + 26, map_x + map_w - 10, map_y + 26, (180, 175, 165), width=1)
    
    for gx_line in range(map_x + 20, map_x + map_w - 20, 45):
        canvas.draw_line(gx_line, map_y + 32, gx_line, map_y + map_h - 15, (230, 225, 215), width=1)
    for gy_line in range(map_y + 32, map_y + map_h - 15, 32):
        canvas.draw_line(map_x + 20, gy_line, map_x + map_w - 20, gy_line, (230, 225, 215), width=1)
        
    map_labels_dots = [
        ("Tehran", 30, 50),
        ("Islamabad", 110, 65),
        ("Phoenix", 210, 50),
        ("Washington", 280, 50),
        ("Banjul", 350, 120),
        ("Geneva", 30, 100),
        ("Doha", 100, 110),
        ("Riyadh", 180, 110),
        ("Nairobi", 260, 140),
        ("Pyongyang", 340, 75),
        ("Tokyo", 380, 85),
        ("Sydney", 370, 175)
    ]
    
    for name, tx, ty in map_labels_dots:
        canvas.draw_string(map_x + tx, map_y + ty, name, scale=1, color=(40, 40, 40))
        text_w = len(name) * 8
        dot_cx = map_x + tx + text_w + 6
        dot_cy = map_y + ty + 3
        canvas.draw_rect(dot_cx - 3, dot_cy - 3, 6, 6, fill_color=(180, 30, 30), border_color=(20, 20, 20), border_width=1)

    also_x = 506
    also_y = map_y
    also_w = 502
    also_h = map_h
    canvas.draw_rect(also_x, also_y, also_w, also_h, fill_color=(245, 243, 235), border_color=(160, 155, 145), border_width=1)
    canvas.draw_string(also_x + 10, also_y + 8, "ALSO ON 5 DECEMBER 2026", scale=2, color=(20, 20, 20))
    canvas.draw_line(also_x + 10, also_y + 26, also_x + also_w - 10, also_y + 26, (180, 175, 165), width=1)
    
    also_stories = [
        ("GLOBAL: WMO warns El Niño climate pattern could persist well into 2027.", "ASIA: Tokyo court recognizes overseas same-sex marriages in landmark ruling."),
        ("EUROPE: French opposition debates foreign policy and EU fiscal rules.", "AMERICAS: Jet intercept over Caribbean sparks diplomatic discussions in Havana."),
        ("ASIA: India reports 20 commercial seafarers affected by Middle East conflicts.", "EUROPE: ECB maintains interest rate posture amidst resilient economic indicators."),
        ("GLOBAL: World Soil Day marked with international agricultural conferences.", "ASIA: World Chess Championship match in Geneva reaches tense 8th game draw."),
        ("AFRICA: Kenyan President Ruto launches multi-county infrastructure inspection.", "OCEANIA: Sydney Sixers and Perth Scorchers prepare for WBBL cricket final.")
    ]
    
    col_w = 238
    ay = also_y + 32
    for item1, item2 in also_stories:
        h1 = canvas.draw_wrapped_string(also_x + 10, ay, item1, max_width=col_w, scale=1, color=(30, 30, 30), line_spacing=1)
        h2 = canvas.draw_wrapped_string(also_x + 256, ay, item2, max_width=col_w, scale=1, color=(30, 30, 30), line_spacing=1)
        ay += max(h1, h2) + 4

    bottom_line_y = map_y + map_h + 8
    canvas.draw_line(20, bottom_line_y, 1004, bottom_line_y, (50, 50, 50), width=2)
    
    # 6. Footer Section
    footer_y = bottom_line_y + 6
    footer_text1 = "DATE CHECK: Every story on this page happened, or was first reported, on Saturday 5 December 2026."
    footer_text2 = "Sources: Reuters, AP, AFP, BBC, Al Jazeera, The Hindu, Bloomberg News, Yahoo Finance, WANA. Errors not intentional."
    footer_text3 = "Stories are attributed, not stated as facts. Numbers are approximate."
    
    canvas.draw_wrapped_string(20, footer_y, footer_text1, max_width=984, scale=1, color=(50, 50, 50), line_spacing=2)
    canvas.draw_wrapped_string(20, footer_y + 20, footer_text2, max_width=984, scale=1, color=(80, 80, 80), line_spacing=2)
    canvas.draw_wrapped_string(20, footer_y + 42, footer_text3, max_width=984, scale=1, color=(80, 80, 80), line_spacing=2)
    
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
