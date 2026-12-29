<p align="center">
  <img src="docs/banner.png" alt="Red Ultimatrix — Albedo's Ultimate Alien pet for AntiGem" width="100%">
</p>

<h1 align="center">Red Ultimatrix — Albedo's Ultimate Alien Pet for AntiGem</h1>

<p align="center">
  <a href="https://rdnrdev.github.io/red-ultimatrix-pet/"><img src="https://img.shields.io/badge/site-live-ff4844?style=flat-square&labelColor=150708" alt="Landing page"></a>
  <a href="https://github.com/RDNRDEV/red-ultimatrix-pet/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/pack-v1.0.0-ff4844?style=flat-square&labelColor=150708" alt="Pack version 1.0.0"></a>
  <img src="https://img.shields.io/badge/44%20animations%20%2F%20257%20frames-ff4844?style=flat-square&labelColor=150708" alt="44 animations, 257 frames">
  <a href="https://github.com/RDNRDEV/red-ultimatrix-pet/actions/workflows/validate.yml"><img src="https://github.com/RDNRDEV/red-ultimatrix-pet/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate pet repository"></a>
  <a href="LICENSE-CODE"><img src="https://img.shields.io/badge/code%20license-MIT-ff4844?style=flat-square&labelColor=150708" alt="Code license: MIT"></a>
  <img src="https://img.shields.io/badge/artwork-fan--use%20only-ffb86c?style=flat-square&labelColor=150708" alt="Artwork: fan use only">
</p>

<p align="center">
  <strong>Albedo's Red Ultimatrix</strong> from <strong>Ben 10: Ultimate Alien</strong> as a smooth floating picture pet for <a href="https://github.com/SantoshKurmi/antigem">AntiGem</a>.<br>
  The official Ultimatrix watch and dial recolored to Albedo's red scheme, plus official artwork for <strong>all 10 Ultimate Alien origin aliens and all 8 Ultimate forms</strong> — tap the watch and it transforms.<br>
  <a href="https://rdnrdev.github.io/red-ultimatrix-pet/"><strong>Landing page, install guide &amp; full gallery →</strong></a>
</p>

---

## Demo

<p align="center">
  <img src="docs/demo.gif" alt="Red Ultimatrix pet demo: idle red watch, activation, crimson transforming burst, red dial flash, Waterhazard, all 8 Ultimate forms and NRG" width="100%">
</p>

<p align="center"><em>Tap → activated red watch → crimson transforming burst → red Ultimatrix dial flash → random form. The demo shows Waterhazard, all 8 Ultimate forms and NRG; the pack contains all 18 forms.</em></p>

---

## Install in AntiGem

### From the Pet Store (recommended)

1. Open AntiGem → **Settings → Pets → Pet Store**.
2. Tap **Add source** and paste:

   ```
   https://github.com/RDNRDEV/red-ultimatrix-pet
   ```

3. Find **Red Ultimatrix ⌚** in the store and tap **Get**, then **Use**.

AntiGem reads `index.json` from this repository, downloads `dist/redultimatrix.zip`, and checks its SHA-256 before installing. If the source list is empty after reinstalling AntiGem, just add the source again.

### Manually / offline backup

