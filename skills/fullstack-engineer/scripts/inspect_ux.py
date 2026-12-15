"""Read a UX bundle and report stale or incomplete dependencies without editing it."""
import argparse
import json
from pathlib import Path

ORDER = ('strategy', 'scope', 'structure', 'skeleton', 'surface')


def inspect(root):
    root = Path(root).resolve()
    entries, warnings, stages, known = [], [], {}, set()
    for path in root.glob('*/handoff.json'):
        if not path.resolve().is_relative_to(root):
            raise ValueError('External manifest')
        d = json.loads(path.read_text(encoding='utf-8'))
        name = d['stage']
        if name not in ORDER or name in stages:
            raise ValueError('Unknown or duplicate stage')
        stages[name] = path, d
    if not stages:
        raise ValueError('No stage handoffs found')
    previous = {}
    for name in ORDER:
        if name not in stages:
            continue
        path, d = stages[name]
        revision = d['revision']
        if type(revision) is not int or revision < 1:
            raise ValueError('Invalid revision')
        if d['status'] != 'approved' or not d.get('approval','').strip():
            warnings.append(name + ': no documented approval')
        if d['open']:
            warnings.append(name + ': unresolved decisions')
        if d['upstream'] != previous:
            warnings.append(name + ': missing or stale dependency')
        if not d['artifacts'] or not d['records']:
            warnings.append(name + ': incomplete manifest')
        for file in d['artifacts']:
            target = (path.parent / file).resolve()
            if (Path(file).is_absolute() or not target.is_relative_to(path.parent.resolve())
                    or not target.is_file() or not target.stat().st_size):
                warnings.append(name + ': missing or external artifact')
        current = set()
        for row in d['records']:
            key = row['id']
            if key in known or key in current:
                raise ValueError('Duplicate record ID')
            current.add(key)
            if set(row['parents']) - known - set(d['inputs']):
                warnings.append(name + ': unknown parent for ' + key)
        known.update(current)
        previous = {name:revision}
        entries.append(dict(stage=name,revision=revision,ids=sorted(current),artifacts=d['artifacts']))
    return dict(stages=entries,warnings=warnings)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('ux_folder',type=Path)
    try:
        result = inspect(parser.parse_args().ux_folder)
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        raise SystemExit('Check handoff: ' + str(exc))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(2 if result['warnings'] else 0)
