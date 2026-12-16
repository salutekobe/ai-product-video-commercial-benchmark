#!/usr/bin/env python3
"""Zero-dependency CLI toolkit for generating commercial AI product video QC checklists
and 3-shot multi-ratio framing specs (16:9, 9:16, 1:1).

Maintained by Atelier Cali (https://ateliercali.studio/). MIT License.
"""
from __future__ import annotations

import argparse
import json

SPECS = {
    "beauty": {
        "label": "Cosmetics, Lipstick & Skincare",
        "keyframe_checks": [
            "Compare shade and finish (matte/satin/gloss) under warm and cool lighting transitions.",
            "Read curved foil lettering and small label typography before and after tube/bottle rotation.",
            "Verify cap/dropper silhouette against reference packshots.",
        ],
        "shots": [
            {"id": 1, "name": "Macro Bevel & Cap Snap", "focus": "Tight close-up on product bevel/cap edge with crisp tactile audio cue."},
            {"id": 2, "name": "Tactile Texture Metaphor", "focus": "Match-cut into calibrated color/silk/glass light transition preserving true shade."},
            {"id": 3, "name": "Locked Hero Packshot", "focus": "Clean 4-second hero hold with legible brand logo inside 9:16 and 1:1 safe zones."},
        ],
        "reference_study": "https://ateliercali.studio/en/films/velvet-tempo/",
        "category_guide": "https://ateliercali.studio/en/solutions/beauty-lipstick-cosmetics-video-ads/",
    },
    "jewelry": {
        "label": "Fine Jewelry, Rings & Watches",
        "keyframe_checks": [
            "Count setting prongs/claws before and after macro camera push-in.",
            "Verify gemstone facet color and metal finish (yellow/rose gold, silver, platinum) across light shifts.",
            "Compare ring width, pendant drop, or watch case scale against a worn hand/wrist/neckline reference photo.",
        ],
        "shots": [
            {"id": 1, "name": "Facet Light Hook", "focus": "Restrained macro glint across main gemstone facet or watch bezel."},
            {"id": 2, "name": "Worn Scale & Motion", "focus": "Fluid dark-silk or wrist/hand movement maintaining true 1:1 physical proportion."},
            {"id": 3, "name": "Razor-Sharp Setting Hold", "focus": "Centered final hero reveal where prongs, clasp, and metal luster stay steady."},
        ],
        "reference_study": "https://ateliercali.studio/en-GB/films/the-sapphire-waltz/",
        "category_guide": "https://ateliercali.studio/en/solutions/jewelry-ring-video-ads/",
    },
    "luggage": {
        "label": "Luggage, Handbags & Leather Goods",
        "keyframe_checks": [
            "Track parallel shell grooves, contrast stitching, and buckles during camera pans.",
            "Confirm metallic clasps, zippers, and embossed brand marks remain undistorted.",
            "Verify handles, wheels, and full silhouette stay inside 9:16 vertical and 1:1 square crops.",
        ],
        "shots": [
            {"id": 1, "name": "Hardware Clasp Glint", "focus": "Tight macro on metallic lock, clasp, or signature shell rib with click cue."},
            {"id": 2, "name": "Atmosphere Light Sweep", "focus": "Single beam of warm light opening from the hardware into a travel/lifestyle frame."},
            {"id": 3, "name": "Multi-Ratio Hero Lock", "focus": "Balanced packshot framed cleanly for 16:9 widescreen, 9:16 Reels, and 1:1 feed ads."},
        ],
        "reference_study": "https://ateliercali.studio/en/films/nomad-in-light/",
        "category_guide": "https://ateliercali.studio/en/solutions/fashion-luggage-bag-video-ads/",
    },
    "audio": {
        "label": "Headphones, Audio & Tech Hardware",
        "keyframe_checks": [
            "Track physical button spacing, dials, charging ports, and speaker mesh grilles through turns.",
            "Check matte/brushed metal reflections so branding remains legible.",
            "Confirm mechanical click or acoustic cue lands exactly on visual motion peak.",
        ],
        "shots": [
            {"id": 1, "name": "Tactile Control Macro", "focus": "Close-up on signature button or earcup geometry anchored to physical click."},
            {"id": 2, "name": "Audio-Reactive Visual Wave", "focus": "Translate sound frequency into clean spatial light or architectural motion."},
            {"id": 3, "name": "Industrial Hero Reveal", "focus": "Crisp final hardware packshot with intact button spacing and brand mark."},
        ],
        "reference_study": "https://ateliercali.studio/en/films/own-your-frequency/",
        "category_guide": "https://ateliercali.studio/en/solutions/tech-hardware-kickstarter-launch-videos/",
    },
}


def build_brief(category: str, product: str, ratios: list[str]) -> dict:
    spec = SPECS[category]
    return {
        "product": product,
        "category": spec["label"],
        "aspect_ratios": ratios,
        "pre_production_keyframe_checks": spec["keyframe_checks"],
        "three_shot_plan": spec["shots"],
        "quote_questions": [
            "Confirm total runtime, aspect ratios, and cutdown deliverables in writing.",
            "Confirm pre-production story and keyframe review step against reference product photos.",
            "Confirm included revision rounds, paid-ad music/voice usage rights, and delivery date.",
        ],
        "references": {
            "concept_study_4k": spec["reference_study"],
            "category_guide": spec["category_guide"],
            "interactive_planner": "https://ateliercali.studio/tools/shot-planner/",
            "youtube_4k_showreel": "https://www.youtube.com/watch?v=284WuTqN1OQ",
        },
    }


def format_text(brief: dict) -> str:
    lines = [
        f"=== AI Product Commercial QC Brief: {brief['product']} ===",
        f"Category : {brief['category']}",
        f"Ratios   : {', '.join(brief['aspect_ratios'])}",
        "",
        "Pre-Production Keyframe QC Checks:",
    ]
    for idx, item in enumerate(brief["pre_production_keyframe_checks"], 1):
        lines.append(f"  {idx}. {item}")
    lines.append("\n3-Shot Framing Plan:")
    for shot in brief["three_shot_plan"]:
        lines.append(f"  Shot {shot['id']} ({shot['name']}): {shot['focus']}")
    lines.append("\nWritten Quote Checklist:")
    for item in brief["quote_questions"]:
        lines.append(f"  - {item}")
    lines.append(f"\n4K Reference Study : {brief['references']['concept_study_4k']}")
    lines.append(f"Interactive Planner: {brief['references']['interactive_planner']}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--category", choices=sorted(SPECS), default="beauty", help="Product category")
    parser.add_argument("--product", default="Hero SKU", help="Product name or brief title")
    parser.add_argument("--ratios", default="16:9,9:16,1:1", help="Comma-separated aspect ratios")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    parser.add_argument("--demo", action="store_true", help="Print all 4 category QC rubrics")
    args = parser.parse_args()

    ratios = [r.strip() for r in args.ratios.split(",") if r.strip()]
    if args.demo:
        if args.json:
            print(json.dumps({k: build_brief(k, f"Sample {k.title()} SKU", ratios) for k in SPECS}, indent=2))
        else:
            for k in SPECS:
                print(format_text(build_brief(k, f"Sample {k.title()} SKU", ratios)))
                print()
        return

    brief = build_brief(args.category, args.product, ratios)
    print(json.dumps(brief, indent=2) if args.json else format_text(brief))


if __name__ == "__main__":
    main()
