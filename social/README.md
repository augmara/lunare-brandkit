# Lunare social posts

Write a campaign file, run one command, and get finished posts in the brand.

```bash
python3 -I social/make_posts.py social/campaigns/example.json
```

The posts land in `social/out/<campaign>/`, numbered in order, with `_sheet.jpg` showing them all side by side.
Feed posts are 1080 x 1350 (4:5, Instagram and Facebook). Stories are 1080 x 1920 (9:16).

## A campaign file

A campaign is a JSON file in `social/campaigns/`. Start by copying `example.json`.

```json
{
  "posts": [
    {"file": "new-in", "layout": "photo-full", "photo": "blouse.jpg",
     "eyebrow": "New in", "lines": ["The magnolia blouse"], "detail": "Silk satin, in ivory"}
  ]
}
```

- `file`: a short name for the post's file.
- `layout`: one of the layouts below.
- `pair`: the colour pair: `white` (black on white), `black` (white on black), `cream` (olive on cream), `olive` (cream on olive), `wine` (burgundy on cream), `burgundy` (cream on burgundy). Each layout has a sensible default.
- `photo`: a file in `social/photos/`, or one of the kit's photographs by name (listed in `social/photos/README.md`).
- `focus`: which part of the photo to keep when it is cropped: `north`, `south`, `east`, `west` or `center`.
- `name`: the Lunare name, `large` (across the foot, cut by the edge), `small` (bottom right) or `none`.

## Layouts

| Layout | Use it for | Fields |
|---|---|---|
| `photo-full` | A new piece, a campaign image | `photo`, `eyebrow`, `lines` (1 to 2), `detail` |
| `photo-card` | A product with its details | `photo`, `eyebrow`, `lines` (1 to 2), `detail` |
| `photo-caption` | A detail shot with one line | `photo`, `lines` (1), `detail` |
| `statement` | A single thought set large; a carousel cover with `"swipe": true` | `eyebrow`, `lines` (1 to 4), `magnolia` (true or false), `swipe` |
| `list` | Fabric facts, styling tips, what's inside | `eyebrow`, `title`, `rows` (up to 6) |
| `care` | The care instructions, exactly as on the label | `eyebrow`, `title` (optional) |
| `size-guide` | UK, EU and letter sizes, as on the labels | `eyebrow`, `title`, `detail` (optional) |
| `story` | Instagram and Facebook stories | `photo`, `eyebrow`, `lines` (1 to 4), `text_at` [x, y], `ink` (`light` or `dark`), `link_sticker` |

The script checks every line. If a line is too long for its space, or uses a character the brand font does not have, it says which post and line to fix and does not make that post.

## Writing the copy

Plain, exact and warm. Name the cloth and the cut. No exclamation marks, no superlatives, no emoji in the artwork.
Sentence case for lines; the eyebrow is set in capitals for you.
