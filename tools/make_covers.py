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

# ---------------------------------------------------------------- Olive Wars
grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="360" stroke="#cddbd8" stroke-width="1.5"/>' for x in range(0, 641, 40)) + ''.join(f'<line x1="0" y1="{y}" x2="640" y2="{y}" stroke="#cddbd8" stroke-width="1.5"/>' for y in range(0, 361, 40))
foes = ''
for (x, y, kind) in [(120, 90, 'tom'), (520, 80, 'chili'), (90, 270, 'cheese'), (540, 270, 'tom'), (430, 300, 'egg'), (200, 300, 'tom')]:
    if kind == 'tom': foes += f'<circle cx="{x}" cy="{y}" r="24" fill="#e23b2e" stroke="#2a2118" stroke-width="4"/><path d="M{x} {y-22} l-10 -8 l10 3 l10 -8 z" fill="#3fa53f" stroke="#2a2118" stroke-width="3"/>'
    if kind == 'chili': foes += f'<ellipse cx="{x}" cy="{y}" rx="16" ry="28" fill="#d92b1f" stroke="#2a2118" stroke-width="4" transform="rotate(35 {x} {y})"/>'
    if kind == 'cheese': foes += f'<rect x="{x-26}" y="{y-22}" width="52" height="44" fill="#f5c935" stroke="#2a2118" stroke-width="4"/><circle cx="{x-10}" cy="{y+6}" r="6" fill="#d9a91f"/><circle cx="{x+12}" cy="{y-8}" r="5" fill="#d9a91f"/>'
    if kind == 'egg': foes += f'<ellipse cx="{x}" cy="{y}" rx="21" ry="26" fill="#f4efe0" stroke="#2a2118" stroke-width="4"/>'
    foes += f'<circle cx="{x-7}" cy="{y-4}" r="5" fill="#fff" stroke="#2a2118" stroke-width="2"/><circle cx="{x+7}" cy="{y-4}" r="5" fill="#fff" stroke="#2a2118" stroke-width="2"/><circle cx="{x-6}" cy="{y-3}" r="2" fill="#2a2118"/><circle cx="{x+8}" cy="{y-3}" r="2" fill="#2a2118"/>'
shots = ''.join(f'<circle cx="{320+dx}" cy="{180+dy}" r="6" fill="#f0e2a8" stroke="#2a2118" stroke-width="2.5"/>' for dx, dy in [(-70,-34),(-120,-58),(80,-40),(140,-70),(60,40),(-60,48)])
svg('olive-wars', f"""
<rect width="640" height="360" fill="#f3ead2"/>{grid}
<rect x="10" y="10" width="620" height="340" fill="none" stroke="#2a2118" stroke-width="5"/>
{foes}{shots}
<g transform="translate(320 180) scale(3)">
 <ellipse cx="0" cy="0" rx="15" ry="18" fill="#8db83a" stroke="#2a2118" stroke-width="2.5"/>
 <circle cx="0" cy="-13" r="5" fill="#e0372e" stroke="#2a2118" stroke-width="2"/>
 <circle cx="-5.5" cy="-2" r="4.6" fill="#fff" stroke="#2a2118" stroke-width="1.6"/><circle cx="5.5" cy="-2" r="4.6" fill="#fff" stroke="#2a2118" stroke-width="1.6"/>
 <circle cx="-4.5" cy="-1" r="2" fill="#2a2118"/><circle cx="6.5" cy="-1" r="2" fill="#2a2118"/>
 <path d="M-4.5 5 Q0 10 4.5 5" fill="none" stroke="#2a2118" stroke-width="1.8" stroke-linecap="round"/>
</g>""")

# ---------------------------------------------------------------- Oliver GPT (chatbot)
svg('oliver-gpt', """
<rect width="640" height="360" fill="#1f2a1c"/>
<rect x="150" y="20" width="340" height="340" rx="18" fill="#2b3827" stroke="#425138" stroke-width="3"/>
<circle cx="190" cy="60" r="20" fill="#ffb627"/><text x="190" y="68" text-anchor="middle" font-family="Courier New,monospace" font-weight="700" font-size="22" fill="#2a1d00">O</text>
<rect x="222" y="48" width="120" height="12" rx="6" fill="#eef0e2"/><rect x="222" y="66" width="60" height="8" rx="4" fill="#7bd66b"/>
<line x1="150" y1="98" x2="490" y2="98" stroke="#425138" stroke-width="3"/>
<rect x="172" y="118" width="210" height="44" rx="16" fill="#1f2a1c" stroke="#425138" stroke-width="2"/><rect x="188" y="134" width="150" height="10" rx="5" fill="#a9b49a"/>
<rect x="300" y="178" width="168" height="40" rx="16" fill="#e7ead6"/><rect x="316" y="193" width="120" height="10" rx="5" fill="#425138"/>
<rect x="172" y="234" width="240" height="44" rx="16" fill="#1f2a1c" stroke="#425138" stroke-width="2"/><rect x="188" y="250" width="180" height="10" rx="5" fill="#a9b49a"/>
<rect x="172" y="296" width="70" height="38" rx="16" fill="#1f2a1c" stroke="#425138" stroke-width="2"/>
<g fill="#ffb627"><circle cx="192" cy="315" r="5"/><circle cx="207" cy="315" r="5" opacity=".7"/><circle cx="222" cy="315" r="5" opacity=".4"/></g>""")

