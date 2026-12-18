# Lunare brand kit

Everything for the Lunare brand in one place: the logo, colours, fonts, print files, photographs, the brand guide, and a tool for making social posts with Claude or Codex.

Brand guide: https://lunare-brand-kit.pages.dev

## Get started (Mac)

1. Download the repo:
   ```bash
   git clone https://github.com/augmara/lunare-brandkit.git
   cd lunare-brandkit
   ```
2. Install the post tools once (needs [Homebrew](https://brew.sh)):
   ```bash
   bash social/setup.sh
   ```
3. Make the example posts to check it works:
   ```bash
   python3 -I social/make_posts.py social/campaigns/example.json
   ```
   They appear in `social/out/example/`.

## Making posts with Claude or Codex

Open this folder in Claude Code or Codex and ask in plain words, for example:

> Make three posts for the new olive blouse launch using the photos in social/photos, with captions.

The brand rules and the post workflow are built in as skills (`.agents/skills/`), so the agent works in the brand: the right logo, colours, type and tone. It writes a campaign file in `social/campaigns/`, renders it, checks the images and gives you the posts and captions. Put your own photographs in `social/photos/` first.

You can also edit a campaign file yourself; `social/README.md` lists the layouts.

## Where things are

| Need | Folder |
|---|---|
| Logo files | `brandkit/web-brandkit/downloads/logos/` |
| Fonts | `brandkit/web-brandkit/downloads/fonts/` |
| Social templates, profile image, highlight covers | `brandkit/web-brandkit/downloads/social/` |
| Print-ready PDFs | `brandkit/web-brandkit/downloads/print-ready/` |
| Photographs | `brandkit/web-brandkit/assets/photo/` |
| Your posts | `social/out/` |

## Sharing your work back

Commit and push new campaigns and finished posts, or send the files from `social/out/`. Questions about the kit: contact Augmara.
