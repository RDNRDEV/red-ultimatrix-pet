# Changelog

All notable changes to the **Red Ultimatrix — Albedo's Ultimate Alien Pet for AntiGem**
repository are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

The pet pack version is independent from repository/documentation updates.
The current pack version is **1.0.0**.

## [Unreleased]

## [1.0.0] - 2026-12-29

### Added
- Initial public release of **Red Ultimatrix** — Albedo's red Ultimatrix from
  *Ben 10: Ultimate Alien* as a picture pet for AntiGem.
- Official Ultimatrix watch and dial artwork from the Ben 10 Wiki
  (`Ultimatrix.png`), recolored from green to Albedo's red scheme (hue only;
  shapes, line art, shading and transparency untouched).
- Official artwork for all **18 forms**: the 10 alien species introduced in
  *Ben 10: Ultimate Alien* (Ampfibian, Armodrillo, Chamalien, Clockwork, Eatle,
  Fasttrack, Juryrigg, NRG, Terraspin and Waterhazard) plus all 8 Ultimate forms
  (Ultimate Big Chill, Ultimate Cannonbolt, Ultimate Echo Echo, Ultimate
  Humungousaur, Ultimate Spidermonkey, Ultimate Swampfire, Ultimate Way Big and
  Ultimate Wildmutt).
- **44 animations / 257 frames**: the same 25 base state & move animations as
  the green Ultimatrix pet, 18 `to<Form>` transformation animations and the
  23-frame `special` Ultimate Hero Time! montage cycling all 18 forms.
- Random form transformation on tap / tickle (activated red watch → crimson
  transforming burst → red dial flash → form emerge / peak / settle) with name
  bubbles, sparkles and haptics.
- AntiGem Pet Store source (`index.json`), own-store layout, red preview image,
  repository README, fan-use `NOTICE.md`, code-only `LICENSE-CODE` and
  `tools/validate.py` with GitHub Actions CI.
- Animated demo GIF (`docs/demo.gif`) showing idle red watch → activation →
  transformation → Waterhazard, all 8 Ultimate forms and NRG.
- Gallery of all 18 forms as individual cards (`docs/aliens/*.png`), a combined
  grid (`docs/aliens-grid.png`), README banner (`docs/banner.png`), custom
  1280×640 social preview (`docs/social-preview.png`) and a landing page
  (`docs/index.html`) with install steps, feature overview, full gallery, FAQ
  and fan-use notice.
- `dist/redultimatrix.zip` (6,725,841 bytes, SHA-256
  `dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489`) and
  `dist/redultimatrix.zip.sha256` checksum file.
- Public GitHub release **v1.0.0** with `redultimatrix.zip` and its checksum.

### Notes
- The 18-form roster matches the separate green **Ultimatrix** pet by design:
  Red Ultimatrix is Albedo's red alternate-color edition, with its own id
  (`redultimatrix`), so both install side by side.
- The artwork remains **fan-use only, not for sale**. Original code, tooling,
  metadata and documentation are MIT licensed in `LICENSE-CODE`; there is no
  root `LICENSE` file covering the official artwork.

[Unreleased]: https://github.com/RDNRDEV/red-ultimatrix-pet/commits/main
[1.0.0]: https://github.com/RDNRDEV/red-ultimatrix-pet/releases/tag/v1.0.0
