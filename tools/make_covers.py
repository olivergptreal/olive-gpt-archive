"""Writes the cover art for every game card into covers/*.svg (640x360)."""
import os, random

OUT = os.path.join(os.path.dirname(__file__), '..', 'covers')
os.makedirs(OUT, exist_ok=True)

def svg(name, body, defs=''):
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360">
<defs>{defs}</defs>
{body}
</svg>'''
    open(os.path.join(OUT, name + '.svg'), 'w').write(s)

R = random.Random(7)

# ---------------------------------------------------------------- Haunted GPT House
stars = ''.join(f'<circle cx="{R.randint(0,640)}" cy="{R.randint(0,170)}" r="{R.choice([0.6,0.9,1.2])}" fill="#cfd6e6" opacity="{R.uniform(.3,.9):.2f}"/>' for _ in range(60))
svg('haunted-gpt-house', f'''
<rect width="640" height="360" fill="url(#sky)"/>{stars}
<circle cx="500" cy="88" r="46" fill="#e9e4cf"/><circle cx="500" cy="88" r="80" fill="url(#moonGlow)"/>
<path d="M0 300 Q160 270 320 292 T640 284 V360 H0Z" fill="#07080c"/>
<g fill="#0b0d13">
  <rect x="190" y="150" width="260" height="150"/>
  <polygon points="180,152 320,70 460,152"/>
  <rect x="236" y="96" width="22" height="40"/>
  <rect x="300" y="40" width="40" height="90"/><polygon points="292,44 320,8 348,44"/>
  <rect x="140" y="190" width="60" height="110"/><polygon points="132,192 170,150 208,192"/>
  <rect x="440" y="200" width="60" height="100"/><polygon points="432,202 470,166 508,202"/>
</g>
<g fill="#1a1d26"><rect x="220" y="180" width="24" height="34"/><rect x="396" y="180" width="24" height="34"/><rect x="220" y="236" width="24" height="34"/><rect x="458" y="226" width="20" height="28"/><rect x="156" y="214" width="20" height="28"/></g>
<rect x="308" y="66" width="24" height="30" fill="#f0a640"/><rect x="308" y="66" width="24" height="30" fill="url(#lamp)"/>
<rect x="396" y="236" width="24" height="34" fill="#7a1010"/>
<circle cx="403" cy="250" r="2.4" fill="#ff3b30"/><circle cx="413" cy="250" r="2.4" fill="#ff3b30"/>
<rect x="296" y="236" width="48" height="64" fill="#050608"/>
<path d="M0 0H640V360H0Z" fill="url(#vig)"/>''',
'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121829"/><stop offset="1" stop-color="#2a2236"/></linearGradient>
<radialGradient id="moonGlow"><stop offset=".5" stop-color="#e9e4cf" stop-opacity=".25"/><stop offset="1" stop-color="#e9e4cf" stop-opacity="0"/></radialGradient>
<radialGradient id="lamp"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#c8661c"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>''')

