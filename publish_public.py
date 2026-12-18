"""Publish step: inventory workbook -> showroom-public.json (public fields only).

Usage:  python tools/publish_public.py PNC_Equipment_Inventory.xlsx [--preview]

  --preview  include every Available/Reserved unit, ignoring "Show on Public Site"
             (for internal prototype review only).

Never reads Loaded Cost or Internal Notes. Never publishes Sold units.
A local photo at photos/<Stock #>.jpg takes priority over the Photo URL column.
Requires: pip install openpyxl
"""
import json, os, sys
from openpyxl import load_workbook

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
preview = '--preview' in sys.argv
if not args:
    sys.exit(__doc__)

ws = load_workbook(args[0], data_only=True)['Inventory']
hdr = [c.value for c in ws[1]]
rows = [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2) if r[0].value]

def num(v):
    try: return int(round(float(v))) if v not in (None, '') else None
    except (TypeError, ValueError): return None

out = []
for r in rows:
    if r.get('Status') not in ('Available', 'Reserved'): continue
    if not preview and str(r.get('Show on Public Site', '')).strip().upper() != 'Y': continue
    stock = str(r['Stock #']).strip()
    disp = r.get('Price Display') or 'Call for price'
    local = os.path.join('photos', f'{stock}.jpg')
    photo = local.replace(os.sep, '/') if os.path.exists(os.path.join(ROOT, local)) else (r.get('Photo URL') or '')
    out.append({
        'stock': stock, 'category': r.get('Category') or '', 'manufacturer': r.get('Manufacturer') or '',
        'model': r.get('Model') or '', 'year': str(r.get('Year') or ''), 'condition': r.get('Condition') or '',
        'status': r.get('Status'), 'speed': r.get('Speed / Throughput') or '', 'size': r.get('Size / Load Range') or '',
        'electrical': r.get('Electrical') or '', 'air': r.get('Air') or '', 'description': r.get('Description') or '',
        'photo': photo, 'pnPage': r.get('PN Product Page') or '', 'warranty': r.get('Warranty') or '', 'priceDisplay': disp,
        'newListPrice': num(r.get('New List Price')) if disp == 'Compare to new' else None,
        'showroomPrice': num(r.get('Showroom Price')) if disp == 'Show price' else None,
    })

with open(os.path.join(ROOT, 'showroom-public.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print(f"{len(rows)} rows -> {len(out)} published{' (PREVIEW: Show on Public Site ignored)' if preview else ''}")
