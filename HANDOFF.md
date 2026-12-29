# Phyllis Quilts: hand-off

**Status**
- Version: 10 (2026-12-28), live at https://jonbeam1-netizen.github.io/Phyllis-Quilts/
- Last change: all 16 quilts are drawn from scratch, and they hang like real crumpled quilts (puffed patches, puckered stitching, wrinkles, softer edges)
- Next: whatever is open below
- Waiting on Jon: real sizes, real names, a shorter link (yes or no)

**Open list**
1. Sizes in `tools/assets.py` (`INCH`) are judged from the photos, not measured.
2. Quilt names are made up by Claude. Phyllis may have her own.
3. Shorter link: `phyllisquilts.github.io` needs a free GitHub organisation made by Jon.

**Decisions**
- No photo is pasted anywhere on the site (Jon: "no jumbled up picture anymore"). When something looks messed up, redraw it, do not patch it.
- The layouts are copied block by block from the photos. My own choices: the parts the photos do not show (sides of Wedding Ring, Rose Patchwork, Navy and Gold Stars, Christmas Trees; the crumpled bottom of Red and Aqua Stars; the folded corner star of Little Cowboy), some of the small prints inside the Blue and Green Diamonds blocks and its outer strips, and the small print on the Cowboy Boot posters.
- The crumple is real relief, not a painted shadow. Dark smudges in the picture itself looked dirty on pale patches, so keep `tone()` in `tools/relief.py` very light.
- The binding (trim sewn over the edge) is not the backing. Backings are drawn prints in each quilt's own colours; the real backs were not photographed.
- Big quilts must look big. World scale: 1 unit = 50 inches. Smaller quilts stay a bit smaller on screen.
- Original photos are never published (house, people). Only `docs` pictures are.

**How it is made**
When a picture changes, raise the `?v=` numbers in `docs/app.js` and `docs/index.html`, or phones keep the old one.

`tools/finish.py [n]` draws the fronts and their seam maps into `build`, `tools/prints.py` the backs, then `tools/assets.py` adds the crumple (`tools/relief.py`) and writes `docs/img` and `docs/quilts.js`. Quilts: `tools/ring.py`, `tools/pieced.py`, `tools/tops.py`; fabrics in `tools/fabrics.py`. Viewer: `docs/app.js` (big wrinkles in `crumple()`). `tools/shelved` is the old photo work; `flatten.py` and `quilts.py` are still used, only to read the colour order of the Wedding Ring arcs.
