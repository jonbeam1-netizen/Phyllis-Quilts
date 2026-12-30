# Phyllis Quilts: hand-off

**Status**
- Version: 40 (2026-12-29), live at https://jonbeam1-netizen.github.io/Phyllis-Quilts/ , 26 quilts
- Last change: longer cables and deeper carpet when zoomed out (item 50); before that room things at 65% with a finer wall, phone room arranged like the PC, quilts hang lower on phones, room no longer jumps (items 46, 48, 49)
- Next: whatever is open below
- Waiting on Jon: sizes of Christmas Trees, Peppermint Trees and Christmas Stars if one looks wrong (still by eye; Jon: her other sizes are ballpark too), what "Just 3" meant (item 36), real names, a shorter link (yes or no)

**Open list**
1. Sizes (`INCH` in `tools/assets.py`, `inch=` in `bright.py`, `early.py`, `winter.py`): by eye, not measured. On 2026-12-29 Jon said a lot were off and that the fence is 6 feet. Claude measured against it and shrank ten earlier quilts; Jon: "bigger!!!!". So those ten went back to their old sizes, and the new ones were made bigger than first drawn. Do not shrink quilts from a fence measurement again.
2. Quilt names are made up by Claude. Phyllis may have her own.
3. Shorter link: `phyllisquilts.github.io` needs a free GitHub organisation made by Jon.

New pictures (`new pics`, 2026-12-29), all to be redrawn for the site. Jon said go on 2026-12-29. None of them is on the site already.

