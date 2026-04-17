from pathlib import Path

out = Path('design_outputs')
out.mkdir(exist_ok=True)

options = [
    {
        'name':'neo_blue','bg1':'#0B1220','bg2':'#13233F','acc1':'#22D3EE','acc2':'#2563EB','text':'#EAF2FF'
    },
    {
        'name':'cyber_indigo','bg1':'#0A0A23','bg2':'#1E1B4B','acc1':'#38BDF8','acc2':'#8B5CF6','text':'#F1F5FF'
    },
    {
        'name':'teal_graphite','bg1':'#0F172A','bg2':'#1E293B','acc1':'#14B8A6','acc2':'#38BDF8','text':'#E2E8F0'
    },
]


def linkedin_svg(o):
    return f'''<svg width="1584" height="396" viewBox="0 0 1584 396" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{o['bg1']}"/>
      <stop offset="100%" stop-color="{o['bg2']}"/>
    </linearGradient>
    <radialGradient id="glow" cx="20%" cy="50%" r="60%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="zgrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{o['acc1']}"/>
      <stop offset="100%" stop-color="{o['acc2']}"/>
    </linearGradient>
  </defs>
  <rect width="1584" height="396" fill="url(#bg)"/>
  <rect width="1584" height="396" fill="url(#glow)"/>

  <path d="M0 70 C220 20, 440 120, 700 80 C980 30, 1200 110, 1584 70 L1584 0 L0 0 Z" fill="#FFFFFF" fill-opacity="0.05"/>
  <path d="M0 360 C240 300, 470 390, 800 340 C1080 300, 1300 370, 1584 330 L1584 396 L0 396 Z" fill="#FFFFFF" fill-opacity="0.04"/>

  <line x1="220" y1="-20" x2="680" y2="396" stroke="#EEF3FF" stroke-width="4" opacity="0.9"/>
  <line x1="560" y1="396" x2="930" y2="80" stroke="#EEF3FF" stroke-width="4" opacity="0.9"/>
  <line x1="870" y1="-10" x2="1215" y2="335" stroke="#EEF3FF" stroke-width="4" opacity="0.8"/>

  <g stroke="url(#zgrad)" stroke-width="24" stroke-linecap="round" fill="none" transform="translate(470,95)">
    <line x1="10" y1="0" x2="225" y2="0"/>
    <line x1="225" y1="0" x2="25" y2="220"/>
    <line x1="25" y1="220" x2="250" y2="220"/>
  </g>

  <text x="980" y="86" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-weight="700" font-size="70">Ali <tspan fill="{o['acc1']}">Zain</tspan></text>
  <text x="980" y="132" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="32">Founder &amp; CEO • Digital Creative Expert</text>

  <text x="980" y="200" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="50" font-weight="700">4+</text>
  <text x="980" y="228" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="22">Years Experience</text>
  <text x="1160" y="200" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="50" font-weight="700">300+</text>
  <text x="1160" y="228" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="22">Projects Delivered</text>
  <text x="1388" y="200" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="50" font-weight="700">4</text>
  <text x="1338" y="228" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="22">Countries Served</text>

  <g font-family="Inter,Segoe UI,Arial,sans-serif" font-size="17" font-weight="600" fill="{o['text']}">
    <rect x="920" y="262" rx="18" ry="18" width="200" height="40" fill="#AAB6D933" stroke="{o['acc1']}" stroke-width="3"/><text x="950" y="288">Web Development</text>
    <rect x="1130" y="262" rx="18" ry="18" width="200" height="40" fill="#AAB6D933" stroke="{o['acc1']}" stroke-width="3"/><text x="1165" y="288">Brand Identity</text>
    <rect x="1340" y="262" rx="18" ry="18" width="200" height="40" fill="#AAB6D933" stroke="{o['acc1']}" stroke-width="3"/><text x="1386" y="288">UI/UX Design</text>
    <rect x="1025" y="312" rx="18" ry="18" width="200" height="40" fill="#AAB6D933" stroke="{o['acc1']}" stroke-width="3"/><text x="1100" y="338">SEO</text>
    <rect x="1235" y="312" rx="18" ry="18" width="230" height="40" fill="#AAB6D933" stroke="{o['acc1']}" stroke-width="3"/><text x="1266" y="338">Social Media Marketing</text>
  </g>

  <text x="630" y="350" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="38" font-weight="600">zainexo.com</text>
</svg>'''


def agency_svg(o):
    return f'''<svg width="1128" height="191" viewBox="0 0 1128 191" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{o['bg1']}"/>
      <stop offset="100%" stop-color="{o['bg2']}"/>
    </linearGradient>
    <linearGradient id="zgrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{o['acc1']}"/>
      <stop offset="100%" stop-color="{o['acc2']}"/>
    </linearGradient>
  </defs>
  <rect width="1128" height="191" fill="url(#bg)"/>
  <path d="M0 60 C170 20, 300 80, 430 50 C560 20, 700 70, 1128 40 L1128 0 L0 0 Z" fill="#FFFFFF" fill-opacity="0.05"/>

  <line x1="170" y1="-10" x2="355" y2="196" stroke="#EEF3FF" stroke-width="3" opacity="0.9"/>
  <line x1="380" y1="196" x2="560" y2="30" stroke="#EEF3FF" stroke-width="3" opacity="0.9"/>

  <g stroke="url(#zgrad)" stroke-width="14" stroke-linecap="round" fill="none" transform="translate(430,36)">
    <line x1="0" y1="0" x2="132" y2="0"/>
    <line x1="132" y1="0" x2="15" y2="120"/>
    <line x1="15" y1="120" x2="146" y2="120"/>
  </g>

  <text x="620" y="95" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="54" font-weight="700">ZAINEXO</text>
  <text x="620" y="140" fill="{o['text']}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="28" letter-spacing="5">DIGITAL AGENCY</text>
</svg>'''


def profile_ring_svg(o):
    return f'''<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{o['acc1']}"/>
      <stop offset="100%" stop-color="{o['acc2']}"/>
    </linearGradient>
  </defs>
  <circle cx="540" cy="540" r="515" fill="none" stroke="url(#ring)" stroke-width="34"/>
  <circle cx="540" cy="540" r="470" fill="none" stroke="#FFFFFF" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="5 12"/>
  <circle cx="540" cy="540" r="420" fill="none" stroke="#000000" stroke-opacity="0.22" stroke-width="1"/>
</svg>'''

for opt in options:
    (out / f"linkedin_cover_{opt['name']}.svg").write_text(linkedin_svg(opt))
    (out / f"agency_cover_{opt['name']}.svg").write_text(agency_svg(opt))
    (out / f"profile_ring_{opt['name']}.svg").write_text(profile_ring_svg(opt))

readme = out / 'README.md'
readme.write_text('''# Zainexo Brand Assets (Generated)

This folder contains 3 color-direction variants for:
- LinkedIn personal cover (`1584x396`)
- LinkedIn agency/page cover (`1128x191`)
- Profile photo gradient ring overlay (`1080x1080`)

Files are SVG for easy editing/export in Figma/Canva/Illustrator.
''')

print('Created', len(list(out.glob('*.svg'))), 'SVG assets in', out)
