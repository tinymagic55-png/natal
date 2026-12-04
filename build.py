# SPDX-License-Identifier: AGPL-3.0-only
"""Build the complete source offer; run after pip install -r requirements.txt."""
import ast, base64, hashlib, json, shutil, tempfile, urllib.request, zipfile, zlib
from pathlib import Path
from importlib import metadata as _md
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

BASE_DIR = Path(__file__).resolve().parent
_natal_root = Path(tempfile.mkdtemp(prefix='natal-source-'))
_natal_package = _natal_root / 'natal-source'
_natal_package.mkdir()
_files = ['app.py', 'build.py', 'requirements.txt', 'LICENSE', 'README.txt', '.python-version', '.gitignore', 'natal.png']
for _file in _files:
    shutil.copyfile(BASE_DIR / _file, _natal_package / _file)
_tree = ast.parse((BASE_DIR / 'app.py').read_text(encoding='utf-8'))
_packed = next(ast.literal_eval(n.value) for n in _tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'NATAL_BOOK_PACKED' for t in n.targets))
(_natal_package / 'interpretation.json').write_bytes(zlib.decompress(base64.b64decode(_packed)))
# 実際に使う直接・間接依存を固定し、同じ版のソース配布物を取得。
_pending = [Requirement(x) for x in ['pyswisseph','gradio','matplotlib','numpy','Pillow','ipython']]
_seen = set()
_resolved = {}
while _pending:
    _requested = _pending.pop()
    _name = canonicalize_name(_requested.name)
    _key = (_name, tuple(sorted(_requested.extras)))
    if _key in _seen:
        continue
    _seen.add(_key)
    _dist = _md.distribution(_name)
    if _requested.specifier and not _requested.specifier.contains(_dist.version):
        raise RuntimeError('依存バージョン不一致: ' + str(_requested))
    _resolved[_name] = _dist.version
    for _reqtext in _dist.requires or []:
        _req = Requirement(_reqtext)
        if _req.marker is None or any(_req.marker.evaluate({'extra': e}) for e in (_requested.extras or {''})):
            _pending.append(_req)
(_natal_package / 'requirements-lock.txt').write_text(''.join(f'{k}=={v}\n' for k,v in sorted(_resolved.items())), encoding='utf-8')
(_natal_package / 'third_party').mkdir()
_provenance = []
for _name,_version in sorted(_resolved.items()):
    _url = f'https://pypi.org/pypi/{_name}/{_version}/json'
    with urllib.request.urlopen(_url, timeout=120) as _r:
        _info = json.load(_r)
    _sdists = [u for u in _info['urls'] if u['packagetype']=='sdist']
    if not _sdists:
        raise RuntimeError(f'対応ソースが取得できないため起動を停止しました: {_name}=={_version}')
    _item = _sdists[0]
    with urllib.request.urlopen(_item['url'], timeout=180) as _r:
        _data = _r.read()
    if hashlib.sha256(_data).hexdigest() != _item['digests']['sha256']:
        raise RuntimeError('依存ソースのSHA-256不一致')
    (_natal_package / 'third_party' / Path(_item['filename']).name).write_bytes(_data)
    _provenance.append({'name':_name,'version':_version,'url':_item['url'],'sha256':_item['digests']['sha256'],'license':_info['info'].get('license_expression') or _info['info'].get('license')})
(_natal_package / 'DEPENDENCIES.json').write_text(json.dumps(_provenance, ensure_ascii=False, indent=2), encoding='utf-8')

_manifest = {p.relative_to(_natal_package).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(_natal_package.rglob('*')) if p.is_file()}
(_natal_package / 'SHA256SUMS.json').write_text(json.dumps(_manifest, indent=2), encoding='utf-8')
_destination = BASE_DIR / 'dist'
_destination.mkdir(exist_ok=True)
_temporary = _destination / 'natal-source.zip.tmp'
with zipfile.ZipFile(_temporary, 'w', zipfile.ZIP_DEFLATED) as _z:
    for _p in sorted(_natal_package.rglob('*')):
        if _p.is_file():
            _z.write(_p, _p.relative_to(_natal_root))
_temporary.replace(_destination / 'natal-source.zip')
shutil.rmtree(_natal_root)
print('Corresponding-source archive prepared and checksums verified.')