4. `20160523_211323`: 5 x 5 blocks, each a four-patch standing on its point; peach and blue blocks outside, grey, red and navy inside, tan centre and tan binding. Jon: one of her first quilts, from when she was younger. The fabrics are hard to see; try my best and make it look good.
5. `20160512_213951`: squares on point in rings around a small plaid centre (striped, navy, cream, blues, green plaid, aqua, navy, tan plaid), blue edge triangles, dark blue binding. Jon: same as 4, one of her first. The photo is blurry and cuts off part of the quilt. Jon sent four sharp close-ups of its fabrics (`new pics/quilt5-close-1..4.jpg`): redraw the fabrics from those. Jon: the backing of this one is just plain dark blue, no print.
6. `20231004_203135`: 3 x 4 turquoise and red stars on black, red strips, yellow swirl border. Edges not bound yet in the photo.
7. `20240415_162633`: twisting ribbons in plum, grey and green-purple on black. An unfinished top in the photo, zigzag at the bottom edge. Jon: probably not done yet in this picture; finish it and make it look good. (So: straight edges, quilting and a binding, which are my choice.)
8. `20260830_180208`: bright kites and small squares on blue dots, lime binding.
9. `20260919_111308`: peach and green blocks, black border with roses, peach corners.
10. `20260919_111520`: two sister quilts, trees and red pinwheels, candy-stripe binding; the two green borders are swapped between them. Jon: only have one Peppermint Trees. The left one is on the site; the right one is drawn but shelved (`SHELVED` in `tools/winter.py`, pictures in git commit 4a3da7b).
11. `20261111_134632`: Santa faces with holly leaves and berries, plus two matching pillow covers lying on top. Jon: do not add the pillows. (So: draw the Santas, leaves and berries they cover, following the rest of the pattern.)
12. `20261216_105731`: red, green and cream Christmas stars, red picture border.
13. `20261222_100655`: two teddy bears sewn from Christmas Hawaiian shirts (Jon): palms, fish, hibiscus, pineapples, beach Santas, stockings; brown button eyes, black nose. Not a quilt. Jon: quilt teddy bears she made; put one sitting on the chair in the sewing room. (To check when building: on an upright phone the chair is partly off screen with its back showing, so the bear could be hidden there. No brand words or readable shirt text on the fabric.)
14. `FriendshpSampler`: 12 different blocks in blue and lime, plus two matching pillows. Jon: call it something else than the file name. My pick: Blue and Lime Sampler.
15. Done: `new pics` is in `.gitignore`, so the photos can not be published by mistake.
16. Peppermint Trees: Jon said its size was very off at 61 x 73 in, then "bigger!" at 55 x 66 (my fence measurement, so that one read too small). Now 72 x 86, chosen by eye: Jon's word counts over the measurement.
17. Blue and Lime Sampler: Jon thinks it is bigger. Now 60 x 76 in, measured against the bed, taken as a queen (was 52 x 66).
18. Jon: bigger! Christmas Stars 67 x 86, Four Patch Diamonds 78 x 78 (was 63). Made bigger along with them, not named by Jon: Kites and Dots 69 x 90, Peach Roses 79 x 92. Red and Aqua Stars: back to 92, then "bigger still": 104 x 104.
19. Wedding Ring: Jon circled a nick in the trim at its round corners. Cause: a crease ran through them. Fixed in `crumple()` and `hang()` in `docs/app.js`.
20. Quilts look too small on Jon's phone (page about 412 x 732). Jon: move the phone view about 20% closer. Done, version 37, published: `fit()` in `docs/app.js` (`phone`, under 600 px wide). That is the closest the camera can stand without cutting off the 105 in quilts. On short phones the furniture stands against the wall (`place()` in `docs/room.js`), so the biggest quilts hang in front of it. Tablet and PC unchanged.
21. Four Patch Diamonds: 80 x 80 in (from Phyllis, was 78). Done, version 36, published.
22. Wedding Ring: king size, 100 x 100 in (from Phyllis, was 106). Done, version 36, published.
23. Black and White Steps: around 50 x 60 in (from Phyllis, was 86 x 108), now 49 x 61. Moved behind Twisting Ribbons, because bigger ones come first. Done, version 36, published.
24. Twisting Ribbons: queen size, around 70 x 90 in (from Phyllis, was 76 x 100). Done, version 36, published.
25. Red and Aqua Stars: 80 x 80 in (from Phyllis, was 104 by eye). Moved to the end of the pink and red group. Done, version 36, published.
26. Rose Patchwork: 70 x 90 in (from Phyllis, was 92 x 108). To get her shape, one of the made-up side columns was left out (`nx` in `rose()` in `tools/pieced.py`, 11 to 10); the part seen in the photo is unchanged. Done, version 36, published.
27. Rose Garden: 60 x 70 in (from Phyllis, was 79 x 92), 70 is the width as in the photo. Done, version 36, published.
28. Peach Roses: 60 x 70 in (from Phyllis, was 79 x 92). Done, version 36, published.
29. Raspberry: 50 x 60 in (from Phyllis, was 74 x 96). Now 48 x 62, because the drawing is a little longer in shape. Done, version 36, published.
30. Navy and Gold Stars: 60 x 70 in (from Phyllis, was 106 x 106). Jon: no fourth star hangs down the side. Redrawn as 3 x 4 stars instead of 4 x 4, now 58 x 76 (that layout is a little longer in shape); it matches the bed in the photo. Done, version 36, published.
31. Blue and Orange Stars: 80 x 80 in (from Phyllis, was 92). Done, version 36, published.
32. Navy and Gold Stars: two new photos from Jon show its real edge and back. Added the pale border with sea green sprigs, the aqua flowered border and the gold binding, and drew the brushed sea green back. Now 60 x 76. Done, version 36, published.
33. Blue and Green Diamonds: 60 x 70 in (from Phyllis, was 75 x 88). Done, version 36, published.
34. Snail Trail Stars: 50 x 60 in (from Phyllis, was 63 x 86). Now 47 x 64, the drawing is longer in shape. Done, version 36, published.
35. Blue and Lime Sampler: 50 x 60 in (from Phyllis, was 60 x 76). Now 49 x 62. Done, version 36, published.
36. Autumn Blocks: 50 x 60 in (from Phyllis, was 81 x 94). Done, version 36, published. Jon also wrote "Just 3": meaning not clear, asked.
37. Cowboy Boot: 50 x 60 in (from Phyllis, was 76 x 92). Done, version 36, published.
38. Little Cowboy: 50 x 50 in (from Jon, was 60 by eye). Done, version 36, published.
39. Kites and Dots: 50 x 60 in (from Phyllis, was 69 x 90). Now 48 x 62, the drawing is a little longer in shape. Moved to the end of the brights. Done, version 36, published.
40. Fruit Stand: 50 x 50 in (from Phyllis, was 66). Done, version 36, published.
41. Hearts: 50 x 70 in (confirmed by Phyllis, it already was).
42. Turquoise Stars: Phyllis thinks 50 x 70 in (was 52 x 66). Now 53 x 67, the drawing is a little wider in shape. Done, version 36, published.
43. Santa: 105 x 105 in is right (Phyllis first said 95, then confirmed 105).
44. Rose Garden: Jon: flip it. Turned a quarter turn, now 60 wide x 70 tall (`n==12` in `tools/finish.py`). Done, version 38, published.
45. Phone view: Jon looked at version 37 and keeps it: real sizes compared to each other, no zooming in per quilt. Settled.
46. Jon: the room jumps on the phone, only at Blue and Green Diamonds. Cause: the longest name wrapped onto two lines in the phone's wider font, the bar got taller and the view was set again for every quilt. Now names always stay on one line (smaller if needed) and the view is only set again when the screen changes size. Done, version 39, published. (Dragging up or down still tips the view and the next quilt levels it again; Jon did not ask to change that.)
47. Jon asked about hanging the quilts more in the middle on phones, then: never mind.
48. Jon: the furniture, the wall and the rest dwarf the quilts and make them look small. Furniture is at real sizes (desk 29 in high, ironing board 36, chair 40), but the bumps in the wall paint are far too coarse (over an inch). Sent three pictures (`build/progress/room-A..C.jpg`): A now, B room things at 80% and a finer wall, C at 65% and a finer wall. Trial code: `build/room-size-trial.patch`. DONE in version 39, published: everything in the room at 65% and a finer wall. Jon said yes to the PC arrangement (ironing board, pictures and sign left; window above the desk right), so phones and tablets now use the same one.
49. Jon: on the phone the quilts hang too high, even Santa; centre them better (this reopens 47). DONE in version 39, published: `low=.2` in `fit()` hangs all of them about 10 in lower on phones; rod height is still the same for every quilt. The biggest quilts cover part of the wall things; that is their real size.
50. Jon: zoomed out, the cables come unattached. They were too short; now 8 units long and without a shadow (it stopped in mid-air). Also found: the carpet ended before the viewer on tall phones, zoomed out and tipped; now twice as deep. DONE in version 40, published.

