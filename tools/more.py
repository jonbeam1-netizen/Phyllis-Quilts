"""The quilts from the second set of pictures (16 and up). Each file below has INFO={number: dict(...)}:
 name, inch (longest side), make() -> front like pieced.navy(), back(c) draws on a Cloth, cloth=(base,other,amount) for that Cloth,
 and the binding: bind=(r,g,b) or strip=lambda:(length of one repeat in world units, PIL picture 512 x about 40)."""
import importlib,os
FILES=os.environ.get('QUILT_FILES','early,bright,winter').split(',')      # QUILT_FILES=early looks at one file only
def info():
    d={}
    for f in FILES:
        try: d.update(importlib.import_module(f).INFO)
        except ModuleNotFoundError as e:
            if e.name!=f: raise
    return dict(sorted(d.items()))