# ---------------------------------------------------------------- Strikepoint
svg('strikepoint', '''
<rect width="640" height="360" fill="url(#dusk)"/>
<circle cx="470" cy="150" r="54" fill="#ffd8a0" opacity=".8"/>
<path d="M0 230 H640 V360 H0Z" fill="#c8915a"/>
<path d="M0 230 L240 230 L210 360 H0Z" fill="#b07b48"/>
<g fill="#d9a873"><rect x="40" y="120" width="170" height="130"/><rect x="430" y="140" width="210" height="110"/></g>
<g fill="#b88655"><rect x="40" y="120" width="170" height="14"/><rect x="430" y="140" width="210" height="14"/></g>
<path d="M300 120 h40 v60 h-40z" fill="#7a5532"/><path d="M290 112 h60 l-30 -36z" fill="#8b6239"/>
<rect x="250" y="180" width="140" height="70" fill="#9c7046"/><rect x="290" y="200" width="60" height="50" fill="#2c1e12"/>
<g fill="#6d4a2b"><rect x="84" y="170" width="28" height="40"/><rect x="140" y="170" width="28" height="40"/><rect x="480" y="180" width="26" height="36"/><rect x="560" y="180" width="26" height="36"/></g>
<rect x="150" y="262" width="56" height="44" fill="#8a6a3f"/><path d="M150 262 l56 44 M206 262 l-56 44" stroke="#6b4f2c" stroke-width="4"/>
<g stroke="#5ef07a" stroke-width="3" fill="none" stroke-linecap="round"><path d="M320 196 v-18 M320 222 v18 M307 209 h-18 M333 209 h18"/></g>
<circle cx="320" cy="209" r="2.5" fill="#5ef07a"/>
<path d="M440 360 L520 268 L640 250 V360Z" fill="#1d1a17"/><path d="M520 268 L640 250 L640 262 L528 280Z" fill="#3a332c"/>''',
'''<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e5f8f"/><stop offset=".7" stop-color="#e9a56a"/></linearGradient>''')

# ---------------------------------------------------------------- Instrument Legend
gems = ''
cols = ['#3ecf5a', '#ff4747', '#ffd23f', '#3e8cff', '#ff8c2e']
for row in range(7):
    t = row / 7
    y = 120 + t * t * 230
    for lane in range(5):
        if R.random() < .4:
            x = 320 + (lane - 2) * (24 + t * t * 98)
            r = 5 + t * t * 20
            gems += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*.45:.1f}" fill="{cols[lane]}"/><ellipse cx="{x:.1f}" cy="{y-r*.1:.1f}" rx="{r*.55:.1f}" ry="{r*.22:.1f}" fill="#fff" opacity=".55"/>'
lanes = ''.join(f'<line x1="{320+(i-2.5)*24}" y1="112" x2="{320+(i-2.5)*122}" y2="360" stroke="#5a5048" stroke-width="2"/>' for i in range(6))
svg('instrument-legend', f'''
<rect width="640" height="360" fill="#16120f"/>
<rect width="640" height="360" fill="url(#stage)"/>
<polygon points="248,112 392,112 625,360 15,360" fill="#231c17"/>
{lanes}{gems}
<g stroke="#e9e2d6" stroke-width="3" fill="none" opacity=".9">{''.join(f'<ellipse cx="{320+(i-2)*120}" cy="334" rx="22" ry="9"/>' for i in range(5))}</g>
<path d="M0 0 L150 0 L80 120Z M640 0 L490 0 L560 120Z" fill="#fff" opacity=".05"/>
<rect width="640" height="360" filter="url(#grit)" opacity=".35"/>''',
'''<radialGradient id="stage" cx=".5" cy=".25" r=".7"><stop offset="0" stop-color="#5b2a1c"/><stop offset="1" stop-color="#110d0b" stop-opacity="0"/></radialGradient>
<filter id="grit"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.2 -.5"/></filter>''')

# ---------------------------------------------------------------- Oliver Inc.
dots = ''
for _ in range(900):
    x, y = R.uniform(30, 610), R.uniform(40, 320)
    # crude continents via blobs
    blobs = [(150, 120, 90, 60), (200, 240, 50, 70), (330, 110, 50, 40), (350, 210, 55, 75), (470, 130, 110, 60), (530, 260, 45, 30)]
    if any(((x - bx) / rx) ** 2 + ((y - by) / ry) ** 2 < 1 for bx, by, rx, ry in blobs):
        d = ((x - 470) ** 2 + (y - 140) ** 2) ** .5
        red = d < 120 + R.uniform(-40, 40)
        dots += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" fill="{"#e5484d" if red else "#3b4a5c"}"/>'
