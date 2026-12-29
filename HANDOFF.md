# Phyllis Quilts: hand-off

**Status**
- Version: 4 (2026-12-28), live at https://jonbeam1-netizen.github.io/Phyllis-Quilts/
- Last change: sun and shade taken out of Little Cowboy; round corners on the Wedding Ring; new hanger (walnut pole, brass rings and clips, rope)
- Next: whatever is open below
- Waiting on Jon: real sizes, real names, a shorter link (yes or no)

**Open list**
1. Red and Aqua Stars: the photo was crumpled at the bottom and it shows. Could be redrawn like the other four.
2. Sizes in `tools/assets.py` (`INCH`) are judged from the photos, not measured.
3. Quilt names are made up by Claude. Phyllis may have her own.
4. Shorter link: `phyllisquilts.github.io` needs a free GitHub organisation made by Jon.

**Decisions**
- The binding (trim sewn over the edge) is not the backing. Backings are drawn prints in each quilt's own colours; the real backs were not photographed.
- Big quilts must look big. World scale: 1 unit = 50 inches. Smaller quilts stay a bit smaller on screen.
- Wedding Ring, Rose Patchwork, Navy and Gold Stars, Christmas Trees are drawn from scratch (no pasted photo). The photos do not show all of them, so some of the blocks at the sides are my choice, in the same style and fabrics.
- The other 12 are the real photos, straightened. Some hidden or cut-off borders and corners were filled in from the same quilt.
- Original photos are never published (house, people). Only `docs` pictures are, without hidden photo data.

**How it is made**
When a picture changes, raise the `?v=` numbers in `docs/app.js` and `docs/index.html`, or phones keep the old one. `tools/shade.py` takes sun and shade out of a photo.

`tools/finish.py [n]` makes the flat fronts in `build`, `tools/prints.py` the backs, `tools/fabric.py` two photo bindings, then `tools/assets.py` writes `docs/img` and `docs/quilts.js`. Drawn quilts: `tools/ring.py`, `tools/pieced.py`, fabrics in `tools/fabrics.py`. Viewer: `docs/app.js`.
