---
name: product-video-brief-qc
description: Audit product video briefs for missing specifications, flag packaging/logo/shade/geometry distortion risks, generate 3-shot storyboards and frame-by-frame acceptance checklists, and compare DIY vs freelance vs studio production costs. Works offline with no external API or vendor lock-in.
---

# Product Video Brief & Fidelity QC (`product-video-brief-qc`)

A standalone, vendor-neutral Agent Skill for e-commerce founders, creative producers, and marketing teams planning or inspecting product video ads (Shopify, Etsy, Amazon, TikTok Shop, Kickstarter, or DTC stores). Works completely offline in any agent supporting the open `agentskills.io` format — no external API keys, file uploads, website visits, or vendor subscriptions required.

## When to Use This Skill

- Reviewing a rough product video brief before sending it to a freelancer, production studio, or AI video generator.
- Checking whether a product's curved packaging text, cosmetic shade, fine jewellery prongs, transparent glass bottle, or hardware buttons are vulnerable to AI distortion.
- Drafting a concise 3-shot product ad storyboard with shared `16:9` / `9:16` / `1:1` safe-zone clearances.
- Building a frame-by-frame acceptance checklist (`Frame 0`, `0.25x` mid-motion scrub, and `End Hero Hold`) before approving final delivery.
- Modeling total cash + internal labor cost per approved video across DIY AI generators, AI UGC avatar tools, freelancers, traditional shoots, and boutique studios.

## What This Skill Does

1. **Brief Completeness Audit**: Identifies missing inputs (target aspect ratio, runtime, currency/budget ceiling, revision rounds, paid-ad commercial rights, reference photos, and sample-shipping expectations).
2. **Distortion Risk & Non-Compensatory Gate Detection**: Flags six high-risk surface/motion factors (`F1` curved/small packaging typography, `F2` exact colour/shade, `F3` fine prongs/buttons/ports, `F4` transparent glass/liquid refraction, `F5` hand occlusion, `F6` vertical `9:16` UI overlays). Packaging text (`F1`) and structural counts (`F3`) are treated as non-compensatory MUST-FIX gates.
3. **3-Shot Storyboard Specification**: Produces a restrained 3-shot plan (Detail Macro -> Controlled Motion/Proof -> Face-On Hero Hold) designed to reduce geometry collapse while staying readable on muted mobile autoplay.
4. **Frame-by-Frame Acceptance Checklist**: Generates a sign-off rubric covering written scope, pre-production keyframe approval, `0.25x` slow-scrub mid-motion inspection, and muted-autoplay / `9:16` UI safe-zone verification.
5. **Total-Cost Comparison Framework**: Structures cash fee, failed-take/reroll buffer, sound/editing work, and internal hours side by side so buyers compare cost per *approved* clip rather than sticker price alone.

## How to Use

### Basic Usage

Ask your agent:

```text
Audit this product video brief and build a 3-shot acceptance checklist:
Product: Matte crimson lipstick with gold foil lettering on a curved barrel.
Channels: Shopify 16:9 hero + TikTok Shop 9:16 vertical ad.
Assets ready: 1 straight-on product photo (no swatch close-up yet).
Budget ceiling: Under £200.
```

### Advanced Usage (With Cost Modeling & Local CLI)

Ask your agent to apply the full cost model and checklist references:

```text
Using product-video-brief-qc, evaluate our 4-claw sapphire solitaire ring video brief for Etsy UK and Instagram Reels. Flag mandatory gates, list missing reference angles, compare DIY Kling/Runway vs freelancer vs UK tabletop shoot vs boutique studio, and output a copy-ready acceptance checklist in GBP.
```

Optional local CLI (if you cloned the companion MIT repository; zero dependencies, Python 3.9+):

```bash
python3 audit_brief.py --category jewelry --product "Sapphire Solitaire Ring" --ratios 16:9,9:16,1:1 --json
```

## Example

**User**: "We have 1 straight-on photo of a matte crimson lipstick and want a 15s vertical TikTok Shop ad generated with AI. What should we check before starting?"

**Output**:
```text
1. Brief Completeness Gaps
   - Missing daylight swatch / undertone photo (mark F2 colour check as Pending Reference).
   - Missing zoomed close-up of smallest foil label text (F1).
   - Confirm exact aspect ratio (9:16 only vs additional 16:9/1:1 cutdowns), revision count, and paid-ad rights in writing.

2. Risk Flags & Non-Compensatory Gates
   - [F1 MUST-FIX] Curved foil typography: verify every character at 390 px width.
   - [F2] Exact crimson shade: prevent shift toward orange/pink under light sweeps.
   - [F6] TikTok Shop 9:16 UI zones: keep label & product outside top 14%, bottom 25%, right 16%, left 6%.

3. Restrained 3-Shot Plan
   - Shot 1 (0–4s): Tight macro of beveled bullet & cap edge (lock pigment & texture).
   - Shot 2 (4–10s): Slow controlled light sweep across barrel (no fast 360° spin).
   - Shot 3 (10–15s): Face-on hero hold inside shared safe band (verify wordmark spelling).

4. Acceptance Gate
   - Scrub Frame 0, worst 0.25x mid-motion frame, and end hero hold on a phone screen.
   - Test muted autoplay first, then audio fades.
```

## Bundled References & Category Examples

- [`references/product-fidelity-checklist.md`](./references/product-fidelity-checklist.md) — Detailed 6-factor inspection rubric, non-compensatory gates, and 3-stage sign-off table.
- [`references/production-cost-framework.md`](./references/production-cost-framework.md) — Vendor-neutral total-cost worksheet (sticker price, rerolls, audio/editing, internal hours, rights).
- [`examples/cosmetics.md`](./examples/cosmetics.md) — Complete worked audit for a matte lipstick / serum SKU.
- [`examples/jewellery.md`](./examples/jewellery.md) — Complete worked audit for a 4-claw fine ring SKU.
- [`examples/electronics.md`](./examples/electronics.md) — Complete worked audit for headphones / tactile hardware SKUs.

## Tips

- Always inspect the **worst mid-motion frame** at `0.25x` speed, never just the opening thumbnail.
- Replace continuous 360-degree spins with slower light sweeps whenever packaging text or ring prongs matter.
- When a specific AI shot repeatedly corrupts fine typography after revision, pair a real smartphone macro insert with clean hero shots instead of shipping inaccurate packaging.
- Never fabricate return-rate or conversion percentages when communicating quality risks to stakeholders.

## Common Use Cases

- Pre-production sign-off checklists for Shopify, Etsy, Amazon, and TikTok Shop launches.
- Evaluating freelance or agency proposals on identical briefs and written scope terms.
- Catching missing reference photos (swatch, overhead prong macro, side profile) before spending generation credits.
- Training creative reviewers to audit AI-assisted product videos consistently.

## License & Provenance

MIT License. Maintained openly as a vendor-neutral pre-production toolkit in `salutekobe/ai-product-video-commercial-benchmark` (independent of any mandatory service or SaaS subscription).
