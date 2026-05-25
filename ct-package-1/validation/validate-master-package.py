#!/usr/bin/env python3
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
errors=[]

def err(msg): errors.append(msg)
# Load registries
try:
    ds=json.loads((ROOT/'design-systems/_registry.json').read_text())['items']
    dt=json.loads((ROOT/'design-templates/_registry.json').read_text())['items']
    pp=json.loads((ROOT/'product-packs/_registry.json').read_text())['items']
    manifest=json.loads((ROOT/'manifest.json').read_text())
except Exception as e:
    print('FAILED: cannot load registries', e); sys.exit(1)
# Counts
if manifest['counts']['designSystems'] != len(ds): err('manifest designSystems count mismatch')
if manifest['counts']['designTemplates'] != len(dt): err('manifest designTemplates count mismatch')
if manifest['counts']['productPacks'] != len(pp): err('manifest productPacks count mismatch')
# Duplicates
for label,items in [('design system',ds),('template',dt),('product pack',pp)]:
    ids=[x['id'] for x in items]
    if len(ids)!=len(set(ids)): err(f'duplicate {label} ids')
# Required files
for item in ds:
    base=ROOT/item['path']
    for f in ['DESIGN.md','tokens.css','components.html','manifest.json','components.manifest.json']:
        if not (base/f).exists(): err(f'missing {f} in {item["id"]}')
for item in dt:
    base=ROOT/item['path']
    for f in ['SKILL.md','example.html']:
        if not (base/f).exists(): err(f'missing {f} in {item["id"]}')
    if item['type']=='product-experience-pack':
        if not item.get('screens'): err(f'suite has no screens: {item["id"]}')
        for s in item.get('screens',[]):
            if not (base/s).exists(): err(f'missing screen {s} in {item["id"]}')
# Product pack references
suite_ids=set(x['id'] for x in dt if x['type']=='product-experience-pack')
ds_ids=set(x['id'] for x in ds)
for p in pp:
    if p['suiteTemplate'] not in suite_ids: err(f'product pack suite missing: {p["id"]}')
    for d in p.get('designSystems',[]):
        if d not in ds_ids: err(f'product pack references missing DS {d}: {p["id"]}')
if errors:
    print('FAILED: master package validation')
    for e in errors[:80]: print('-',e)
    print('Total errors:',len(errors))
    sys.exit(1)
print(f'PASSED: master package validation. productPacks={len(pp)} designSystems={len(ds)} templates={len(dt)}')
