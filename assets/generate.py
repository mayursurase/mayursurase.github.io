# Regenerates assets/projects/*.svg and assets/stack.svg.
# Usage (from the repo root): python3 assets/generate.py assets
import sys, os
out = sys.argv[1]
esc = lambda s: s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

projects = [
  ("calendar", "📅", "codeigniter-calendar", ["Improved CodeIgniter calendar class with", "multiple events per day and a clean template"], [("PHP","#777BB4"),("CodeIgniter","#EF4223")]),
  ("stripe", "💳", "codeigniter-stripe-payment", ["Stripe payment gateway integration in", "CodeIgniter 3 with Bootstrap 4"], [("PHP","#777BB4"),("Stripe","#635BFF"),("Bootstrap","#7952B3")]),
  ("spreadsheet", "📊", "php-spreadsheet-json-to-xlsx", ["Convert JSON data into Excel (.xlsx)", "files with PhpSpreadsheet"], [("PHP","#777BB4"),("Excel","#217346")]),
  ("crud", "🗃️", "crudphp", ["Simple add, edit, delete and view (CRUD)", "system in PHP & MySQL"], [("PHP","#777BB4"),("MySQL","#4479A1"),("CSS","#1572B6")]),
  ("css", "📚", "css-interview-questions", ["300+ CSS interview questions", "and answers"], [("CSS","#1572B6"),("HTML","#E34F26")]),
]

for i,(slug, emoji, title, desc, langs) in enumerate(projects):
    tags = []
    x = 28
    for j,(name,color) in enumerate(langs):
        tags.append(f'''    <g transform="translate({x},162)">
      <circle cx="6" cy="-5" r="6" fill="{color}"><animate attributeName="r" values="6;8;6" dur="2s" begin="{j*0.4}s" repeatCount="indefinite"/></circle>
      <text x="20" y="0" class="lang">{esc(name)}</text>
    </g>''')
        x += 20 + len(name)*7.3 + 22
    d = (i*0.7)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="190" viewBox="0 0 440 190" role="img" aria-label="{esc(title)}: {esc(' '.join(desc))}">
  <defs>
    <linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#F75C7E"/>
      <stop offset=".5" stop-color="#A855F7"/>
      <stop offset="1" stop-color="#38BDF8"/>
      <animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".5" stop-color="#fff" stop-opacity=".08"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="c"><rect x="2" y="2" width="436" height="186" rx="16"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; }}
    .title {{ font-size: 20px; font-weight: 700; fill: #e6edf3; }}
    .desc  {{ font-size: 15px; fill: #8b949e; }}
    .lang  {{ font-size: 13px; fill: #c9d1d9; }}
    .link  {{ font-size: 13px; fill: #A855F7; }}
    .in    {{ opacity: 0; animation: in .7s {d:.1f}s ease-out forwards; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  </style>
  <g class="in sans">
    <rect x="2" y="2" width="436" height="186" rx="16" fill="#0d1117"/>
    <g clip-path="url(#c)">
      <rect y="0" width="160" height="190" fill="url(#shine)" transform="skewX(-20)">
        <animate attributeName="x" values="-200;640" dur="3.5s" begin="{d+0.8:.1f}s" repeatCount="indefinite"/>
      </rect>
    </g>
    <rect x="2" y="2" width="436" height="186" rx="16" fill="none" stroke="url(#b)" stroke-width="2.5"/>
    <text x="28" y="48" class="title">{emoji} {esc(title)}</text>
    <text x="28" y="86" class="desc">{esc(desc[0])}</text>
    <text x="28" y="110" class="desc">{esc(desc[1])}</text>
{chr(10).join(tags)}
    <text x="412" y="48" text-anchor="end" class="link">↗</text>
  </g>
</svg>
'''
    open(os.path.join(out,'projects',slug+'.svg'),'w').write(svg)

# marquee
items = [("HTML5","#E34F26"),("CSS3","#1572B6"),("JavaScript","#F7DF1E"),("jQuery","#0769AD"),("React","#61DAFB"),("Redux","#764ABC"),("Bootstrap","#7952B3"),("PHP","#777BB4"),("Laravel","#FF2D20"),("CodeIgniter","#EF4223"),("MySQL","#4479A1"),("REST APIs","#00B4AB"),("AWS","#FF9900"),("Linux","#FCC624"),("Apache","#D22128"),("Git","#F05032"),("Composer","#885630"),("Stripe","#635BFF")]
pills=[]; x=0
for name,color in items:
    w = int(len(name)*9.5 + 46)
    pills.append(f'<g transform="translate({x},14)"><rect width="{w}" height="40" rx="20" fill="#161b22" stroke="{color}" stroke-width="1.5"/><circle cx="20" cy="20" r="6" fill="{color}"/><text x="34" y="26" class="t">{esc(name)}</text></g>')
    x += w + 14
W = x
row = "\n      ".join(pills)
marq = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="68" viewBox="0 0 1200 68" role="img" aria-label="Tech stack: {', '.join(n for n,_ in items)}">
  <defs>
    <linearGradient id="fade" x1="0" x2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".08" stop-color="#fff" stop-opacity="1"/>
      <stop offset=".92" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="m"><rect width="1200" height="68" fill="url(#fade)"/></mask>
  </defs>
  <style>
    .t {{ font-family: 'Segoe UI', Ubuntu, Arial, sans-serif; font-size: 15px; font-weight: 600; fill: #e6edf3; }}
  </style>
  <g mask="url(#m)">
    <g>
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="{W/60:.0f}s" repeatCount="indefinite"/>
      <g>
      {row}
      </g>
      <g transform="translate({W},0)">
      {row}
      </g>
    </g>
  </g>
</svg>
'''
open(os.path.join(out,'stack.svg'),'w').write(marq)
