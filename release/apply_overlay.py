import hashlib, json, pathlib, shutil, zipfile
root=pathlib.Path('dist')
release=pathlib.Path('release')
with zipfile.ZipFile(release/'overlay.zip') as z:
    names=z.namelist()
    removed=json.loads(z.read('_remove.json'))
    for n in removed:
        p=root/n
        if p.is_file(): p.unlink()
    for n in names:
        if n=='_remove.json': continue
        p=root/n
        assert p.resolve().is_relative_to(root.resolve()), 'Unsafe overlay path'
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(z.read(n))
meta=json.loads((root/'release-info.json').read_text())
shutil.copyfile(root/f"main.{meta['build']}.dart.js",root/'main.dart.js')
manifest=json.loads((release/'manifest.json').read_text())
actual={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
assert actual==manifest, 'Final compiled release did not match the verified manifest'
