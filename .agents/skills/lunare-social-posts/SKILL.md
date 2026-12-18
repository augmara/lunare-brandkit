---
name: lunare-social-posts
description: Make Lunare social media posts (Instagram, Facebook feed posts and stories) and their captions, in the brand, with the repo's post renderer. Use when asked for a post, a set of posts, a carousel, a story, a campaign, a content calendar or captions for Lunare.
---

# Lunare social posts

Read the `lunare-brand` skill first: its colour, type, photography and voice rules apply to every post.

## How posts are made
Posts are rendered from a campaign file, never drawn freehand, so type, logo and colour stay exact.

1. Check the tools once: `bash social/setup.sh` (Mac). It needs Homebrew, `librsvg`, `imagemagick`, and Python `fonttools` + `brotli`.
2. Copy `social/campaigns/example.json` to `social/campaigns/<yyyy-mm>-<topic>.json`.
3. Fill in the posts. Layouts and fields are in `social/README.md`. Photos go in `social/photos/`; the kit's own photographs can be named directly.
4. Render: `python3 -I social/make_posts.py social/campaigns/<file>.json`.
5. Look at every JPG in `social/out/<file>/` (open the images; do not assume). Check crops (faces and garments not cut badly; use `focus`), copy, and that the name is not cut wrongly.
6. Fix and re-render until clean. If the script stops with "too long" or "font does not have", rewrite the copy; do not change sizes in the script to make it fit.
7. Give the person `_sheet.jpg` and the post files, plus captions.

## Choosing layouts
- Keep a slow, even feed: photograph, then a plain card, then photograph. Do not put two plain cards side by side in a grid.
- One colour pair per campaign. Black with white by default; olive or burgundy with cream for a season or collection.
- `photo-full` or `photo-card` for a piece; `statement` for one thought; `list` for facts or tips; `care` and `size-guide` as they are; `story` for stories (keep copy out of the top 250px and bottom 300px).
- A carousel: a `statement` cover with `"swipe": true`, then photo posts, then a closing card.

## Captions (written, not rendered)
- Same voice: plain, exact, warm. Name the cloth and the cut. No exclamation marks or superlatives.
- 1 to 3 short sentences, then a plain call to action if there is one ("Available in UK 6 to UK 16.").
- At most 3 to 5 hashtags, only if the person wants them. No emoji unless the person asks.
- Never invent prices, dates, discounts, links or handles: ask.

## Do not
- Do not edit `brandkit/` files to make a post; posts only need `social/`.
- Do not use AI-generated images as product photographs of real pieces without the person's say-so, and check any generated image for garbled text.
- Do not post or schedule anything: hand the files over.