svg('oliver-inc', f'''
<rect width="640" height="360" fill="#0c1118"/>{dots}
<g transform="translate(470 140)"><circle r="30" fill="#e5484d" opacity=".18"/><circle r="15" fill="#e5484d"/>
{''.join(f'<g transform="rotate({a})"><line x1="15" y1="0" x2="26" y2="0" stroke="#e5484d" stroke-width="3"/><circle cx="28" cy="0" r="3.5" fill="#e5484d"/></g>' for a in range(0, 360, 40))}</g>
<g stroke="#e5484d" stroke-width="1.5" fill="none" stroke-dasharray="4 4" opacity=".7"><path d="M470 140 Q400 60 330 110"/><path d="M470 140 Q300 250 200 240"/></g>''')

# ---------------------------------------------------------------- Overtake
cars = ''
for (x, y, s, c) in [(270, 210, .55, '#c9ccd2'), (360, 230, .7, '#2f6fd6'), (230, 260, 1, '#d63a2f'), (420, 280, 1.2, '#f2f2f2')]:
    w, h = 70 * s, 40 * s
    cars += f'<rect x="{x-w/2:.0f}" y="{y-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{6*s:.0f}" fill="{c}"/><rect x="{x-w/2+6*s:.0f}" y="{y-h+4*s:.0f}" width="{w-12*s:.0f}" height="{h*.35:.0f}" rx="{3*s:.0f}" fill="#20252c"/><rect x="{x-w/2+4*s:.0f}" y="{y-h*.35:.0f}" width="{10*s:.0f}" height="{5*s:.0f}" fill="#ff3b30"/><rect x="{x+w/2-14*s:.0f}" y="{y-h*.35:.0f}" width="{10*s:.0f}" height="{5*s:.0f}" fill="#ff3b30"/>'
svg('overtake', f'''
<rect width="640" height="360" fill="url(#sky2)"/>
<path d="M0 190 L120 150 L240 175 L360 140 L480 168 L640 150 V200 H0Z" fill="#7d8fa3" opacity=".6"/>
<rect y="190" width="640" height="170" fill="#4a6b3a"/>
<polygon points="300,190 340,190 640,360 0,360" fill="#3a3d42"/>
<g fill="#e9e9e9">{''.join(f'<polygon points="{318-(i*i*1.2)},{195+i*i*4} {322+(i*i*1.2)},{195+i*i*4} {322+(i+0.5)**2*1.2},{195+(i+0.5)**2*4} {318-(i+0.5)**2*1.2},{195+(i+0.5)**2*4}"/>' for i in range(1,9))}</g>
<polygon points="300,190 304,190 60,360 40,360" fill="#e9c949"/><polygon points="336,190 340,190 600,360 580,360" fill="#e9e9e9"/>
{cars}
<rect x="380" y="40" width="210" height="86" rx="8" fill="#0b6a3d" stroke="#fff" stroke-width="4"/>
<rect x="396" y="30" width="70" height="22" rx="3" fill="#0b6a3d" stroke="#fff" stroke-width="3"/>
<g fill="#fff"><rect x="408" y="38" width="46" height="6" rx="2"/><rect x="400" y="62" width="150" height="12" rx="3"/><rect x="400" y="84" width="104" height="10" rx="3"/><path d="M560 92 l14 -14 v8 h12 v12 h-12 v8z"/></g>
<rect x="470" y="126" width="6" height="64" fill="#8b96a3"/><rect x="530" y="126" width="6" height="64" fill="#8b96a3"/>''',
'''<linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb4e6"/><stop offset="1" stop-color="#d9e8f2"/></linearGradient>''')

# ---------------------------------------------------------------- Oliver Beats
splats = ''
for (x, y, r, c) in [(120, 90, 60, '#ff2e93'), (520, 260, 70, '#18d6e8'), (470, 80, 40, '#c6f432'), (160, 280, 46, '#ffb31a'), (330, 190, 26, '#ff6a2e')]:
    pts = ' '.join(f'{x + (r * (0.7 + R.random() * .5)) * __import__("math").cos(a / 18 * 6.283):.0f},{y + (r * (0.7 + R.random() * .5)) * __import__("math").sin(a / 18 * 6.283):.0f}' for a in range(18))
    splats += f'<polygon points="{pts}" fill="{c}" opacity=".9"/>'
    splats += ''.join(f'<rect x="{x - r*.5 + R.random()*r:.0f}" y="{y+r*.6:.0f}" width="5" height="{R.randint(20,60)}" rx="2.5" fill="{c}" opacity=".9"/>' for _ in range(3))
