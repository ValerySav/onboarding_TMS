#!/usr/bin/env python3
"""Собирает index.html страницы обучения из справочника роликов.
Запуск: python3 build.py   (тексты берутся из ../ролик-тмс-2026-11/для-Паши/help-content.json)"""
import json, pathlib
here = pathlib.Path(__file__).parent
src = here.parent / 'ролик-тмс-2026-11' / 'для-Паши' / 'help-content.json'
vids = sorted(json.loads(src.read_text())['videos'], key=lambda v: v['order'])
data = [{k: v[k] for k in ('key', 'title', 'durationSec', 'short', 'act', 'gain', 'steps')} for v in vids]
tpl = (here / 'template.html').read_text()
(here / 'index.html').write_text(tpl.replace('/*DATA*/[]', json.dumps(data, ensure_ascii=False)))
print('ok', len(data), 'роликов,', sum(v['durationSec'] for v in data) // 60, 'мин')
