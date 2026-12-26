"""Local Guided Learning notebook. JSON in, JSON out. Python 3.9+."""
import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def empty():
    return dict(version=2, sessions={}, marks={}, preferences="")


def validate(db):
    require(isinstance(db, dict) and set(db) == set(empty()) and db['version'] == 2,
            "Expected a Guided Learning v2 notebook")
    require(isinstance(db['preferences'], str) and isinstance(db['marks'], dict)
            and isinstance(db['sessions'], dict), "Invalid notebook")
    seen = {}
    for sid, s in db['sessions'].items():
        require(isinstance(s, dict) and set(s) == {'title','mode','pace','submitted','next','items'}
                and all(isinstance(s[k], str) for k in ('title','next','mode','pace'))
                and isinstance(s['items'], list) and isinstance(s['submitted'], bool)
                and s['mode'] in ('learn','practice','exam')
                and s['pace'] in ('daily','sprint','challenge'), "Invalid session")
        require(bool(re.fullmatch(r'[A-Za-z0-9_-]{1,80}', sid)), "Use a short unique session ID")
        for q in s['items']:
            strings = ('id','topic','prompt','answer','first','result','reason','solution','variant_of')
            require(isinstance(q, dict) and set(q) - {'first_answer'} == set(strings) | {'hints','helped'}
                    and isinstance(q.get('first_answer',''), str)
                    and all(isinstance(q[k], str) for k in strings)
                    and q['topic'].strip() and q['prompt'].strip()
                    and type(q['hints']) is int and q['hints'] >= 0
                    and type(q['helped']) is bool, "Invalid item fields")
            key = sid + '/' + q['id']
            require(q['id'] and '/' not in q['id'] and key not in seen, "Invalid or duplicate ID")
            if q['variant_of']:
                parent = seen.get(q['variant_of'])
                require(parent and not parent['variant_of'], "Variant must reference an earlier original")
            if not s['submitted'] and s['mode'] == 'exam':
                require(q['first'] == q['result'] == 'pending' and not q['solution']
                        and not q['reason'], "Wait until submission to grade")
            require(q['first'] in ('right','wrong','untried','pending')
                    and q['result'] in ('right','wrong','disputed','pending'), "Unknown outcome")
            if q['result'] not in ('pending', 'disputed'):
                require(q['first']!='pending', 'Missing first attempt status')
            if s['submitted']:
                require('pending' not in (q['first'], q['result']), "Unfinished grading")
            seen[key] = q
    require(all(k in seen and v in ('star','remove') for k,v in db['marks'].items()), "Invalid mark")


def independent(q):
    return (q['first'] == q['result'] == 'right'
            and not q['hints'] and not q['helped'])