Items 4 to 14 and 16 to 18 are built and published (Jon: "Publish it", 2026-12-29). Made up in the new quilts: hidden or blurry parts, all backs except the plain dark blue one of Blue Around the World, the finished edges of Twisting Ribbons and Turquoise Stars, and the little border pictures of Christmas Stars.

**Decisions**
- No photo is pasted anywhere on the site (Jon: "no jumbled up picture anymore"). When something looks messed up, redraw it, do not patch it.
- The layouts are copied block by block from the photos. My own choices: the parts the photos do not show (sides of Wedding Ring, Rose Patchwork, Navy and Gold Stars, Christmas Trees; the crumpled bottom of Red and Aqua Stars; the folded corner star of Little Cowboy), some of the small prints inside the Blue and Green Diamonds blocks and its outer strips, and the small print on the Cowboy Boot posters.
- The crumple is real relief, not a painted shadow. Dark smudges in the picture itself looked dirty on pale patches, so keep `tone()` in `tools/relief.py` very light.
- The binding (trim sewn over the edge) is not the backing. Backings are drawn prints in each quilt's own colours; the real backs were not photographed.
- Order on the page (Jon; `ORDER` in `tools/assets.py`): her first two quilts (Blue Around the World, Four Patch Diamonds), then the same colours and styles together, bigger quilts first, Christmas last.
- Big quilts must look big. World scale: 1 unit = 50 inches. Every quilt is shown at the same scale.
- Original photos are never published (house, people). Only `docs` pictures are.

- The room (`docs/room.js`) is like her sewing room, not an exact copy (Jon: "make it look good and similar"). It shows how big the quilts are, so everything in it is built in real inches. No family pictures, mail, papers or brand names in it, and the photos of the room are never published.
- One setting for all quilts (Jon: things must not "teleport around"): the room, rod height and camera never change between quilts (`WIDE` and `TALL` in `docs/app.js`), only the quilt does. On an upright phone the furniture stands under the quilt, the yin-yang hangs left above the desk and the three minis right above the ironing board (a little behind the quilt is fine, their sizes stay), and the chair is at the left end of the desk, partly off screen, so the sewing machine is in full view. Pinching out shows the whole room. Jon's phone page is only about 360 x 642, so test at that size.
- No stripes on the wall, no thick or very long pole: they made the quilts look small or silly. The wall texture stays as it is. The tub of fabric was removed.
- Little Cowboy: the stick horse is the cut Jon picked ("D"): two plain brown pieces, her pose, tapered horse face, open throat, flat joint on the stick, and neck "A" (smooth round arch, full chest). No eye, mane or bridle: Jon did not want detail added.
- The bear (`docs/bear.js`) sits on the desk chair, which was turned so its face shows. Undo in `docs/room.js`: wide `rotation.y=PI-.9` (now -.42); phone `position(-see+.1,0,.1)`, `rotation.y=PI-.6` (now `position(-see*(d-.72)/d+.205,0,.72)`, `.86`).
- The small wall pictures are mini quilts and get the quilted look too.

**How it is made**
When a picture changes, raise the `?v=` numbers in `docs/app.js` and `docs/index.html`, or phones keep the old one.

`tools/finish.py [n]` draws the fronts and their seam maps into `build`, `tools/prints.py` the backs, then `tools/assets.py` adds the crumple (`tools/relief.py`) and writes `docs/img` and `docs/quilts.js`. Quilts: `tools/ring.py`, `tools/pieced.py`, `tools/tops.py`; fabrics in `tools/fabrics.py`. Viewer: `docs/app.js` (big wrinkles in `crumple()`). `tools/shelved` is the old photo work; `flatten.py` and `quilts.py` are still used, only to read the colour order of the Wedding Ring arcs.
