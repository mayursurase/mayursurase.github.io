# Regenerates assets/projects/*.svg, assets/stack.svg and assets/experience.svg.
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
items = [("HTML5","#E34F26"),("CSS3","#1572B6"),("JavaScript","#F7DF1E"),("jQuery","#0769AD"),("React","#61DAFB"),("Redux","#764ABC"),("Bootstrap","#7952B3"),("PHP","#777BB4"),("Laravel","#FF2D20"),("CodeIgniter","#EF4223"),("MySQL","#4479A1"),("REST APIs","#00B4AB"),("AWS EC2","#FF9900"),("Amazon S3","#569A31"),("Amazon RDS","#527FFF"),("Linux","#FCC624"),("Apache","#D22128"),("Git","#F05032"),("Postman","#FF6C37"),("VS Code","#007ACC"),("Composer","#885630"),("Stripe","#635BFF")]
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

# experience card
modules = ["Workforce Planning","Talent Acquisition","Talent Management","Performance Management","Appraisals",
           "Increment Management","Employee Documentation","Leave Management","Time & Attendance","TDS Management"]
tools = [("AWS EC2","#FF9900"),("Amazon S3","#569A31"),("Amazon RDS","#527FFF"),("Postman","#FF6C37"),("VS Code","#007ACC"),("Git","#F05032")]

def chips(items, y, start, color_of, cls, maxw=1110, x0=60):
    out=[]; x=x0; row=0
    for k,it in enumerate(items):
        name, color = color_of(it)
        w = int(len(name)*7.6 + 40)
        if x + w > maxw: x = x0; row += 1
        out.append(f'<g transform="translate({x},{y + row*44})"><g class="chip" style="animation-delay:{start + k*0.18:.2f}s">'
                   f'<rect width="{w}" height="32" rx="16" fill="#161b22" stroke="{color}" stroke-opacity=".8"/>'
                   f'<circle cx="16" cy="16" r="5" fill="{color}"/><text x="28" y="21" class="{cls}">{esc(name)}</text></g></g>')
        x += w + 10
    return out, row

mod_chips, mrows = chips(modules, 196, 1.2, lambda m: (m, "#A855F7"), "ct")
ty = 196 + (mrows+1)*44 + 50
tool_chips, trows = chips(tools, ty, 1.2 + len(modules)*0.18, lambda t: t, "ct")
py = ty + (trows+1)*44 + 50   # 'Previously' entry
H = py + 70

exp = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H}" viewBox="0 0 1200 {H}" role="img" aria-label="Experience: Senior Software Developer at HR Neeti, Pune. Previously at One97 Communications Limited. Works on {esc(', '.join(modules))}. Tools: {esc(', '.join(t for t,_ in tools))}.">
  <defs>
    <linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#F75C7E"/><stop offset=".5" stop-color="#A855F7"/><stop offset="1" stop-color="#38BDF8"/>
      <animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="ink" x1="0" x2="1">
      <stop offset="0" stop-color="#F75C7E"><animate attributeName="stop-color" values="#F75C7E;#A855F7;#38BDF8;#F75C7E" dur="6s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="#38BDF8"><animate attributeName="stop-color" values="#38BDF8;#F75C7E;#A855F7;#38BDF8" dur="6s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <style>
    .sans {{ font-family: 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; }}
    .role {{ font-size: 32px; font-weight: 800; fill: url(#ink); }}
    .co   {{ font-size: 20px; font-weight: 600; fill: #e6edf3; }}
    .meta {{ font-size: 16px; fill: #8b949e; }}
    .h    {{ font-size: 15px; font-weight: 700; fill: #8b949e; letter-spacing: 2px; }}
    .ct   {{ font-size: 13px; fill: #e6edf3; }}
    .now  {{ font-size: 13px; font-weight: 700; fill: #3fb950; }}
    .chip {{ opacity: 0; transform-box: fill-box; transform-origin: center; animation: pop .5s ease-out forwards; }}
    .in   {{ opacity: 0; animation: up .7s ease-out forwards; }}
    @keyframes pop {{ from {{ opacity: 0; transform: scale(.6); }} to {{ opacity: 1; }} }}
    @keyframes up  {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  </style>
  <g class="sans">
    <rect x="1.5" y="1.5" width="1197" height="{H-3}" rx="18" fill="#0d1117" stroke="url(#b)" stroke-width="2.5"/>

    <!-- timeline -->
    <line x1="34" y1="40" x2="34" y2="{H-30}" stroke="#30363d" stroke-width="2"/>
    <line x1="34" y1="40" x2="34" y2="40" stroke="url(#b)" stroke-width="3">
      <animate attributeName="y2" from="40" to="{H-30}" dur="2.5s" fill="freeze"/>
    </line>
    <circle cx="34" cy="62" r="9" fill="#3fb950" filter="url(#glow)">
      <animate attributeName="r" values="7;11;7" dur="1.6s" repeatCount="indefinite"/>
    </circle>

    <g class="in" style="animation-delay:.1s">
      <text x="60" y="72" class="role">💼 Senior Software Developer</text>
    </g>
    <g class="in" style="animation-delay:.4s">
      <text x="60" y="108" class="co">HR Neeti</text>
      <text x="150" y="108" class="meta">·  Pune, India  ·  HR platform — Human Capital Governance</text>
    </g>
    <g transform="translate(1040,46)"><g class="in" style="animation-delay:.6s">
      <rect width="120" height="30" rx="15" fill="#3fb950" fill-opacity=".12" stroke="#3fb950"/>
      <circle cx="20" cy="15" r="5" fill="#3fb950"><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></circle>
      <text x="34" y="20" class="now">CURRENT</text>
    </g></g>

    <g class="in" style="animation-delay:.8s"><text x="60" y="176" class="h">HR NEETI MODULES</text></g>
    {chr(10).join("    "+c for c in mod_chips)}

    <g class="in" style="animation-delay:1.2s"><text x="60" y="{ty-20}" class="h">DAILY TOOLKIT</text></g>
    {chr(10).join("    "+c for c in tool_chips)}

    <!-- previous role -->
    <line x1="60" y1="{py-28}" x2="1160" y2="{py-28}" stroke="#30363d" stroke-dasharray="4 6"/>
    <circle cx="34" cy="{py+4}" r="7" fill="#0d1117" stroke="#8b949e" stroke-width="2"/>
    <g class="in" style="animation-delay:2.6s">
      <text x="60" y="{py+12}" class="h">PREVIOUSLY</text>
      <text x="190" y="{py+12}" class="co">One97 Communications Limited</text>
    </g>
  </g>
</svg>
'''
open(os.path.join(out,'experience.svg'),'w').write(exp)