def overview(db):
    """Recompute from records, so re-rendering never awards extra points."""
    validate(db)
    book, used, xp, rows = {}, {}, 0, []
    for sid,s in db['sessions'].items():
        if s['mode'] == 'exam' and not s['submitted']:
            continue
        for q in s['items']:
            if q['result'] == 'pending':
                continue
            key = sid + '/' + q['id']
            root = q['variant_of'] or key
            status = ('disputed' if q['result']=='disputed' else 'independent' if independent(q)
                      else 'assisted' if q['result']=='right' else 'missed')
            row = dict(q, key=key, session=sid, status=status, mode=s['mode'],
                       counted=status!='disputed' and s['mode']!='learn',
                       starred=db['marks'].get(key)=='star')
            rows.append(row)
            if status == 'disputed':
                continue
            passed = independent(q)
            xp += 5 + (5 if q['first']=='wrong' and q['result']=='right' else 0)
            if not q['variant_of']:
                used[root] = {' '.join(q['prompt'].lower().split())}
                if not passed:
                    book[root] = 0
            elif root in used:
                prompt = ' '.join(q['prompt'].lower().split())
                fresh = prompt not in used[root]
                used[root].add(prompt)
                if not passed:
                    book[root] = 0
                elif fresh:
                    xp += 10
                    if root in book:
                        book[root] = min(2, book[root]+1)
    for row in rows:
        key = row['key']
        row['streak'] = book.get(key)
        row['review'] = ('removed' if db['marks'].get(key)=='remove' else
                         'archived' if book.get(key)==2 else 'active' if key in book else '')
    return dict(rows=rows, xp=xp, level=1+xp//100)


def scores(rows):
    counted = [r for r in rows if r['counted']]
    return dict(total=len(counted), independent=sum(r['status']=='independent' for r in counted),
                final=sum(r['result']=='right' for r in counted))


def quick(db, sid):
    s = db['sessions'][sid]
    card = {k:s[k] for k in ('title','mode','pace','next','submitted')}
    card['session'] = sid
    card['preferences'] = db['preferences']
    if s['mode']=='exam' and not s['submitted']:
        card['responses'] = [{k:r[k] for k in ('id','answer','helped','hints')} for r in s['items']]
    else:
        card['review'] = list(dict.fromkeys(r['topic'] for r in overview(db)['rows']
                                            if r['review']=='active'))[-5:]
    return card


def write_db(path, db):
    validate(db)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf8', dir=path.parent,
                                     delete=False) as f:
        tmp = Path(f.name)
        try:
            json.dump(db, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            f.close()
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def render(db, sid, lang):
    s = db['sessions'][sid]
    require(s['submitted'], "Submit before reporting")
    data = overview(db)
    data['rows'] = [r for r in data['rows'] if r['session']==sid]
    data.update(title=s['title'], lang=lang)
    payload = json.dumps(data, ensure_ascii=True).replace('<', r'\u003c')
    return Path(__file__).with_name('report.html').read_text(encoding='utf8').replace(
        '/*DATA*/null',payload)


def run():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices='save inspect summary quick mark preferences report export restore'.split())
    p.add_argument('id', nargs='?')
    p.add_argument('--db', type=Path, default=Path.home()/'.guided-learning'/'study.json')
    p.add_argument('--out', type=Path)
    p.add_argument('--input', type=Path, help='Read a JSON payload from file instead of stdin')
    p.add_argument('--lang', choices=['en','zh'], default='en')
    a = p.parse_args()
    path = a.db
    cmd, sid = a.action, a.id
    exists = path.exists()
    original = path.read_bytes() if exists else None
    db = json.loads(original) if exists else empty()
    validate(db)
    if cmd in ('save','restore','mark','preferences'):
        value = json.loads((a.input.read_bytes() if a.input else sys.stdin.buffer.read()).decode('utf-8-sig'))
        if cmd=='mark' and not sid:
            raise ValueError('Provide an item key')
        if cmd=='restore':
            require(not exists, "Restore only to a new notebook")
            db = value
        elif cmd=='save':
            require(sid and isinstance(value,dict) and isinstance(value.get('items'),list), "Provide session ID and snapshot")
            old = db['sessions'].get(sid)
            if old:
                require(not old['submitted'] or old==value, "Use a new ID for a retest")
                require(old['mode']==value['mode'] and old['title']==value['title'],
                        "Use a new ID for a new session")
                prior = {r['id']:r for r in old['items']}
                current = {r['id']:r for r in value['items']}
                for k,r in prior.items():
                    new = current[k]
                    require(new['prompt']==r['prompt'] and new['variant_of']==r['variant_of']
                            and (not r.get('first_answer') or new.get('first_answer')==r['first_answer'])
                            and new['hints']>=r['hints'] and (not r['helped'] or new['helped'])
                            and (r['first'] in ('pending','untried') or new['first']==r['first']),
                            "Preserve earlier attempts and assistance")
            db['sessions'][sid] = value
        elif cmd=='mark':
            if value=='clear':
                db['marks'].pop(sid,None)
            else:
                db['marks'][sid] = value
        else:
            db['preferences'] = value
        require((path.read_bytes() if path.exists() else None)==original, "Notebook changed, reload")
        write_db(path,db)
        return {'saved':str(path)}
    if cmd=='inspect':
        return db['sessions'][sid] if sid else {'sessions':list(db['sessions']), 'preferences':db['preferences']}
    if cmd=='quick':
        return quick(db,sid)
    if cmd=='summary':
        data = overview(db)
        if sid:
            data['rows'] = [r for r in data['rows'] if r['session']==sid]
        return dict(data,scores=scores(data['rows']))
    require(a.out, "Choose a new output path")
    content = render(db,sid,a.lang) if cmd=='report' else json.dumps(db,ensure_ascii=False,indent=2)
    with a.out.open('x', encoding='utf8') as f:
        f.write(content)
    return {'created':str(a.out)}


if __name__ == '__main__':
    try:
        print(json.dumps(run(),ensure_ascii=True))
    except (OSError,ValueError,KeyError,TypeError) as exc:
        sys.exit(f"Study notebook error: {exc}")