arrows = ''
for i, (rot, c) in enumerate([(-90, '#ff2e93'), (180, '#18d6e8'), (0, '#c6f432'), (90, '#ffb31a')]):
    arrows += f'<g transform="translate({206+i*76} 196) rotate({rot})"><path d="M-26 -14 h20 v-14 l30 28 -30 28 v-14 h-20z" fill="{c}" stroke="#111" stroke-width="5" stroke-linejoin="round"/></g>'
svg('oliver-beats', f'''
<rect width="640" height="360" fill="#b8ad9e"/>
<rect width="640" height="360" filter="url(#conc)" opacity=".5"/>
<g stroke="#9d9283" stroke-width="2">{''.join(f'<line x1="0" y1="{y}" x2="640" y2="{y}"/>' for y in range(60, 360, 60))}</g>
{splats}
<rect x="160" y="150" width="320" height="92" rx="14" fill="#111" opacity=".85" transform="rotate(-3 320 196)"/>
{arrows}''',
'''<filter id="conc"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .18  0 0 0 0 .15  0 0 0 1 -.35"/></filter>''')

# ---------------------------------------------------------------- Rocket Fling
coins = ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffc83d" stroke="#d99a12" stroke-width="3"/>' for x, y in [(400, 120), (440, 104), (480, 92), (520, 86)])
svg('rocket-fling', f'''
<rect width="640" height="360" fill="url(#sky3)"/>
<g fill="#fff" opacity=".9"><ellipse cx="120" cy="70" rx="56" ry="18"/><ellipse cx="150" cy="58" rx="34" ry="18"/><ellipse cx="560" cy="150" rx="50" ry="14"/></g>
<path d="M0 230 L90 150 L170 210 L260 120 L360 220 L460 140 L560 200 L640 160 V360 H0Z" fill="#8aa9c8"/>
<path d="M260 120 L290 148 L272 146 L260 160 L246 140Z M460 140 L486 162 L470 160 L460 170 L448 158Z" fill="#fff"/>
<path d="M0 270 Q160 230 320 262 T640 250 V360 H0Z" fill="#5cb85c"/>
<path d="M0 300 Q200 280 360 310 T640 300 V360 H0Z" fill="#3f9a48"/>
<path d="M300 360 Q340 320 420 330 T640 320 V340 Q520 345 430 350 T330 360Z" fill="#4aa3df"/>
<path d="M110 300 Q220 160 380 140" stroke="#fff" stroke-width="4" fill="none" stroke-dasharray="2 10" stroke-linecap="round" opacity=".8"/>
{coins}
<g transform="translate(560 78) rotate(-35)">
 <path d="M-14 50 L-30 86 L30 86 L14 50" fill="none"/>
 <ellipse cx="0" cy="62" rx="10" ry="22" fill="#ffb21f"/><ellipse cx="0" cy="58" rx="5" ry="12" fill="#fff6c2"/>
 <path d="M-16 40 L-30 58 L-16 52Z M16 40 L30 58 L16 52Z" fill="#e4572e"/>
 <path d="M-16 44 V-6 Q0 -46 16 -6 V44Z" fill="#f4f6fa" stroke="#1f2a44" stroke-width="4"/>
 <circle cx="0" cy="6" r="8" fill="#4aa3df" stroke="#1f2a44" stroke-width="4"/>
 <path d="M-16 -6 Q0 -46 16 -6Z" fill="#e4572e"/>
</g>
<g transform="translate(110 300)"><rect x="-30" y="-6" width="60" height="16" rx="4" fill="#7a4a2a"/><rect x="-6" y="-46" width="12" height="44" rx="4" fill="#9c6438" transform="rotate(-30)"/></g>''',
'''<linearGradient id="sky3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb3f0"/><stop offset="1" stop-color="#bfe6fb"/></linearGradient>''')

