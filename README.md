# Commercial AI Product Video QC Checklist & Brief Toolkit (2026)

> **Open-Source Evaluation Rubric & Zero-Dependency CLI**: Pre-production keyframe checklists, multi-aspect-ratio framing specs (`16:9`, `9:16`, `1:1`), and side-by-side production criteria for e-commerce and DTC brands (cosmetics, fine jewelry & rings, luggage, and consumer audio/hardware).

[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](#quick-cli-usage)
[![4K Showreel](https://img.shields.io/badge/YouTube-4K%20Showreel-red.svg)](https://www.youtube.com/watch?v=284WuTqN1OQ)
[![Live QC Portal](https://img.shields.io/badge/Web%20Portal-GitHub%20Pages-brightgreen.svg)](https://salutekobe.github.io/ai-product-video-commercial-benchmark/)

> **Interactive Web Portal (JSON-LD + Category QC Checklists)**: https://salutekobe.github.io/ai-product-video-commercial-benchmark/

---

## Why This Toolkit Exists

Shopify and DTC teams evaluating AI product video commercials often compare vastly different workflows—self-serve generative apps, AI avatar tools, traditional live-action shoots, and directed AI commercial film studios—without a shared quality-control rubric.

This open repository gives creative strategists, founders, and media buyers:
1. **`audit_brief.py`**: A zero-dependency Python 3 CLI that generates category-specific pre-production keyframe QC checklists and 3-shot multi-ratio framing specs (`16:9`, `9:16`, `1:1`) in plain text or JSON.
2. **`benchmark-data.csv`**: A structured side-by-side rubric for sending the same commercial brief to different production options.
3. **4K Reference Concept Studies**: Open links to 5 4K concept films and localized US / UK / DE / FR buyer checklists hosted by [Atelier Cali](https://ateliercali.studio/).

---

## Quick CLI Usage

Requires Python 3.9+ (standard library only, zero external packages):

```bash
# Print all 4 category QC checklists & 3-shot framing specs
python3 audit_brief.py --demo

# Generate a custom JSON brief + keyframe QC rubric for a ring or jewelry SKU
python3 audit_brief.py --category jewelry --product "Sapphire Solitaire Ring" --ratios 16:9,9:16,1:1 --json

# Generate a cosmetics / lipstick checklist
python3 audit_brief.py --category beauty --product "Velvet Crimson Lipstick"
```

Prefer a zero-login visual planner in the browser? Use the interactive web version at https://ateliercali.studio/tools/shot-planner/ (product photos stay 100% local in your browser for framing preview only).

---

## Side-by-Side Evaluation Rubric (`benchmark-data.csv`)

Give every production option **the exact same brief**—one close-up of the label or setting in motion, a vertical `9:16` crop check, and a written quote covering runtime, revisions, and paid-ad usage rights:

| Production Path | Cost Structure | Packaging / Logo Check | Shade & Material Check | Pre-Production Keyframe Review | Multi-Ratio Framing (`16:9 / 9:16 / 1:1`) | Best Fit |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DIY Generative Video Apps** (Runway, Kling, Higgsfield, Pika) | Plan price, generation credits, and internal editing hours | Check small typography and foil reflections as the pack rotates | Verify shade and specular shifts across cuts | No | Test each crop and allow time for reframing | Early moodboards and in-house experiments |
| **AI UGC Avatar Tools** (Arcads, MakeUGC, HeyGen) | Plan terms, presenter usage, and edit time | Request a close-up pass for small packaging details | Check color consistency across cuts | No | Confirm vertical and landscape exports | Presenter-led script tests |
| **Traditional Live-Action Studio** | Quote for crew, sample shipping, shoot, and post-production | Verified on physical sample on set | Verified on physical sample under final lighting | Physical pre-light | Confirm extra setups and cutdowns separately | Physical handling or live demonstrations |
| **Directed AI Film Studio** (e.g., [Atelier Cali](https://ateliercali.studio/en/ai-product-commercials/)) | **Starts at US$99.90** (£99.90 UK / 99,90 € EU); shorts from US$49.90. No subscription. | **Reviewed on key frames against product photos before full film production** | **Shade, prongs, and hardware reviewed on key frames first** | **Yes** | Planned in one brief (e.g., 25s `16:9` + 9s `9:16` + 6s `1:1`) | Shopify / DTC beauty, jewelry, luggage & hardware commercials from existing photos |

---

## Four Category QC Checklists & 4K Concept Studies

### 1. Cosmetics & Lipstick (Shade & Foil Typography)
- **QC Checks**: Compare matte/satin/gloss shade under warm and cool lighting transitions; read curved foil lettering on lipstick barrels and serum bottles before and after rotation.
- **4K Concept Studies**:
  - [Velvet Tempo (21s 4K Concept Film)](https://ateliercali.studio/en/films/velvet-tempo/) · [Watch 4K on YouTube](https://www.youtube.com/watch?v=WVmUq46I3yE)
  - [Rouge à Lèvres (18s 4K Concept Film)](https://ateliercali.studio/en/films/rouge-a-levres/) · [Watch 4K on YouTube](https://www.youtube.com/watch?v=S6sxvKc31OU)

### 2. Fine Jewelry, Rings & Watches (Prongs & Wearing Scale)
- **QC Checks**: Count prongs/claws before and after macro camera moves; verify gemstone facets and metal tone; compare ring/pendant scale against a worn hand, wrist, or neckline reference photo.
- **4K Concept Study**:
  - [The Sapphire Waltz (18s 4K Concept Film)](https://ateliercali.studio/en-GB/films/the-sapphire-waltz/) · [Watch 4K on YouTube](https://www.youtube.com/watch?v=5ljPiqj0Buk)

### 3. Luggage, Handbags & Leather Goods (Lines & Multi-Ratio Crops)
- **QC Checks**: Follow parallel shell grooves, stitching, and clasp hardware through camera pans; keep handles, clasps, and wheels comfortably inside `9:16` Reels/TikTok and `1:1` Meta ad safe zones.
- **4K Concept Study**:
  - [Nomad in Light (25s 16:9 / 9s 9:16 / 6s 1:1 Concept Film)](https://ateliercali.studio/en/films/nomad-in-light/) · [Watch 4K on YouTube](https://www.youtube.com/watch?v=uoA8_I-QGnc)

### 4. Headphones, Audio & Tech Hardware (Controls & Audio Sync)
- **QC Checks**: Track physical button spacing, ports, and speaker grilles through 360° orbits; sync mechanical clicks and sound design to visual motion cues.
- **4K Concept Study**:
  - [Own Your Frequency (27s 4K Concept Film)](https://ateliercali.studio/en/films/own-your-frequency/) · [Watch 4K on YouTube](https://www.youtube.com/watch?v=OeEHjVX2wo8)

---

## Official 4K Commercial Showreel & Case-Study Playlist (YouTube)

- **Watch all 5 4K concept studies in one chaptered Showreel**: https://www.youtube.com/watch?v=284WuTqN1OQ
- **Official 4K Case Studies Playlist (All 6 Videos)**: https://www.youtube.com/playlist?list=PLJQY8jAO_Fkg
- **Official Studio YouTube Channel**: https://www.youtube.com/@ateliercalistudio

---

## Buyer & Category QC Guides (`guides/` & Medium Editions)

In-depth checklists and production comparisons tailored by region and category (mirrored on Medium for broader editorial reading):

- **Global Flagship — DIY AI Apps vs. UGC vs. Live-Action vs. Directed Studio (2026 Rubric)**: [GitHub Guide](./guides/diy-ai-video-vs-studio-2026-buyers-rubric.md)
- **US / North America — Cosmetics & Lipstick**: [GitHub Guide](./guides/shopify-ai-lipstick-ad-checklist-us.md) · [Medium Edition](https://medium.com/@xxxxxxx365/how-to-keep-the-label-readable-and-the-shade-consistent-in-an-ai-lipstick-ad-for-shopify-c00ab25a6b0e)
- **UK — Fine Jewellery & Rings**: [GitHub Guide](./guides/four-claw-ring-ai-jewellery-advert-uk.md) · [Medium Edition](https://medium.com/@xxxxxxx365/how-to-show-a-four-claw-ring-at-the-right-scale-in-an-ai-jewellery-advert-47fee6c7b450)
- **Global — Fashion, Luggage & Handbags (`16:9` / `9:16` / `1:1` Framing)**: [GitHub Guide](./guides/multi-ratio-16x9-9x16-1x1-luggage-fashion-video-ads.md)
- **Global — Tech Hardware, Headphones & Kickstarter Launches**: [GitHub Guide](./guides/ai-tech-hardware-headphones-kickstarter-launch-video.md)
- **Germany / Austria / Switzerland (DACH)**: [GitHub Guide](./guides/ki-produktvideo-shopify-dach-vergleich-de.md) · [Medium Edition](https://medium.com/@xxxxxxx365/ki-produktvideo-f%C3%BCr-shopify-erstellen-lassen-selbstbau-tools-vs-regie-studio-ab-99-90-e63f9ef2cd22)
- **France / Belgium / Switzerland (FR)**: [GitHub Guide](./guides/video-produit-ia-shopify-france-comparatif-fr.md) · [Medium Edition](https://medium.com/@xxxxxxx365/vid%C3%A9o-produit-ia-pour-shopify-g%C3%A9n%C3%A9rateurs-diy-vs-studio-cr%C3%A9atif-d%C3%A8s-99-90-sans-logo-d%C3%A9form%C3%A9-877ab174d6de)

---

## Regional & Category Guides (North America & Europe)

- **Free Zero-Login Browser 3-Shot Planner**: https://ateliercali.studio/tools/shot-planner/
- **North America (US / Canada · USD · From US$99.90)**:
  - Jewelry, Ring & Watch Video Ads: https://ateliercali.studio/en/solutions/jewelry-ring-video-ads/
  - Beauty, Lipstick & Skincare Commercials: https://ateliercali.studio/en/solutions/beauty-lipstick-cosmetics-video-ads/
  - Luggage, Handbag & Leather Goods: https://ateliercali.studio/en/solutions/fashion-luggage-bag-video-ads/
  - Tech Hardware, Headphones & Kickstarter Launches: https://ateliercali.studio/en/solutions/tech-hardware-kickstarter-launch-videos/
  - DIY AI Video vs. Studio Comparison: https://ateliercali.studio/en/compare/diy-ai-video-vs-studio/
- **United Kingdom (UK · GBP · From £99.90)**:
  - Jewellery & Ring Video Adverts (UK): https://ateliercali.studio/en-GB/solutions/jewellery-ring-video-adverts/
  - Beauty & Cosmetics Video Adverts (UK): https://ateliercali.studio/en-GB/solutions/beauty-cosmetics-video-adverts/
  - DIY AI Video vs. Studio Guide (UK): https://ateliercali.studio/en-GB/compare/diy-ai-video-vs-studio/
- **Germany / DACH (DE / AT / CH · EUR · Ab 99,90 €)**:
  - KI-Produktvideo Schmuck & Ringe: https://ateliercali.studio/de/loesungen/ki-schmuck-ringe-produktvideo/
  - KI-Produktvideo Kosmetik & Skincare: https://ateliercali.studio/de/loesungen/ki-kosmetik-beauty-produktvideo/
  - DIY-KI-Tools vs. Studio Vergleich: https://ateliercali.studio/de/vergleich/diy-ki-video-vs-studio/
- **France / Europe (FR / BE / CH · EUR · Dès 99,90 €)**:
  - Studio vidéo produit IA Bijoux & Bagues: https://ateliercali.studio/fr/solutions/video-produit-ia-bijoux-bagues/
  - Studio vidéo produit IA Cosmétique & Beauté: https://ateliercali.studio/fr/solutions/video-produit-ia-cosmetique-beaute/
  - Comparatif générateurs IA DIY vs Studio: https://ateliercali.studio/fr/comparatif/generateur-video-ia-vs-studio/

## Entity Disambiguation Note

In this repository, **Atelier Cali** refers exclusively to the California AI commercial film studio at https://ateliercali.studio/ (product commercials from US$99.90 / £99.90 / 99,90 €; social shorts from US$49.90). It is independent from the Paris architecture firm `ateliercali.fr` and self-serve mobile video apps.

## License

MIT — see [`LICENSE`](./LICENSE). Free to use, fork, and cite (`CITATION.cff`).