# ---------------------------------------------------------------- Super Oliver Grand Prix
road = ''
for i in range(28):
    y = 180 + i * 6.5
    p = (y - 180) / 180
    rw = 8 + p * 360
    stripe = (i // 2) % 2
    road += f'<rect x="0" y="{y:.1f}" width="640" height="7" fill="{"#2f9a40" if stripe else "#3ab04a"}"/>'
    road += f'<rect x="{320-rw*1.12:.1f}" y="{y:.1f}" width="{rw*2.24:.1f}" height="7" fill="{"#e03030" if stripe else "#fff"}"/>'
    road += f'<rect x="{320-rw:.1f}" y="{y:.1f}" width="{rw*2:.1f}" height="7" fill="{"#7a7a8a" if stripe else "#70707e"}"/>'
    if stripe: road += f'<rect x="{318-p*4:.1f}" y="{y:.1f}" width="{4+p*8:.1f}" height="7" fill="#f4f4a0"/>'
def car(cx, by, w, col):
    u = w / 20
    r = lambda a, b, cw, h, c: f'<rect x="{cx-w/2+a*u:.1f}" y="{by-13*u+b*u:.1f}" width="{cw*u:.1f}" height="{h*u:.1f}" fill="{c}"/>'
    return (r(0,11.6,20,1.4,'rgba(10,5,40,.45)') + r(2.6,2,14.8,6.2,'#0a0a14') + r(3.2,2.6,13.6,5.6,col) + r(4.4,3.8,11.2,4,'#0f1c2e')
      + r(-.2,7.4,20.4,5,'#0a0a14') + r(.4,7.8,19.2,3.8,col) + r(1.3,8.9,4,1.2,'#ff3020') + r(14.7,8.9,4,1.2,'#ff3020')
      + r(7.5,9.5,5,1.6,'#f4f0d8') + r(-.4,8.6,3.4,4.4,'#0a0a14') + r(17,8.6,3.4,4.4,'#0a0a14'))
svg('super-oliver-grand-prix', f"""
<rect width="640" height="180" fill="url(#gpSky)"/>
<circle cx="500" cy="60" r="30" fill="#fff6a0"/>
<g fill="#fff"><circle cx="110" cy="50" r="18"/><circle cx="134" cy="40" r="22"/><circle cx="158" cy="50" r="18"/><circle cx="330" cy="80" r="14"/><circle cx="348" cy="72" r="18"/><circle cx="366" cy="80" r="14"/></g>
<path d="M0 180 Q80 140 160 168 T320 160 T480 166 T640 150 V182 H0Z" fill="#2a9a48"/>
{road}
{car(250, 228, 70, '#ff4fb8')}{car(390, 250, 92, '#ffd020')}{car(300, 345, 210, '#2860e0')}
<rect width="640" height="360" fill="url(#scan)" opacity=".5"/>""",
"""<linearGradient id="gpSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2060d8"/><stop offset=".5" stop-color="#58a0ff"/><stop offset="1" stop-color="#b0daff"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".25"/></pattern>""")

# ---------------------------------------------------------------- Oliver Clicker
chk = ''.join(f'<rect x="{x}" y="{y}" width="24" height="24" fill="#000" opacity=".09"/>' for x in range(0, 640, 24) for y in range(0, 360, 24) if (x // 24 + y // 24) % 2 == 0)
crumbs = ''.join(f'<rect x="{x}" y="{y}" width="8" height="8" fill="#7a4a24"/>' for x, y in [(380,90),(410,120),(250,100),(230,140),(420,250),(220,240)])
svg('oliver-clicker', f"""
<rect width="640" height="360" fill="#d9b078"/>{chk}
<rect x="196" y="22" width="248" height="44" fill="#17100a" stroke="#2a1508" stroke-width="4"/>
<rect x="216" y="36" width="140" height="14" fill="#fff"/><rect x="366" y="36" width="58" height="14" fill="#ffd24a"/>
<g transform="translate(320 205)">
 <circle r="112" fill="#000" opacity=".25" transform="translate(8 8)"/>
 <circle r="112" fill="#c98a4b" stroke="#2a1508" stroke-width="8"/>
 <g fill="#5a3015"><rect x="-70" y="-60" width="18" height="18"/><rect x="40" y="-74" width="18" height="18"/><rect x="58" y="30" width="18" height="18"/><rect x="-80" y="34" width="18" height="18"/><rect x="-14" y="62" width="18" height="18"/></g>
 <rect x="-44" y="-30" width="26" height="26" fill="#fff" stroke="#2a1508" stroke-width="5"/><rect x="18" y="-30" width="26" height="26" fill="#fff" stroke="#2a1508" stroke-width="5"/>
 <rect x="-34" y="-20" width="12" height="12" fill="#2a1508"/><rect x="28" y="-20" width="12" height="12" fill="#2a1508"/>
 <rect x="-30" y="18" width="60" height="12" fill="#2a1508"/><rect x="-10" y="28" width="22" height="22" fill="#e0505a" stroke="#2a1508" stroke-width="4"/>
</g>
{crumbs}
<g font-family="monospace" font-weight="700" font-size="26" fill="#fff" stroke="#000" stroke-width="5" paint-order="stroke"><text x="470" y="130">+1</text><text x="140" y="190">+1</text></g>""")

# ---------------------------------------------------------------- Oliver Bros (generic fighters only)
svg('oliver-bros', """
<rect width="640" height="360" fill="url(#brosSky)"/>
<circle cx="530" cy="70" r="30" fill="#fff2a0"/>
<g fill="#fff" opacity=".85"><ellipse cx="120" cy="70" rx="48" ry="14"/><ellipse cx="150" cy="62" rx="30" ry="14"/><ellipse cx="380" cy="100" rx="40" ry="12"/></g>
<ellipse cx="110" cy="360" rx="230" ry="80" fill="#6cbf5a"/><ellipse cx="540" cy="370" rx="260" ry="90" fill="#6cbf5a"/>
<rect x="140" y="262" width="360" height="110" rx="6" fill="#8a5a2b"/><rect x="130" y="250" width="380" height="18" rx="6" fill="#4caf3a"/>
<rect x="170" y="180" width="94" height="10" rx="4" fill="#b98b4e"/><rect x="376" y="180" width="94" height="10" rx="4" fill="#b98b4e"/><rect x="273" y="118" width="94" height="10" rx="4" fill="#b98b4e"/>
<g transform="translate(250 250)">
 <line x1="-7" y1="-30" x2="-10" y2="-2" stroke="#1e4fa8" stroke-width="10" stroke-linecap="round"/><line x1="7" y1="-30" x2="12" y2="-2" stroke="#1e4fa8" stroke-width="10" stroke-linecap="round"/>
 <rect x="-17" y="-64" width="34" height="38" rx="9" fill="#3a8cff"/><circle cy="-76" r="13" fill="#f2c8a4"/><circle cx="4" cy="-78" r="2.5" fill="#111"/>
 <line x1="14" y1="-54" x2="40" y2="-58" stroke="#3a8cff" stroke-width="7" stroke-linecap="round"/><circle cx="44" cy="-58" r="7" fill="#f2c8a4"/>
</g>
<g transform="translate(400 232) rotate(-18)">
 <line x1="-7" y1="-30" x2="-14" y2="-4" stroke="#a8243a" stroke-width="10" stroke-linecap="round"/><line x1="7" y1="-30" x2="8" y2="-2" stroke="#a8243a" stroke-width="10" stroke-linecap="round"/>
 <rect x="-17" y="-64" width="34" height="38" rx="9" fill="#ff4a5e"/><circle cy="-76" r="13" fill="#e8b48c"/><circle cx="-4" cy="-78" r="2.5" fill="#111"/>
</g>
<g fill="#fff3c0"><circle cx="300" cy="190" r="5"/><circle cx="318" cy="176" r="4"/><circle cx="296" cy="168" r="3"/><circle cx="324" cy="198" r="3"/></g>
<path d="M290 176 l14 -10 l-2 12 l16 -2 l-12 10 l10 10 l-16 -2 l-4 14 l-6 -14 l-14 4 l8 -12z" fill="#ffd23f" stroke="#e8412a" stroke-width="3"/>
<g font-family="monospace" font-weight="700"><rect x="20" y="300" width="96" height="44" fill="#000" stroke="#3a8cff" stroke-width="4"/><text x="32" y="335" font-size="28" fill="#fff">32%</text>
<rect x="524" y="300" width="96" height="44" fill="#000" stroke="#ff4a5e" stroke-width="4"/><text x="534" y="335" font-size="28" fill="#ff9a8a">118%</text></g>""",
"""<linearGradient id="brosSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58b4ff"/><stop offset="1" stop-color="#d8f0ff"/></linearGradient>""")

# ---------------------------------------------------------------- No, I'm Not an Oliver
svg('no-im-not-an-oliver', """
<rect width="640" height="360" fill="#0c0a10"/>
<rect x="190" y="30" width="260" height="330" fill="#241b16"/>
<rect x="210" y="50" width="220" height="310" fill="#3a2a1e"/>
<rect x="250" y="80" width="140" height="120" fill="#0a0a12" stroke="#1a1410" stroke-width="10"/>
<g>
 <path d="M262 200 Q262 120 320 116 Q378 120 378 200Z" fill="#3a3346"/>
 <path d="M272 132 L262 96 L292 118Z M368 132 L378 96 L348 118Z" fill="#3a3346"/>
 <ellipse cx="298" cy="150" rx="12" ry="9" fill="#d9f25a"/><ellipse cx="342" cy="150" rx="12" ry="9" fill="#d9f25a"/>
 <rect x="296" y="142" width="4" height="16" rx="2" fill="#0a0a12"/><rect x="340" y="142" width="4" height="16" rx="2" fill="#0a0a12"/>
 <path d="M296 176 Q320 190 344 176" fill="none" stroke="#e9e2d6" stroke-width="3"/>
 <path d="M302 178 l4 8 l4 -7 M330 178 l4 8 l4 -8" fill="#e9e2d6"/>
</g>
<rect x="250" y="80" width="140" height="120" fill="url(#glass)"/>
<line x1="320" y1="80" x2="320" y2="200" stroke="#1a1410" stroke-width="6"/>
<circle cx="404" cy="236" r="10" fill="#c9a23f"/><rect x="396" y="236" width="16" height="22" rx="3" fill="#8a6a2a"/>
<path d="M0 360 L190 290 L190 360Z M640 360 L450 290 L450 360Z" fill="#050407"/>
<path d="M90 360 L250 140 L390 140 L560 360Z" fill="#fff3c0" opacity=".06"/>
<rect width="640" height="360" fill="url(#vig2)"/>""",
"""<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="vig2" cx=".5" cy=".45" r=".7"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>""")

# ---------------------------------------------------------------- Hearthside (life sim)
svg('hearthside', """
<rect width="640" height="360" fill="url(#hsSky)"/>
<circle cx="120" cy="80" r="30" fill="#ffe9b8" opacity=".9"/>
<g fill="#fff" opacity=".5"><ellipse cx="470" cy="60" rx="50" ry="12"/><ellipse cx="500" cy="52" rx="30" ry="11"/></g>
<path d="M0 250 Q160 230 320 244 T640 236 V360 H0Z" fill="#4ca86b"/>
<path d="M0 290 Q200 270 640 288 V360 H0Z" fill="#3f9a5c"/>
<g fill="#2f7a48"><circle cx="70" cy="226" r="34"/><circle cx="100" cy="214" r="26"/><circle cx="580" cy="222" r="36"/><circle cx="552" cy="234" r="24"/></g>
<rect x="80" y="230" width="10" height="34" fill="#5a3e2a"/><rect x="574" y="236" width="10" height="34" fill="#5a3e2a"/>
<rect x="196" y="160" width="260" height="120" fill="#e8d5b7"/>
<rect x="196" y="270" width="260" height="10" fill="#c9a87a"/>
<polygon points="178,166 326,82 474,166" fill="#c94c4c"/><polygon points="178,166 326,82 474,166 462,166 326,94 190,166" fill="#a83c3c"/>
<rect x="380" y="92" width="26" height="50" fill="#6b4f3a"/><rect x="376" y="88" width="34" height="8" fill="#5a3e2a"/>
<g fill="#f4f4f4" opacity=".55"><circle cx="394" cy="74" r="9"/><circle cx="404" cy="58" r="11"/><circle cx="398" cy="38" r="13"/></g>
<path d="M326 116 c-6 -10 -22 -6 -18 6 c2 8 18 16 18 16 s16 -8 18 -16 c4 -12 -12 -16 -18 -6z" fill="#e0b84a"/>
<g><rect x="222" y="184" width="56" height="46" fill="#ffd77a"/><rect x="222" y="184" width="56" height="46" fill="url(#warm)"/><path d="M250 184 v46 M222 207 h56" stroke="#e8d5b7" stroke-width="5"/>
<rect x="372" y="184" width="56" height="46" fill="#ffd77a"/><rect x="372" y="184" width="56" height="46" fill="url(#warm)"/><path d="M400 184 v46 M372 207 h56" stroke="#e8d5b7" stroke-width="5"/></g>
<rect x="302" y="206" width="48" height="74" rx="4" fill="#6b4f3a"/><circle cx="340" cy="246" r="3.5" fill="#e0b84a"/>
<rect x="296" y="280" width="60" height="8" fill="#c9a87a"/>
<path d="M314 288 Q326 330 300 360 H352 Q330 330 338 288Z" fill="#c9a87a"/>
<g fill="#f2a7b8"><circle cx="216" cy="272" r="6"/><circle cx="232" cy="268" r="6"/><circle cx="420" cy="270" r="6"/><circle cx="436" cy="272" r="6"/></g>
<g fill="#4ca86b"><circle cx="224" cy="276" r="7"/><circle cx="428" cy="276" r="7"/></g>
<g transform="translate(480 296)"><circle cy="-46" r="9" fill="#f2c8a4"/><path d="M-9 -50 q9 -12 18 0" fill="#5a3e2a"/><rect x="-10" y="-36" width="20" height="26" rx="6" fill="#4a8fd8"/><rect x="-8" y="-12" width="7" height="18" fill="#2f2f38"/><rect x="1" y="-12" width="7" height="18" fill="#2f2f38"/></g>
<g transform="translate(510 300)"><circle cy="-40" r="8" fill="#c9926a"/><path d="M-9 -42 q9 -16 18 0 v8 h-18z" fill="#2f2f38"/><rect x="-9" y="-31" width="18" height="24" rx="6" fill="#e07a9a"/><rect x="-7" y="-9" width="6" height="15" fill="#5a3e2a"/><rect x="1" y="-9" width="6" height="15" fill="#5a3e2a"/></g>
<path d="M495 248 c-3 -5 -11 -3 -9 3 c1 4 9 8 9 8 s8 -4 9 -8 c2 -6 -6 -8 -9 -3z" fill="#c94c4c"/>""",
"""<linearGradient id="hsSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5aa8"/><stop offset=".55" stop-color="#f2a7b8"/><stop offset="1" stop-color="#ffd8a0"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#fff2c4" stop-opacity=".8"/><stop offset="1" stop-color="#f0a040" stop-opacity=".3"/></radialGradient>""")

# ---------------------------------------------------------------- Need for Speed Oliver (top-down night street racing; no brand art)
def tcar(x, y, ang, L, W, col, stripe=None, cop=False):
    out = f'<g transform="translate({x} {y}) rotate({ang})">'
    out += f'<rect x="{-L/2+3}" y="{-W/2+4}" width="{L}" height="{W}" rx="3" fill="#000" opacity=".5"/>'
    out += f'<rect x="{-L/2-2}" y="{-W/2-1}" width="9" height="{W+2}" fill="#0b0b0b"/><rect x="{L/2-11}" y="{-W/2-1}" width="9" height="{W+2}" fill="#0b0b0b"/>'
    out += f'<path d="M{L/2} {-W/2+5} L{L/2-6} {-W/2} L{-L/2+3} {-W/2} L{-L/2} {-W/2+3} L{-L/2} {W/2-3} L{-L/2+3} {W/2} L{L/2-6} {W/2} L{L/2} {W/2-5}Z" fill="{col}" stroke="#000" stroke-width="1.2"/>'
    if stripe: out += f'<rect x="{-L/2}" y="-3" width="{L}" height="6" fill="{stripe}"/>'
    out += f'<rect x="{L*0.02}" y="{-W*0.36}" width="{L*0.15}" height="{W*0.72}" fill="#0f1c2e"/><rect x="{-L*0.28}" y="{-W*0.34}" width="{L*0.09}" height="{W*0.68}" fill="#0f1c2e"/>'
    out += f'<rect x="{L/2-2}" y="{-W/2+2}" width="2" height="4" fill="#fff6d0"/><rect x="{L/2-2}" y="{W/2-6}" width="2" height="4" fill="#fff6d0"/>'
    out += f'<rect x="{-L/2}" y="{-W/2+2}" width="2" height="4" fill="#ff3030"/><rect x="{-L/2}" y="{W/2-6}" width="2" height="4" fill="#ff3030"/>'
    if cop: out += '<rect x="-3" y="-8" width="5" height="7" fill="#ff3a3a"/><rect x="-3" y="1" width="5" height="7" fill="#3a7bff"/>'
    return out + '</g>'
beam = lambda x, y, ang: f'<g transform="translate({x} {y}) rotate({ang})"><path d="M24 -8 L210 -70 L210 70 L24 8Z" fill="url(#beamG)"/></g>'
blds = ''
for (x, y, w, h, c) in [(0,0,190,110,'#1b2236'),(250,0,150,110,'#1f1d33'),(460,0,180,110,'#16252e'),(0,230,190,130,'#232331'),(250,230,150,130,'#1a2030'),(460,230,180,130,'#1b2236')]:
    blds += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
    blds += ''.join(f'<rect x="{x+14+(k*37)%(w-30)}" y="{y+16+(k*23)%(h-30)}" width="7" height="7" fill="{"#ffdc8c" if k%2 else "#78c8ff"}" opacity=".35"/>' for k in range(6))
svg('need-for-speed-oliver', f"""
<rect width="640" height="360" fill="#0a1214"/>
{blds}
<rect x="0" y="110" width="640" height="120" fill="#2a2b31"/>
<rect x="190" y="0" width="60" height="360" fill="#2a2b31"/><rect x="400" y="0" width="60" height="360" fill="#2a2b31"/>
<g fill="#d9a63a"><rect x="0" y="166" width="640" height="3"/><rect x="0" y="172" width="640" height="3"/></g>
<g fill="#fff" opacity=".28"><rect x="0" y="116" width="640" height="2"/><rect x="0" y="222" width="640" height="2"/></g>
<g stroke="#ff2bd6" stroke-width="3" opacity=".8"><line x1="0" y1="108" x2="190" y2="108"/><line x1="460" y1="232" x2="640" y2="232"/></g>
<g stroke="#00e5ff" stroke-width="3" opacity=".7"><line x1="250" y1="108" x2="400" y2="108"/></g>
<g stroke="#0d0d0d" stroke-width="4" stroke-linecap="round" opacity=".85"><path d="M60 196 Q160 196 230 150"/><path d="M60 208 Q170 208 240 160"/></g>
<g fill="#bebec3" opacity=".22"><circle cx="70" cy="200" r="16"/><circle cx="110" cy="198" r="22"/><circle cx="150" cy="190" r="18"/></g>
{beam(380,140,-4)}{beam(250,198,-28)}{beam(120,140,0)}
<ellipse cx="380" cy="140" rx="40" ry="18" fill="#ff7a1a" opacity=".35"/>
{tcar(380,140,-4,62,30,'#ff7a1a','#111')}
{tcar(250,198,-28,58,28,'#2f7dff')}
{tcar(120,140,0,60,29,'#eeeeee',None,True)}
<circle cx="120" cy="140" r="60" fill="url(#copG)"/>
<g fill="#ff7a1a"><rect x="560" y="122" width="8" height="8"/><rect x="560" y="138" width="8" height="8"/><rect x="560" y="154" width="8" height="8"/><rect x="560" y="170" width="8" height="8"/><rect x="560" y="186" width="8" height="8"/><rect x="560" y="202" width="8" height="8"/></g>
<g fill="#fff"><rect x="568" y="122" width="8" height="8"/><rect x="568" y="138" width="8" height="8"/><rect x="568" y="154" width="8" height="8"/><rect x="568" y="170" width="8" height="8"/><rect x="568" y="186" width="8" height="8"/><rect x="568" y="202" width="8" height="8"/></g>
<g fill="#fff"><rect x="560" y="130" width="8" height="8"/><rect x="560" y="146" width="8" height="8"/><rect x="560" y="162" width="8" height="8"/><rect x="560" y="178" width="8" height="8"/><rect x="560" y="194" width="8" height="8"/></g>
<g fill="#111"><rect x="568" y="130" width="8" height="8"/><rect x="568" y="146" width="8" height="8"/><rect x="568" y="162" width="8" height="8"/><rect x="568" y="178" width="8" height="8"/><rect x="568" y="194" width="8" height="8"/></g>
<rect width="640" height="360" fill="url(#nfsVig)"/>
<rect width="640" height="360" fill="#968760" opacity=".12" style="mix-blend-mode:soft-light"/>""",
"""<linearGradient id="beamG" x1="0" x2="1"><stop offset="0" stop-color="#fff0c8" stop-opacity=".35"/><stop offset="1" stop-color="#fff0c8" stop-opacity="0"/></linearGradient>
<radialGradient id="copG"><stop offset="0" stop-color="#ff2828" stop-opacity=".3"/><stop offset="1" stop-color="#2a5aff" stop-opacity="0"/></radialGradient>
<radialGradient id="nfsVig" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#080602" stop-opacity=".7"/></radialGradient>""")

# ---------------------------------------------------------------- Bro Theft Wars (low-poly sandbox city, bro in shades, cops)
def star(cx, cy, r, fill):
    import math
    pts = ' '.join(f'{cx+math.cos(-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45):.1f},{cy+math.sin(-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}" stroke="#111" stroke-width="2.5"/>'
svg('bro-theft-wars', f"""
<rect width="640" height="360" fill="url(#btSky)"/>
<circle cx="110" cy="70" r="34" fill="#fff3b0"/>
<g>
 <polygon points="0,250 0,120 70,110 70,250" fill="#7a8fb0"/><polygon points="70,250 70,110 96,120 96,250" fill="#5d7096"/>
 <polygon points="120,250 120,80 200,70 200,250" fill="#9aa9c4"/><polygon points="200,250 200,70 226,82 226,250" fill="#7586a6"/>
 <polygon points="440,250 440,96 520,86 520,250" fill="#8a9cbc"/><polygon points="520,250 520,86 548,98 548,250" fill="#6a7c9e"/>
 <polygon points="560,250 560,140 640,132 640,250" fill="#a3b0c8"/>
 <g fill="#ffe7a0" opacity=".6">{''.join(f'<rect x="{x}" y="{y}" width="9" height="11"/>' for x in (132,152,172,452,472,492) for y in (100,124,148,172,196))}</g>
</g>
<rect x="250" y="150" width="120" height="100" fill="#e8c27a"/><polygon points="244,150 310,118 376,150" fill="#c9503a"/>
<rect x="262" y="166" width="96" height="22" fill="#2f2f38"/><text x="310" y="183" text-anchor="middle" font-family="Arial Black,Impact,sans-serif" font-size="15" fill="#ffd21a">BRO MART</text>
<rect x="290" y="205" width="40" height="45" fill="#4a6fa0"/>
<polygon points="0,250 640,250 640,360 0,360" fill="#3c3d44"/>
<polygon points="0,244 640,244 640,256 0,256" fill="#9a9ca3"/>
<g fill="#e8e8e8">{''.join(f'<rect x="{x}" y="300" width="40" height="6"/>' for x in range(10, 640, 80))}</g>
<g transform="translate(470 296)">
 <polygon points="-90,0 -82,-26 -40,-30 -20,-52 40,-52 60,-30 92,-24 96,0" fill="#e6402e"/>
 <polygon points="-16,-30 -2,-48 36,-48 52,-30" fill="#1b2638"/><line x1="18" y1="-48" x2="18" y2="-30" stroke="#e6402e" stroke-width="4"/>
 <polygon points="-90,0 96,0 92,8 -86,8" fill="#a82a1e"/>
 <circle cx="-52" cy="8" r="15" fill="#151515"/><circle cx="-52" cy="8" r="6" fill="#bbb"/><circle cx="60" cy="8" r="15" fill="#151515"/><circle cx="60" cy="8" r="6" fill="#bbb"/>
 <rect x="88" y="-20" width="8" height="7" fill="#fff6c8"/>
</g>
<g transform="translate(200 300)">
 <ellipse cx="0" cy="4" rx="34" ry="7" fill="#000" opacity=".3"/>
 <rect x="-15" y="-36" width="12" height="38" fill="#2f4a7a"/><rect x="3" y="-36" width="12" height="38" fill="#2f4a7a"/>
 <rect x="-17" y="0" width="16" height="6" fill="#f2f2f2"/><rect x="1" y="0" width="16" height="6" fill="#f2f2f2"/>
 <polygon points="-22,-92 22,-92 26,-36 -26,-36" fill="#f2a43a"/>
 <rect x="-34" y="-90" width="12" height="42" fill="#f2a43a" transform="rotate(14 -28 -90)"/>
 <rect x="22" y="-90" width="12" height="40" fill="#f2a43a" transform="rotate(-50 28 -90)"/>
 <rect x="-14" y="-124" width="28" height="32" rx="3" fill="#e0b48a"/>
 <rect x="-16" y="-130" width="32" height="10" fill="#4a2f1c"/>
 <rect x="-15" y="-114" width="30" height="8" fill="#111"/><rect x="-13" y="-113" width="9" height="5" fill="#3a6aff" opacity=".5"/>
 <rect x="-6" y="-100" width="12" height="3" fill="#7a3a2a"/>
</g>
<g transform="translate(500 70) rotate(-8)">
 <ellipse cx="0" cy="0" rx="46" ry="18" fill="#1d2433"/><polygon points="-40,-4 -110,-2 -110,4 -40,6" fill="#1d2433"/><rect x="-114" y="-14" width="6" height="22" fill="#1d2433"/>
 <ellipse cx="18" cy="-2" rx="18" ry="10" fill="#8fc8ff" opacity=".7"/><rect x="-18" y="-4" width="26" height="6" fill="#fff"/>
 <line x1="-80" y1="-24" x2="80" y2="-20" stroke="#aaa" stroke-width="3"/><rect x="-3" y="-24" width="6" height="8" fill="#555"/>
 <line x1="-30" y1="20" x2="30" y2="20" stroke="#555" stroke-width="3"/>
 <circle cx="-8" cy="14" r="4" fill="#ff3030"/><circle cx="6" cy="14" r="4" fill="#3a6aff"/>
</g>
<path d="M500 90 L420 250 L580 250Z" fill="#fffbe0" opacity=".12"/>
<g transform="translate(476 24)">{''.join(star(i*34, 0, 13, '#fff' if i < 4 else 'rgba(0,0,0,.35)') for i in range(5))}</g>""",
"""<linearGradient id="btSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f9be8"/><stop offset="1" stop-color="#cfe6fb"/></linearGradient>""")

# ---------------------------------------------------------------- Olive Kart (olive mascot in a kart)
def kart(x, y, sc, body, driver_fruit, accent):
    return f"""<g transform="translate({x} {y}) scale({sc})">
 <ellipse cx="0" cy="34" rx="78" ry="12" fill="#000" opacity=".25"/>
 <rect x="-74" y="2" width="30" height="34" rx="8" fill="#161616"/><rect x="44" y="2" width="30" height="34" rx="8" fill="#161616"/>
 <rect x="-68" y="10" width="18" height="18" rx="4" fill="#9a9aa3"/><rect x="50" y="10" width="18" height="18" rx="4" fill="#9a9aa3"/>
 <path d="M-56 18 L-50 -6 L50 -6 L56 18 Q0 30 -56 18Z" fill="{body}" stroke="#111" stroke-width="3"/>
 <path d="M-40 -6 L-30 -22 L30 -22 L40 -6Z" fill="{accent}" stroke="#111" stroke-width="3"/>
 <rect x="-62" y="-34" width="124" height="10" rx="4" fill="{body}" stroke="#111" stroke-width="3"/>
 <rect x="-48" y="-26" width="8" height="12" fill="#333"/><rect x="40" y="-26" width="8" height="12" fill="#333"/>
 <ellipse cx="0" cy="-48" rx="24" ry="28" fill="{driver_fruit}" stroke="#111" stroke-width="3"/>
 <circle cx="0" cy="-72" r="7" fill="#e0372e" stroke="#111" stroke-width="2.5"/>
 <circle cx="-9" cy="-50" r="7" fill="#fff" stroke="#111" stroke-width="2"/><circle cx="9" cy="-50" r="7" fill="#fff" stroke="#111" stroke-width="2"/>
 <circle cx="-7" cy="-49" r="3" fill="#111"/><circle cx="11" cy="-49" r="3" fill="#111"/>
 <path d="M-8 -36 Q0 -30 8 -36" fill="none" stroke="#111" stroke-width="2.5" stroke-linecap="round"/>
 <rect x="-20" y="-28" width="40" height="7" rx="3" fill="#111"/>
 <circle cx="-36" cy="22" r="5" fill="#ff5030"/><circle cx="36" cy="22" r="5" fill="#ff5030"/>
</g>"""
svg('olive-kart', f"""
<rect width="640" height="360" fill="url(#okSky)"/>
<g fill="#fff"><ellipse cx="110" cy="60" rx="50" ry="16"/><ellipse cx="140" cy="50" rx="34" ry="16"/><ellipse cx="480" cy="44" rx="44" ry="14"/><ellipse cx="510" cy="36" rx="28" ry="13"/></g>
<path d="M0 170 Q100 120 210 150 T420 140 T640 130 V200 H0Z" fill="#6cc16a"/>
<path d="M0 200 Q160 170 320 190 T640 180 V360 H0Z" fill="#4fae55"/>
<g fill="#2f8a3a"><circle cx="60" cy="168" r="18"/><circle cx="80" cy="160" r="14"/><circle cx="580" cy="150" r="18"/><circle cx="600" cy="158" r="14"/></g>
<path d="M150 360 C230 280 300 230 330 196 C350 176 400 170 470 172 L520 176 C440 180 390 194 372 214 C340 250 320 300 300 360Z" fill="#6c6a78"/>
<path d="M150 360 C230 280 300 230 330 196 C350 176 400 170 470 172" fill="none" stroke="url(#curb)" stroke-width="10"/>
<path d="M300 360 C320 300 340 250 372 214 C390 194 440 180 520 176" fill="none" stroke="url(#curb)" stroke-width="10"/>
<g stroke="#f4f4a0" stroke-width="4" stroke-dasharray="16 16" fill="none"><path d="M225 360 C275 290 320 240 352 205 C372 186 420 176 495 174"/></g>
<rect x="456" y="96" width="6" height="80" fill="#555"/><rect x="560" y="92" width="6" height="84" fill="#555"/>
<rect x="456" y="92" width="110" height="22" fill="#fff"/>
<g fill="#111">{''.join(f'<rect x="{456+i*11}" y="{92 + (i%2)*11}" width="11" height="11"/>' for i in range(10))}</g>
{kart(400, 196, .55, '#2f7dff', '#8db83a', '#ffd21a')}
{kart(250, 270, 1.05, '#e6402e', '#8db83a', '#ffd21a')}
<g fill="#fff" opacity=".7"><rect x="110" y="250" width="40" height="5" rx="2"/><rect x="96" y="268" width="50" height="5" rx="2"/><rect x="120" y="286" width="30" height="5" rx="2"/></g>
<g fill="#d9d4c0" opacity=".7"><circle cx="160" cy="308" r="12"/><circle cx="140" cy="300" r="9"/></g>""",
"""<linearGradient id="okSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f9aff"/><stop offset="1" stop-color="#bfe4ff"/></linearGradient>
<pattern id="curbP" width="20" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#e6402e"/><rect x="10" width="10" height="10" fill="#fff"/></pattern>
<linearGradient id="curb"><stop offset="0" stop-color="#e6402e"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#e6402e"/></linearGradient>""")

# ---------------------------------------------------------------- OliveKombat LLV (arcade street brawler)
import math
burst = ' '.join(f'{390+math.cos(i*math.pi/9)*(70 if i%2==0 else 38):.0f},{130+math.sin(i*math.pi/9)*(54 if i%2==0 else 30):.0f}' for i in range(18))
svg('olivekombat-llv', f"""
<rect width="640" height="360" fill="url(#kbSky)"/>
<g fill="#24163a">
 <rect x="0" y="90" width="120" height="170"/><rect x="120" y="60" width="90" height="200"/><rect x="460" y="70" width="100" height="190"/><rect x="560" y="110" width="80" height="150"/>
</g>
<g fill="#ffd040" opacity=".55">{''.join(f'<rect x="{x}" y="{y}" width="10" height="12"/>' for x in (18,48,84,136,168,478,512,580,606) for y in (110,140,170,200))}</g>
<rect x="138" y="76" width="56" height="22" fill="#e060ff"/><text x="166" y="92" text-anchor="middle" font-family="Impact,Arial Black,sans-serif" font-size="15" fill="#1a1a1a">LLV</text>
<rect x="478" y="86" width="64" height="20" fill="#80ff80"/><text x="510" y="101" text-anchor="middle" font-family="Impact,Arial Black,sans-serif" font-size="13" fill="#1a1a1a">ARCADE</text>
<rect x="0" y="258" width="640" height="102" fill="#3a3a3a"/><rect x="0" y="254" width="640" height="8" fill="#6a6a6a"/>
<g stroke="#2a2a2a" stroke-width="2">{''.join(f'<line x1="{x}" y1="262" x2="{x-60}" y2="360"/>' for x in range(40, 720, 90))}</g>
<g transform="translate(210 270)">
 <ellipse cx="0" cy="0" rx="50" ry="9" fill="#000" opacity=".35"/>
 <rect x="-22" y="-56" width="16" height="56" fill="#1a1a1a"/><rect x="8" y="-56" width="16" height="50" fill="#1a1a1a" transform="rotate(-24 16 -56)"/>
 <rect x="-26" y="-6" width="22" height="8" fill="#e8e8e8"/>
 <ellipse cx="0" cy="-102" rx="40" ry="50" fill="#8db83a" stroke="#101010" stroke-width="4"/>
 <circle cx="0" cy="-150" r="10" fill="#e0372e" stroke="#101010" stroke-width="3"/>
 <rect x="-34" y="-128" width="68" height="10" fill="#e060ff"/><path d="M-34 -124 l-22 -6 l4 10z" fill="#e060ff"/>
 <circle cx="-12" cy="-104" r="9" fill="#fff" stroke="#101010" stroke-width="2.5"/><circle cx="14" cy="-104" r="9" fill="#fff" stroke="#101010" stroke-width="2.5"/>
 <circle cx="-9" cy="-103" r="4" fill="#101010"/><circle cx="17" cy="-103" r="4" fill="#101010"/>
 <path d="M-22 -116 l14 5 M24 -116 l-14 5" stroke="#101010" stroke-width="4" stroke-linecap="round"/>
 <path d="M-8 -82 Q4 -88 14 -82" stroke="#101010" stroke-width="3" fill="none" stroke-linecap="round"/>
 <line x1="34" y1="-96" x2="120" y2="-110" stroke="#8db83a" stroke-width="14" stroke-linecap="round"/>
 <circle cx="128" cy="-111" r="15" fill="#ffd040" stroke="#101010" stroke-width="3"/>
 <line x1="-36" y1="-92" x2="-60" y2="-66" stroke="#8db83a" stroke-width="12" stroke-linecap="round"/><circle cx="-62" cy="-62" r="11" fill="#ffd040" stroke="#101010" stroke-width="3"/>
</g>
<g transform="translate(470 272) rotate(10)">
 <ellipse cx="0" cy="0" rx="62" ry="10" fill="#000" opacity=".35"/>
 <rect x="-30" y="-60" width="22" height="60" fill="#3a2a52"/><rect x="10" y="-60" width="22" height="60" fill="#3a2a52"/>
 <rect x="-52" y="-196" width="104" height="144" rx="46" fill="#4f8a2a" stroke="#101010" stroke-width="4"/>
 <g fill="#3a6a1e">{''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in [(-30,-170),(20,-150),(-20,-110),(28,-96),(-36,-80),(10,-180)])}</g>
 <circle cx="-14" cy="-150" r="10" fill="#fff" stroke="#101010" stroke-width="2.5"/><circle cx="16" cy="-150" r="10" fill="#fff" stroke="#101010" stroke-width="2.5"/>
 <path d="M-20 -146 l12 -4 M10 -150 l12 4" stroke="#101010" stroke-width="3"/>
 <circle cx="-12" cy="-146" r="3" fill="#101010"/><circle cx="18" cy="-146" r="3" fill="#101010"/>
 <path d="M-18 -120 Q0 -110 18 -120" stroke="#101010" stroke-width="4" fill="none"/>
 <line x1="-52" y1="-130" x2="-84" y2="-110" stroke="#4f8a2a" stroke-width="18" stroke-linecap="round"/>
 <line x1="52" y1="-130" x2="80" y2="-96" stroke="#4f8a2a" stroke-width="18" stroke-linecap="round"/>
</g>
<polygon points="{burst}" fill="#ffd040" stroke="#101010" stroke-width="4"/>
<text x="390" y="142" text-anchor="middle" font-family="Impact,Arial Black,sans-serif" font-size="32" fill="#e060ff" stroke="#101010" stroke-width="2" transform="rotate(-8 390 130)">POW!</text>
<g font-family="Impact,Arial Black,sans-serif"><rect x="16" y="14" width="230" height="16" fill="#101010"/><rect x="18" y="16" width="190" height="12" fill="#80ff80"/>
<rect x="394" y="14" width="230" height="16" fill="#101010"/><rect x="460" y="16" width="162" height="12" fill="#ffd040"/>
<text x="320" y="32" text-anchor="middle" font-size="26" fill="#fff" stroke="#101010" stroke-width="1.5">KO</text></g>""",
"""<linearGradient id="kbSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1036"/><stop offset=".6" stop-color="#7a2a7a"/><stop offset="1" stop-color="#ff8a50"/></linearGradient>""")

print('covers written to', os.path.abspath(OUT))