# ---------------------------------------------------------------- Buckshot Rouloliver
shells = ''
for i, live in enumerate([1, 0, 1, 1, 0, 0, 1]):
    x = 180 + i * 42
    c, d = ('#c62828', '#7f1414') if live else ('#2c5aa8', '#1a3770')
    shells += f'<g transform="translate({x} 238) rotate({R.randint(-8,8)})"><rect x="-11" y="-40" width="22" height="56" rx="4" fill="{c}"/><rect x="-11" y="-40" width="22" height="56" rx="4" fill="url(#shine)"/><rect x="-12" y="10" width="24" height="16" rx="2" fill="#c9a23f"/><rect x="-12" y="10" width="24" height="4" fill="#e9c766"/><rect x="-11" y="-40" width="22" height="8" fill="{d}"/></g>'
svg('buckshot-rouloliver', f'''
<rect width="640" height="360" fill="#070707"/>
<ellipse cx="320" cy="250" rx="300" ry="110" fill="#1f3a22"/>
<ellipse cx="320" cy="250" rx="300" ry="110" fill="url(#spot)"/>
<path d="M320 0 L180 250 H460Z" fill="#fff6d0" opacity=".05"/>
<rect x="306" y="0" width="28" height="18" fill="#222"/><ellipse cx="320" cy="22" rx="30" ry="8" fill="#ffe7a0"/>
<g transform="translate(330 300) rotate(-6)"><rect x="-220" y="-10" width="300" height="16" rx="5" fill="#2b2b2b"/><rect x="-224" y="-12" width="120" height="8" rx="3" fill="#444"/><path d="M80 -14 h110 l20 34 h-60 l-20 -14 h-50z" fill="#5a3a22"/><rect x="40" y="6" width="44" height="12" rx="4" fill="#3a2614"/></g>
{shells}''',
'''<radialGradient id="spot" cx=".5" cy=".3" r=".6"><stop offset="0" stop-color="#fff2c4" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset=".15" stop-color="#fff" stop-opacity=".35"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>''')

# ---------------------------------------------------------------- Olivetomic
px = ''
pal = ['#f6b8c9', '#b8e3c3', '#f8dd97', '#c6b8f2', '#a8d8f0', '#f5c29c']
blobs = [(140, 110, 100, 60, 0), (190, 250, 50, 70, 1), (320, 100, 50, 46, 2), (350, 220, 60, 80, 3), (480, 120, 120, 64, 4), (540, 270, 50, 34, 5)]
for gx in range(0, 640, 12):
    for gy in range(0, 360, 12):
        for bx, by, rx, ry, k in blobs:
            n = ((gx - bx) / rx) ** 2 + ((gy - by) / ry) ** 2
            if n < 1 - R.random() * .18:
                px += f'<rect x="{gx}" y="{gy}" width="12" height="12" fill="{pal[k]}"/>'
                break
svg('olivetomic', f'''
<rect width="640" height="360" fill="#26339a"/>
<g opacity=".25" stroke="#4b5bd6">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="360"/>' for x in range(0, 640, 48))}{''.join(f'<line x1="0" y1="{y}" x2="640" y2="{y}"/>' for y in range(0, 360, 48))}</g>
{px}
<g fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 6"><path d="M150 110 Q300 0 470 116"/><path d="M500 130 Q420 200 360 220"/></g>
<g transform="translate(470 116)"><circle r="26" fill="#ffd84a" opacity=".5"/><circle r="14" fill="#ff7a2e"/><circle r="6" fill="#fff6c2"/></g>
<g transform="translate(360 220) rotate(150)"><path d="M0 -10 L5 4 L0 2 L-5 4Z" fill="#fff"/></g>
<g fill="#20202a"><rect x="120" y="96" width="10" height="10"/><rect x="330" y="92" width="10" height="10"/><rect x="200" y="240" width="10" height="10"/></g>''')

