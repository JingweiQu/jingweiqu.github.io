"""Small inline interface icons and a static graph motif for the masthead."""
from math import cos, sin, exp
from random import Random

ICONS={
 'globe':'<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.3" ry="9.5"/><path d="M2.5 12h19"/>',
 'mail':'<rect x="2" y="4.5" width="20" height="15" rx="2.1"/><path d="M3 6l9 7 9-7"/>',
 'cap':'<path d="M1.3 9.5 12 4l10.7 5.5L12 15z" fill="currentColor" stroke-width=".8"/><path d="M5 12.1v4.6q7 5.7 14 0v-4.6M22 10v6"/>',
 'github':'<path stroke="none" fill="currentColor" d="M12 1C5.92 1 1 5.93 1 12c0 4.86 3.15 8.98 7.52 10.43.55.1.75-.24.75-.53v-2.05c-3.06.67-3.7-1.3-3.7-1.3-.5-1.27-1.23-1.6-1.23-1.6-1-.68.08-.67.08-.67 1.1.08 1.68 1.13 1.68 1.13.98 1.68 2.57 1.2 3.2.92.1-.7.39-1.2.7-1.47-2.44-.28-5-1.22-5-5.44 0-1.2.43-2.19 1.13-2.96-.11-.28-.49-1.4.11-2.92 0 0 .92-.3 3.03 1.13.88-.25 1.81-.37 2.75-.37.93 0 1.87.12 2.75.37 2.1-1.43 3.02-1.13 3.02-1.13.6 1.52.22 2.64.11 2.92.7.77 1.13 1.76 1.13 2.96 0 4.23-2.57 5.16-5.02 5.43.4.34.75 1 .75 2.04v3.01c0 .3.2.64.76.53A11.01 11.01 0 0 0 12 1Z"/>',
 'team':'<circle cx="9" cy="8" r="3.3"/><path d="M2 20v-1.6C2 15.9 5 14 9 14s7 1.9 7 4.4V20M16 5a3.2 3.2 0 0 1 0 6.25M18.5 14.5Q22 15.6 22 19.5"/>',
 'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>',
 'close':'<path d="M5 5l14 14M5 19 19 5"/>',
 'pdf':'<path d="M14 2H5v20h14V7l-5-5Z M14 2v6h5M8.5 13h7M8.5 17h5"/>',
 'graph':'<path d="m6 6 6-3 6 4 2 8-7 6-9-5 2-10 7 6 5-5m-14 9 9-4 7 3m-7 6v-9L12 3"/><g fill="white"><circle cx="6" cy="6" r="2.1"/><circle cx="13" cy="12" r="2.4"/><circle cx="18" cy="7" r="2"/><circle cx="4" cy="16" r="2"/><circle cx="13" cy="21" r="2"/></g>',
 'vis':'<path d="m12 2 10 5-10 5L2 7z M2 12l10 5 10-5M2 17l10 5 10-5"/>',
 'edu':'<path d="M2 5q5-1.5 10 1.8Q17 3.5 22 5v14q-5-1.5-10 1.4Q7 17.5 2 19zM12 7v13.4M5 9l4 .8M5 13l4 .8M15 9.8l4-.8M15 13.8l4-.8"/>',
 'search':'<circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5.5 5.5"/>',
 'code':'<path d="m7.5 6-6 6 6 6M16.5 6l6 6-6 6M14 3l-4 18"/>',
 'copy':'<rect x="8" y="8" width="12" height="14" rx="2"/><path d="M15 5V4q0-2-2-2H5Q3 2 3 4v10q0 2 2 2"/>',
 'zoom':'<circle cx="10" cy="10" r="7.4"/><path d="m15.6 15.6 6.1 6.1M10 7v6m-3-3h6"/>',
 'link':'<path d="M10.5 13.5a4.5 4.5 0 0 0 6.4-.2l3-3a4.5 4.5 0 0 0-6.4-6.4l-1.8 1.8M13.5 10.5a4.5 4.5 0 0 0-6.4.2l-3 3a4.5 4.5 0 0 0 6.4 6.4l1.8-1.8"/>',
 'book':'<path d="M4 19V5q0-3 3-3h13v16H7q-3 0-3 2t3 2h13m-2-4v4M8 7h8M8 11h6"/>'
}
def ico(name):
    return f'<svg class="ico i-{name}" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'

def graph_art():
    # A projected, curved grid with triangular facets and graph vertices.
    rng=Random(413)
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 410" fill="none"><defs><linearGradient id="a" x1="0" y1="1" x2=".9" y2="0"><stop stop-color="#71b8df"/><stop offset=".56" stop-color="#4c8bc4"/><stop offset="1" stop-color="#3378bc"/></linearGradient></defs>']
    def pt(i,j):
        t=i/32; v=j/17
        x=34+i*25+v*90
        y=237-80*t + 68*sin(t*6.4+v*4.6-2.45) + v*166 - 116*exp(-((t-.75)/.185)**2) + 39*cos(t*9+v*1.4)
        return f'{x:.1f},{y:.1f}'
    def line(points,opacity,w):
        out.append(f'<polyline points="{" ".join(points)}" stroke="url(#a)" stroke-width="{w}" opacity="{opacity}"/>')
    for j in range(18): line([pt(i,j) for i in range(33)],.41,.82)
    for i in range(33): line([pt(i,j) for j in range(18)],.34,.75)
    for i in range(31):
        for j in range(17):
            if (i+j)%2==0 or rng.random()<.47:line([pt(i,j),pt(i+1,j+1)],.24,.65)
    for i in range(32):
        for j in range(18):
            x,y=pt(i,j).split(',')
            r=rng.choices([.9,1.35,1.8,2.5,3.8],[20,33,18,6,1])[0]
            out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#367ab5" opacity="{rng.uniform(.38,.85):.2f}"/>')
    out.append('</svg>')
    return ''.join(out)