1. Download [`dist/redultimatrix.zip`](dist/redultimatrix.zip) (or from the [v1.0.0 release](https://github.com/RDNRDEV/red-ultimatrix-pet/releases/download/v1.0.0/redultimatrix.zip)).
2. Open **Settings → Pets → Import a pack** and select the zip.
3. Pick **Red Ultimatrix** under **Settings → Pets**.

The zip contains `pack.json` and its 44 sheets at the top level, so it also imports into any AntiGem or dsh-Go picture-pet setup. Keep a copy of `redultimatrix.zip` on your phone, pendrive or cloud storage — it is the complete pet and restores offline even if GitHub is unavailable.

> **“Another pet with this id is installed”** means Red Ultimatrix (`redultimatrix`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall. Red Ultimatrix has its own id, so it installs alongside the green Ultimatrix, Omnitrix, Alien Force and Omniverse pets.

### Verify the download

The SHA-256 of **v1.0.0** `redultimatrix.zip` is:

```text
dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489
```

A matching checksum file is published at [`dist/redultimatrix.zip.sha256`](dist/redultimatrix.zip.sha256) and attached to the release. To verify on Linux/macOS/WSL:

```bash
cd dist
sha256sum -c redultimatrix.zip.sha256
# redultimatrix.zip: OK
```

---

## What it does

| | |
|---|---|
| **Idle / normal** | Official Ultimatrix watch artwork recolored to Albedo's red (smooth, not pixel art) |
| **Thinking** | Red watch with a soft crimson energy pulse |
| **Working / activated** | Red Ultimatrix with an activated red glow |
| **Overdrive / juggling / sweeping** | Brightened transforming red Ultimatrix with red particle glow |
| **Notification / attention** | Recolored official Ultimatrix dial close-up from the watch artwork |
| **Error / sleeping / waking** | Shake, dimmed breathing, and wake-up pop of the red watch |
| **Tap left / right / tickle** | Random transformation into one of all 18 forms |
| **Ultimate Hero Time!** | Special move that cycles through all 10 Ultimate Alien origin aliens and all 8 Ultimate forms |
| **Other moves** | Dance, wave, hop, spin, look, love, happy, surprised, dizzy, angry, eat, yawn |
| **Reactions** | Annoyed and drag animations; soft bob/breathe/glow motion |

### Tap transformation

Every tap left, right or tickle picks one of the 18 forms at random:

1. Activated red Ultimatrix
2. Brightened transforming red Ultimatrix (crimson energy burst)
3. Recolored official Ultimatrix dial flash
4. The real alien or Ultimate form appears with a red aura and its **name bubble + sparkles + haptics**

### The 18 forms

**10 Ultimate Alien origin aliens**

<p align="center">
  <a href="docs/aliens/ampfibian.png">Ampfibian</a> ·
  <a href="docs/aliens/armodrillo.png">Armodrillo</a> ·
  <a href="docs/aliens/chamalien.png">Chamalien</a> ·
  <a href="docs/aliens/clockwork.png">Clockwork</a> ·
  <a href="docs/aliens/eatle.png">Eatle</a> ·
  <a href="docs/aliens/fasttrack.png">Fasttrack</a> ·
  <a href="docs/aliens/juryrigg.png">Juryrigg</a> ·
  <a href="docs/aliens/nrg.png">NRG</a> ·
  <a href="docs/aliens/terraspin.png">Terraspin</a> ·
  <a href="docs/aliens/waterhazard.png">Waterhazard</a>
</p>

**8 Ultimate forms**

<p align="center">
  <a href="docs/aliens/ultimatebigchill.png">Ultimate Big Chill</a> ·
  <a href="docs/aliens/ultimatecannonbolt.png">Ultimate Cannonbolt</a> ·
  <a href="docs/aliens/ultimateechoecho.png">Ultimate Echo Echo</a> ·
  <a href="docs/aliens/ultimatehumungousaur.png">Ultimate Humungousaur</a> ·
  <a href="docs/aliens/ultimatespidermonkey.png">Ultimate Spidermonkey</a> ·
  <a href="docs/aliens/ultimateswampfire.png">Ultimate Swampfire</a> ·
  <a href="docs/aliens/ultimatewaybig.png">Ultimate Way Big</a> ·
  <a href="docs/aliens/ultimatewildmutt.png">Ultimate Wildmutt</a>
</p>

All 18 are official character artworks from the Ben 10 Wiki, placed in original frames with glow, sparkles and motion — not redrawn approximations. Ultimate Way Big's official render had its background removed; the other artworks were only trimmed of transparent borders. The roster keeps only the alien species introduced in **Ben 10: Ultimate Alien** plus the 8 Ultimate forms, exactly like the green Ultimatrix pet. Because Red Ultimatrix is Albedo's red alternate-color edition, that 18-form roster overlap is intentional and the two pets install side by side; the classic Omnitrix aliens, the Alien Force recalibrated-Omnitrix aliens, Omniverse-only Gravattack and crossover-only Shocksquatch are still left out.

The watch and dial use the official green Ultimatrix artwork, recolored to Albedo's red scheme with only hue changed — shapes, line art, shading and alpha are untouched. The wiki has no clean isolated official red Ultimatrix render; Albedo's red watch is otherwise visible only in on-arm screenshots with backgrounds.

<p align="center">
  <img src="docs/aliens-grid.png" alt="All 18 Red Ultimatrix forms: Ampfibian, Armodrillo, Chamalien, Clockwork, Eatle, Fasttrack, Juryrigg, NRG, Terraspin, Waterhazard, plus Ultimate Big Chill, Ultimate Cannonbolt, Ultimate Echo Echo, Ultimate Humungousaur, Ultimate Spidermonkey, Ultimate Swampfire, Ultimate Way Big, Ultimate Wildmutt" width="100%">
</p>

### Pack details

- Smooth picture pet, 200 × 200 art canvas, **44 animations**, **257 frames**
- **18 transformation animations** (`toAmpfibian` … `toUltimateWildmutt`) plus the `special` Ultimate Hero Time! montage (cycles through all 18 forms)
- 44 sheets, largest 4000 × 400 px (all within AntiGem's pack limits: 6.4 MB zip, ≤ 96 sheets, ≤ 4096 px per side)
- Text bubbles and haptics only — AntiGem picture pets do not support custom audio/voice
- `pack.json` schema 1 + `antigem` block; same 25 base state / move animations as the green Ultimatrix pet
- Preview: [`pets/redultimatrix/preview.png`](pets/redultimatrix/preview.png)

---

## FAQ

**Is Red Ultimatrix in the official AntiGem Pet Store?**
No. The official `antigem/antigem_pets` store requires original characters/artwork with no existing brands, so a Ben 10 fan pet can't be listed there. It is hosted here as a public community source: add `https://github.com/RDNRDEV/red-ultimatrix-pet` via **Pet Store → Add source** and install it with the same **Get** flow.

**Why 18 forms — and why do they match the green Ultimatrix?**
This pet keeps the same series-only 18-form roster as the green Ultimatrix pet: the **10 alien species introduced in Ben 10: Ultimate Alien** (Ampfibian, Armodrillo, Chamalien, Clockwork, Eatle, Fasttrack, Juryrigg, NRG, Terraspin and Waterhazard) plus all **8 Ultimate forms**. Red Ultimatrix is Albedo's red alternate-color edition of that watch, so the roster overlap is intentional; it has its own id (`redultimatrix`) and installs alongside the green Ultimatrix. Classic Omnitrix, Alien Force and Omniverse-only aliens are still left out.

**Is the red watch an official red render?**
The shapes are official: the watch and dial are the official green Ultimatrix artwork from the Ben 10 Wiki, recolored to Albedo's red scheme. The only red watch image on the wiki is an on-arm screenshot with a background, so the clean official render was hue-shifted to red rather than redrawn. No shapes, line art or shading were changed.

**I got “Another pet with this id is installed” — what now?**
That means Red Ultimatrix (`redultimatrix`) is already installed. Open **Settings → Pets** and select it, or delete the existing copy first if you want to reinstall from the source. It installs alongside the green Ultimatrix because the ids differ.

**Does the pet have sound?**
No. AntiGem picture pets don't support custom audio or voices. Red Ultimatrix uses official artwork (watch recolored red), motion, crimson glow, sparkles, text speech bubbles (`Waterhazard!`, `Ultimate Swampfire!`, `It's Ultimate Hero Time!` …) and haptic feedback only.

**How do I back it up or restore it after reinstalling AntiGem?**
Keep `redultimatrix.zip` in Downloads, on a pendrive or in cloud storage. To restore: **Settings → Pets → Import a pack** → choose the zip → select **Red Ultimatrix**. If GitHub is reachable, adding the source link again also works.

**What version of AntiGem do I need?**
Any AntiGem build whose Pets settings include **Pet Store → Add source** and **Import a pack** and that supports picture pets (pack schema 1). If those buttons are missing, update AntiGem first.

**Why is the license split between MIT and fan-use?**
The original code, tooling, store metadata and docs are MIT-licensed ([`LICENSE-CODE`](LICENSE-CODE)); the official Ben 10 artwork, characters and names remain © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery and are shared for non-commercial fan use only. See [Licensing](#licensing) below.

**Can I use it over other apps / home screen?**
The pet runs inside AntiGem. For floating over other apps, enable AntiGem's overlay option (for example **Show over other apps**) in AntiGem settings; the pack itself does not require extra permissions.

**Can I edit or reuse parts of the repository?**
Yes — scripts, validation tooling, site code and docs are MIT; reuse them freely. If you redistribute artwork or images containing it, keep the fan-use notice and credits, don't sell them, and don't claim ownership. The red watch is recolored official artwork, not a new official render.

---

## Repository layout

```text
index.json                         AntiGem Pet Store source index
dist/redultimatrix.zip             downloadable pet pack (pack.json + 44 PNG sheets, 6.4 MB)
dist/redultimatrix.zip.sha256      SHA-256 checksum for the pack
pets/redultimatrix/store.json      store listing
pets/redultimatrix/preview.png     store preview (red official Ultimatrix watch)
pets/redultimatrix/pack/           unpacked pack (pack.json + 44 sheets)
docs/index.html                    GitHub Pages landing page (install, features, 18-form gallery, FAQ)
docs/demo.gif                      animated demo (Waterhazard, all 8 Ultimate forms, NRG)
docs/banner.png                    README cover (1280×520)
docs/social-preview.png            1280×640 social card
docs/aliens-grid.png               gallery grid of all 18 forms
docs/aliens/<slug>.png             individual form cards (18)
docs/favicon.svg                   landing page favicon
tools/validate.py                  validates store index, pack, zip, checksum and docs
.github/workflows/validate.yml     CI validation on every push / PR
LICENSE-CODE                       MIT license for original code, tooling and docs
NOTICE.md                          credits + fan-use terms for official artwork
CHANGELOG.md                       release notes and repository changes
```

### Validation

Every push and pull request runs `python3 tools/validate.py` via GitHub Actions. It checks:

- `index.json` and `store.json` metadata agree, and hashes/sizes match the actual files
- all 44 animations / 257 frames, sheet dimensions, states, reactions, all 18 form transformations and the `special` move
- every transformation lists the expected 8-step sequence and name bubble (`<Form>!`)
- `dist/redultimatrix.zip` contents match `pets/redultimatrix/pack/` and contain no unsafe paths
- `dist/redultimatrix.zip.sha256` matches the zip
- docs assets exist (including all 18 form cards), have valid PNG/GIF signatures, and the social preview is under 1 MB

Run it locally from the repo root:

```bash
python3 tools/validate.py
```

---

## Licensing

This repository uses two layers:

- **Original code, tooling, metadata and documentation — MIT.** See [`LICENSE-CODE`](LICENSE-CODE). This covers the validation/build scripts, landing page code, store metadata, README and changelog.
- **Official Ben 10 artwork, characters, names and logos — fan use only.** Everything © Cartoon Network / Turner Broadcasting System / Warner Bros. Discovery. Not covered by MIT; not for sale. This includes the pet pack, preview, demo GIF, banner, social preview and form cards, and the recolored red Ultimatrix watch.
- There is **no root `LICENSE` file** claiming an open-source license over the whole repository for this reason.

This is an **unofficial, non-commercial fan-made pet** and is not affiliated with, sponsored by or endorsed by Cartoon Network, Warner Bros. Discovery, the Ben 10 Wiki, or the AntiGem team. It is intentionally **not listed in the official `antigem/antigem_pets` store**; it uses AntiGem's **Pet Store → Add source** community source feature instead. If you are a rights holder and would like this fan pack removed, please open an issue and it will be taken down.

Full image credits and terms: [`NOTICE.md`](NOTICE.md).

---

## Changelog & version

- **1.0.0** — initial public release of **Red Ultimatrix**: official Ultimatrix watch and dial artwork recolored to Albedo's red scheme, with official artwork for all 10 Ultimate Alien origin aliens and all 8 Ultimate forms (18 forms). 44 animations / 257 frames, random tap transformations, Ultimate Hero Time! montage cycling all 18 forms, full state and move set. Pack: 44 sheets, 6,725,841 bytes, SHA-256 `dfcb5f370fdb82747967796e5af37260f179efdd0aee11f797160e8d8fba3489`. Public GitHub release **v1.0.0** with `redultimatrix.zip`.

<p align="center"><strong>It's Ultimate Hero Time!</strong> ⌚</p>