# ---------------------------------------------------------------- Oliver GPT Flight
svg('oliver-gpt-flight', '''
<rect width="640" height="360" fill="url(#sky4)"/>
<circle cx="110" cy="80" r="40" fill="#fff5d6" opacity=".9"/>
<g fill="#fff"><ellipse cx="90" cy="300" rx="160" ry="50"/><ellipse cx="300" cy="320" rx="200" ry="50"/><ellipse cx="560" cy="290" rx="150" ry="56"/><ellipse cx="460" cy="230" rx="60" ry="16" opacity=".8"/><ellipse cx="200" cy="190" rx="70" ry="14" opacity=".7"/></g>
<g transform="translate(360 150) rotate(-10)">
 <path d="M-170 6 Q-120 -10 120 -8 Q170 -6 180 8 Q170 22 120 22 L-150 20 Q-176 18 -170 6Z" fill="#f4f6fa" stroke="#93a1b5" stroke-width="2"/>
 <path d="M-20 4 L-90 96 L-56 96 L40 8Z" fill="#dfe5ee" stroke="#93a1b5" stroke-width="2"/>
 <path d="M-20 4 L-60 -60 L-36 -60 L30 2Z" fill="#cfd7e3" stroke="#93a1b5" stroke-width="2"/>
 <path d="M-150 6 L-180 -50 L-156 -50 L-120 4Z" fill="#6b8e23"/>
 <path d="M-160 8 L-196 30 L-176 32 L-136 14Z" fill="#dfe5ee" stroke="#93a1b5" stroke-width="2"/>
 <rect x="-40" y="40" width="34" height="16" rx="8" fill="#9aa6b6"/>
 <path d="M140 -2 Q160 0 168 8 L140 8Z" fill="#26344a"/>
 <g fill="#26344a">''' + ''.join(f'<rect x="{x}" y="-1" width="8" height="7" rx="2"/>' for x in range(-110, 120, 16)) + '''</g>
 <path d="M-120 12 H130" stroke="#6b8e23" stroke-width="3"/>
</g>''',
'''<linearGradient id="sky4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d7fd6"/><stop offset="1" stop-color="#a6d0f5"/></linearGradient>''')

# ---------------------------------------------------------------- OliveCord
svg('olivecord', '''
<rect width="640" height="360" fill="url(#purp)"/>
<g opacity=".15" fill="#fff">''' + ''.join(f'<circle cx="{R.randint(0,640)}" cy="{R.randint(0,360)}" r="{R.randint(2,5)}"/>' for _ in range(30)) + '''</g>
<g transform="translate(120 70)">
 <rect width="260" height="64" rx="18" fill="#fff"/><circle cx="34" cy="32" r="18" fill="#c4b5fd"/><rect x="62" y="18" width="120" height="10" rx="5" fill="#6d28d9"/><rect x="62" y="36" width="160" height="10" rx="5" fill="#d8d0f5"/>
</g>
<g transform="translate(260 152)">
 <rect width="260" height="64" rx="18" fill="#8b5cf6"/><circle cx="226" cy="32" r="18" fill="#fde68a"/><rect x="24" y="18" width="150" height="10" rx="5" fill="#fff"/><rect x="24" y="36" width="110" height="10" rx="5" fill="#ddd6fe"/>
</g>
<g transform="translate(150 234)">
 <rect width="200" height="56" rx="18" fill="#fff"/><circle cx="30" cy="28" r="16" fill="#86efac"/><g fill="#6d28d9"><circle cx="72" cy="28" r="6"/><circle cx="94" cy="28" r="6"/><circle cx="116" cy="28" r="6"/></g>
</g>''',
'''<linearGradient id="purp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e1065"/><stop offset="1" stop-color="#6d28d9"/></linearGradient>''')

print('covers written to', os.path.abspath(OUT))
