# Lunare brand kit

Lunare makes blouses. This repo holds the Lunare brand: the logo, colours, fonts, print files, photographs, the brand guide page and a tool for making social posts.

## Skills (read the one that fits before starting)
- `.agents/skills/lunare-brand/` - the brand rules and where every asset is. Read it before making or reviewing anything for Lunare.
- `.agents/skills/lunare-social-posts/` - making posts, stories, carousels and captions.
- `.agents/skills/lunare-brandkit-build/` - changing print pieces, downloads or the guide page.

Claude Code reads the same skills through `.claude/skills/`.

## Layout
- `social/` - the post renderer (`make_posts.py`), campaign files, your photos, and rendered posts in `social/out/`.
- `brandkit/web-brandkit/` - the brand guide page and every download (`downloads/`). Generated; do not hand-edit.
- `brandkit/kit-src/` - the scripts that generate the kit.
- Other `brandkit/` folders - earlier concept and review rounds, kept for reference. Do not use them as the current brand.

## Rules
- Use the supplied logo artwork; never type the name in a font.
- One colour pair per piece: black with white, olive with cream, or burgundy with cream.
- Plain, exact, warm copy. No exclamation marks, superlatives or emoji in artwork.
- Do not invent prices, dates, fabric content, handles or links: ask.
- Look at every image you make before handing it over.
- Do not post, schedule, publish or deploy anything. Hand the files to the person.
- Run Python scripts with `python3 -I`.
