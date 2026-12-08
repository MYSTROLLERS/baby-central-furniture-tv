# Baby Central — Furniture Collections TV

A full-screen rotating slideshow of nursery furniture collection room scenes
(crib + dresser sets) for the 50" TV above the registers at Baby Central,
2436 McDonald Ave, Brooklyn.

- Open the GitHub Pages URL for this repo on the TV's browser and go full-screen.
- Photos crossfade every 10 seconds. The white band at the bottom shows the
  Baby Central logo and, for each photo, the brand and collection name in
  large type.
- The page reloads itself every 3 hours, so updates pushed to this repo
  appear on the TV on their own — no sign-in, nothing to touch.

## Updating the slideshow

1. Add/remove images in `images/` (landscape room scenes, ~1920px wide JPEG).
2. Update `manifest.csv` (file, brand, collection, source page, original image URL).
3. Run `python3 build_site.py` to regenerate `index.html`.
4. Commit and push. GitHub Pages republishes automatically.

Images come from each furniture brand's own official website; `manifest.csv`
records the exact source page and image URL for every photo.
