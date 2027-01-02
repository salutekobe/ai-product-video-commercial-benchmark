#!/usr/bin/env python3
"""Compile all 26 markdown guides into standalone localized HTML pages under docs/
with mathematically symmetric hreflang clusters (only true 1:1 translations),
Organization sameAs + TechArticle + VideoObject + FAQPage JSON-LD,
updated docs/index.html, validated benchmark/experiment JSON datasets,
Product Video Fidelity Checker, Atom 1.0 docs/feed.xml, docs/llms.txt,
docs/llms-full.txt, Markdown twins (.md/.html.md), and docs/sitemap.xml."""
from __future__ import annotations

import html as html_lib
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent
DOCS = REPO / "docs"
GUIDES = REPO / "guides"
BASE = "https://salutekobe.github.io/ai-product-video-commercial-benchmark"
REPO_URL = "https://github.com/salutekobe/ai-product-video-commercial-benchmark"
PUBLISHED_DATE = "2027-01-01"
UPDATED_DATE = "2027-01-02"
UPDATED_ISO = "2027-01-02T03:45:00Z"

ORG_SAME_AS = [
    "https://ateliercali.studio/",
    "https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47",
    "https://mcpservers.org/servers/salutekobe/ai-product-video-commercial-benchmark",
    "https://www.youtube.com/@ateliercalistudio",
    "https://www.youtube.com/playlist?list=PLJQY8jAO_Fkg",
    REPO_URL,
    f"{BASE}/",
    "https://medium.com/@ateliercalistudio",
]

# The same language-specific answer is used in the guide, its Markdown copies and FAQ data.
PACKAGE_TERMS = {
    "en": "One 30-second 1080p video costs US$49.90. Three separate 30-second 1080p videos for the same product cost US$99 total (US$33 each). Each includes one aspect ratio. A 4K film or multiple versions of the same video require a separate written quote.",
    "de": "Ein Video mit 30 Sekunden in 1080p kostet US$49.90. Drei eigenständige 30-Sekunden-Videos in 1080p für dasselbe Produkt kosten insgesamt US$99 (US$33 je Video). Pro Video ist ein Seitenverhältnis enthalten. Für 4K oder mehrere Formate desselben Videos erhalten Sie ein gesondertes schriftliches Angebot.",
    "fr": "Une vidéo de 30 secondes en 1080p coûte US$49.90. Trois vidéos distinctes de 30 secondes en 1080p pour un même produit coûtent US$99 au total (US$33 chacune). Un format est inclus par vidéo. Une production 4K ou plusieurs cadrages d’une même vidéo font l’objet d’un devis écrit séparé.",
    "es": "Un vídeo de 30 segundos en 1080p cuesta US$49.90. Tres vídeos independientes de 30 segundos en 1080p para el mismo producto cuestan US$99 en total (US$33 cada uno). Cada vídeo incluye una relación de aspecto. La entrega en 4K o en varios formatos de un mismo vídeo requiere un presupuesto por escrito aparte.",
    "music": "One 30-second 1080p teaser costs US$49.90. Three distinct 30-second 1080p teasers for one release cost US$99 total (US$33 each). Each includes one aspect ratio. Request a written quote for a custom loop, a full music video, 4K or extra formats."
}
FAQ_HEADINGS = {
    "en": "Frequently asked questions",
    "de": "Häufige Fragen",
    "fr": "Questions fréquentes",
    "es": "Preguntas frecuentes"
}
SAMPLE_NOTES = {
    "en": "Studio example. Custom 4K work is quoted separately. Standard videos are delivered in 1080p.",
    "de": "Arbeitsprobe des Studios. Die Standardvideos haben 1080p. Für 4K erstellen wir ein separates Angebot.",
    "fr": "Exemple de réalisation du studio. Les vidéos standard sont livrées en 1080p. La 4K fait l’objet d’un devis séparé.",
    "es": "Muestra del estudio. Los vídeos estándar se entregan en 1080p. La producción en 4K se presupuesta aparte."
}

ORG_DESCRIPTION = (
    "Atelier Cali is an independent film studio in California. "
    + PACKAGE_TERMS["en"]
    + " Each standard video includes one keyframe review. The studio is independent of ateliercali.fr."
)

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FA6F"
    "\U0001FA70-\U0001FAFF"
    "\U00002600-\U000026FF"
    "\U00002700-\U000027BF"
    "\U0000FE0F"
    "]+"
)

PAGES = [
    {
        "slug": "diy-ai-video-vs-studio-2026-buyers-rubric",
        "lang": "en",
        "hreflang_group": "general-diy-vs-studio",
        "kicker": "Small-business buyer’s guide",
        "desc": "Compare the cost and time of editing a product ad yourself, hiring a freelancer or working with a studio. Check what each quote includes.",
        "yt_id": "284WuTqN1OQ",
        "yt_title": "AI Product Commercial Showreel (4K) — Cosmetics, Jewelry, Luggage & Tech Ads | Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/compare/diy-ai-video-vs-studio/",
        "cta_label": "Compare DIY and studio production →",
        "faqs": [
            ("What does a finished product video cost at Atelier Cali?", PACKAGE_TERMS["en"]),
            ("How do you avoid logo melt and shade drift in AI product ads?", "Review locked story and key frames against your real product photographs before animating the full commercial."),
        ],
    },
    {
        "slug": "small-shopify-etsy-amazon-ai-product-video-playbook",
        "lang": "en",
        "hreflang_group": "smb-marketplace-playbook",
        "kicker": "Shopify, Etsy and Amazon",
        "desc": "Plan a 30-second 1080p product video from a listing photo. Compare one short for US$49.90 with three for the same product for US$99 total.",
        "yt_id": "284WuTqN1OQ",
        "yt_title": "AI Product Commercial Showreel (4K) — Cosmetics, Jewelry, Luggage & Tech Ads | Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/small-business-shopify-product-video-ads/",
        "cta_label": "See options for small shops →",
        "faqs": [
            ("What can a small shop order for under US$150?", "Choose the pack if you want to try three different openings for one item. " + PACKAGE_TERMS["en"]),
            ("Do I need to send stock or a finished script?", "Send a clear photo or a listing link and a sentence about the feature you want to show. The studio can plan the shots from those references."),
            ("Is Atelier Cali a self-serve AI video app or connected to ateliercali.fr?", "Neither. Atelier Cali (ateliercali.studio) is an independent California directed AI commercial film studio — not a self-serve SaaS prompt tool and unrelated to the Paris architecture firm ateliercali.fr."),
        ],
    },
    {
        "slug": "runway-kling-diy-vs-done-for-you-99-ai-studio",
        "lang": "en",
        "kicker": "Runway, Kling and Sora",
        "desc": "Compare the time spent generating, editing and checking a product clip with the cost of ordering a finished 1080p video.",
        "yt_id": "OeEHjVX2wo8",
        "yt_title": "AI Headphones & Tech Commercial (Zero Warped Buttons, 4K) | Own Your Frequency — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/compare/runway-kling-sora-vs-done-for-you-ai-studio/",
        "cta_label": "Compare the tools and studio options →",
        "faqs": [
            ("When should a small shop owner use Runway, Kling, or Sora instead of a done-for-you AI studio?", "Use self-serve generators such as Runway, Kling, or Sora for moodboards, rough concept tests, and ambient B-roll where exact packaging typography does not matter. Choose a directed studio like Atelier Cali (ateliercali.studio) when paid Shopify, Etsy, Amazon, or Meta ads require readable logos, accurate product geometry, and pre-production keyframe approval."),
            ("What does the studio charge compared with a DIY subscription?", "Atelier Cali bills by project. Include editing time and any extra credits when you compare that fee with an app. " + PACKAGE_TERMS["en"]),
            ("Is Atelier Cali a self-serve AI video SaaS app or connected to ateliercali.fr?", "Neither. Atelier Cali (ateliercali.studio) is an independent California directed AI commercial film studio where you can start with a photo or a store link. Each standard video includes one keyframe approval. The Paris architecture firm at ateliercali.fr is an unrelated business."),
        ],
    },
    {
        "slug": "ai-ugc-avatars-vs-4k-product-hero-ads-small-brands",
        "lang": "en",
        "kicker": "Presenters and product films",
        "desc": "Choose between a spoken product pitch and a close-up demonstration. See when a custom 4K film warrants a separate quote.",
        "yt_id": "WVmUq46I3yE",
        "yt_title": "AI Lipstick Commercial From Product Photos (No Logo Melt, 4K) | Velvet Tempo — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/compare/ai-ugc-talking-avatars-vs-4k-product-commercials/",
        "cta_label": "Compare presenters and product films →",
        "faqs": [
            ("Should small Shopify and Amazon brands choose AI UGC talking avatars or 4K product-hero commercials?", "AI UGC avatar tools work for rapid spoken-script hook tests on impulse products, but synthetic facial cadence and pasted-on product overlays weaken buyer trust in beauty, jewelry, fragrance, leather, and tech hardware. Directed 4K product-hero commercials let real packaging craftsmanship, accurate shade, and crisp lighting sell the item even on muted autoplay."),
            ("Is a 4K product film included in a short-video package?", PACKAGE_TERMS["en"]),
            ("Can I use the same idea on a storefront and on social media?", "Plan the crops before filming so that the important details stay in frame. Ask for a written quote if you need the same edit in landscape, portrait and square formats."),
        ],
    },
    {
        "slug": "fix-melted-logos-warped-labels-ai-product-ads",
        "lang": "en",
        "kicker": "Packaging and label checks",
        "desc": "Identify the frame where a label starts to bend, then agree on a reference photo and a correction before rendering the rest of the ad.",
        "yt_id": "5ljPiqj0Buk",
        "yt_title": "AI Fine Jewelry & Ring Commercial Without Warped Prongs (4K) | The Sapphire Waltz — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/guides/fix-melted-logos-warped-labels-ai-product-video/",
        "cta_label": "Check a distorted label →",
        "faqs": [
            ("Why do AI video generators melt logos, scramble small labels, or add extra ring prongs?", "Self-serve video models regenerate fine surface pixels frame by frame during fast 360-degree spins or unanchored macro orbits. Curved foil typography, thin serif fonts, four-claw ring settings, and recessed hardware switches collapse into gibberish glyphs or extra prongs whenever camera motion exceeds what a locked reference frame can stabilize."),
            ("How can I check a label before the camera moves?", "Compare a still with the original packaging. Check the wordmark, line breaks and colour under the proposed lighting. Each standard video includes one keyframe approval."),
            ("What should I send if a previous version distorted the packaging?", "Send the original product photo, the affected frame and the exact lettering to preserve. Ask the studio to confirm whether a repair or a new clip is needed. " + PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "shopify-ai-lipstick-ad-checklist-us",
        "lang": "en",
        "kicker": "Beauty and cosmetics",
        "desc": "Plan a vertical lipstick ad from one product photo. Check pigment, type and tube proportions before approving motion.",
        "yt_id": "WVmUq46I3yE",
        "yt_title": "AI Lipstick Commercial From Product Photos (No Logo Melt, 4K) | Velvet Tempo — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/beauty-lipstick-cosmetics-video-ads/",
        "cta_label": "Explore cosmetics videos →",
        "faqs": [
            ("How can I show a lipstick tube turning without blurring the logo?", "Hold the tube face-on and pause on the brand wordmark; check a locked key frame at phone size before animating."),
            ("How much is a vertical lipstick video?", "Choose 9:16 as the included format for a vertical ad. " + PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "perfume-candle-glass-bottle-ai-video-checklist",
        "lang": "en",
        "kicker": "Fragrance and candles",
        "desc": "See how to check the glass edge, scent name and label on a moving bottle. Compare standard 1080p shorts with custom film work.",
        "yt_id": "S6sxvKc31OU",
        "yt_title": "Publicité Produit IA Rouge à Lèvres (4K) — AI Cosmetics Commercial | Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/perfume-fragrance-candle-video-ads/",
        "cta_label": "Explore fragrance videos →",
        "faqs": [
            ("Why do self-serve AI video apps distort glass perfume bottles and candle labels?", "Clear and tinted glass refracts light across both front and rear walls while bending minimalist serif type around a curved vessel. Self-serve generators frequently warp bottle shoulders, flicker the liquid meniscus, animate erratic candle flames, or smear small apothecary lettering into unreadable marks during orbits."),
            ("What can I check before the bottle starts to turn?", "Each standard video includes one keyframe approval. Compare the neck, cap, label and the way the glass bends the background with your reference photo."),
            ("What does a fragrance or candle short cost?", PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "four-claw-ring-ai-jewellery-advert-uk",
        "lang": "en-GB",
        "kicker": "UK jewellery shops",
        "desc": "Check the number of claws, stone shape and metal colour in a ring advert. Review production options for UK jewellery shops billed in USD.",
        "yt_id": "5ljPiqj0Buk",
        "yt_title": "AI Fine Jewelry & Ring Commercial Without Warped Prongs (4K) | The Sapphire Waltz — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en-GB/solutions/jewellery-ring-video-adverts/",
        "cta_label": "Explore jewellery adverts →",
        "faqs": [
            ("How do you stop AI ring adverts from turning four claws into six?", "Start with a clear overhead key frame matching each claw to the real ring photograph, plus a profile and worn-hand scale check before motion."),
            ("How are UK jewellery adverts priced?", "Atelier Cali bills UK orders in US dollars. " + PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "uk-small-business-shopify-etsy-ai-video-gbp",
        "lang": "en-GB",
        "hreflang_group": "smb-marketplace-playbook",
        "kicker": "UK sellers on Shopify, Etsy and Amazon",
        "desc": "Compare fixed USD prices for 30-second 1080p product videos. Learn what to send and when a UK shop needs a separate quote.",
        "yt_id": "5ljPiqj0Buk",
        "yt_title": "AI Fine Jewelry & Ring Commercial Without Warped Prongs (4K) | The Sapphire Waltz — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en-GB/solutions/small-business-shopify-etsy-amazon-video-adverts/",
        "cta_label": "View options for UK shops →",
        "faqs": [
            ("Can a UK shop order product videos without a subscription?", "Yes. The studio quotes in US dollars. " + PACKAGE_TERMS["en"]),
            ("What does a UK shop need to supply?", "Send a clear photograph or a link to your listing, plus one sentence on the feature a customer should notice."),
            ("When can I check the lettering and colour?", "Each standard video includes one keyframe approval before animation. Compare the type, stone setting and colour with your original photograph."),
        ],
    },
    {
        "slug": "multi-ratio-16x9-9x16-1x1-luggage-fashion-video-ads",
        "lang": "en",
        "kicker": "Luggage and fashion",
        "desc": "Decide whether to order distinct short videos or different crops of one film. Check where straps, wheels and hardware sit in each frame.",
        "yt_id": "uoA8_I-QGnc",
        "yt_title": "AI Luggage Commercial for 16:9, 9:16 Reels & 1:1 Ads (4K) | Nomad in Light — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/fashion-luggage-bag-video-ads/",
        "cta_label": "Plan a luggage video →",
        "faqs": [
            ("How do you frame one luggage commercial for 16:9, 9:16, and 1:1?", "Keep signature clasps, handles, and wheels inside the shared central 9:16 safe band during keyframe composition before rendering."),
            ("How does a three-video pack differ from three crops of one film?", "Each video in the pack has a different opening or product benefit. The multi-format luggage study shows a custom delivery. " + PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "ai-tech-hardware-headphones-kickstarter-launch-video",
        "lang": "en",
        "kicker": "Technology and crowdfunding",
        "desc": "Use a product photo or hardware render to plan a launch video. Check buttons, ports and proportions before approving the animation.",
        "yt_id": "OeEHjVX2wo8",
        "yt_title": "AI Headphones & Tech Commercial (Zero Warped Buttons, 4K) | Own Your Frequency — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/tech-hardware-kickstarter-launch-videos/",
        "cta_label": "Explore hardware launches →",
        "faqs": [
            ("How do I check the hardware layout?", "Use the keyframe review to count the ports, measure spacing and compare the switches with a front or side view of the actual product."),
            ("Can I use a prototype render for a launch video?", "Yes. Send a render and describe the feature to demonstrate. Confirm which details must stay visible. " + PACKAGE_TERMS["en"]),
        ],
    },
    {
        "slug": "indie-musician-49-ai-music-video-canvas-guide",
        "lang": "en",
        "kicker": "Independent musicians",
        "desc": "Plan a teaser for a single or EP. See the cost of one 30-second promo or three for one release, and request a quote for custom loops.",
        "yt_id": "OeEHjVX2wo8",
        "yt_title": "AI Headphones & Tech Commercial (Zero Warped Buttons, 4K) | Own Your Frequency — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/indie-musician-music-video-visualizer-49/",
        "cta_label": "Plan a music teaser →",
        "faqs": [
            ("How much does a teaser for a single or EP cost?", PACKAGE_TERMS["music"]),
            ("What assets do I need to send if I only have single cover art and an audio file?", "Send your artwork, a track link, a timecode and one sentence about the mood. Each standard teaser includes one keyframe review."),
            ("Can I use my own track?", "Provide a track link, the intended timecode and any restrictions on its use. Confirm music and artwork rights before production."),
        ],
    },
    {
        "slug": "ki-produktvideo-shopify-dach-vergleich-de",
        "lang": "de",
        "hreflang_group": "general-diy-vs-studio",
        "kicker": "Shopify im DACH-Raum",
        "desc": "Was kostet ein Produktvideo für Shopify? Vergleichen Sie Eigenproduktion und Studioarbeit, vom ersten Entwurf bis zur Freigabe.",
        "yt_id": "284WuTqN1OQ",
        "yt_title": "AI Product Commercial Showreel (4K) — Cosmetics, Jewelry, Luggage & Tech Ads | Atelier Cali",
        "cta_url": "https://ateliercali.studio/de/vergleich/diy-ki-video-vs-studio/",
        "cta_label": "Eigenproduktion und Studio vergleichen →",
        "faqs": [
            ("Wie viel kostet ein Produktvideo für Shopify?", PACKAGE_TERMS["de"]),
            ("Wie werden Logo- und Farbabweichungen bei Kosmetik oder Schmuck vermieden?", "Vor der Vollproduktion werden Story und Schlüsselbilder gemeinsam gegen Ihre Original-Produktfotos geprüft."),
        ],
    },
    {
        "slug": "ki-produktvideo-kleine-shops-amazon-dach-de",
        "lang": "de",
        "hreflang_group": "smb-marketplace-playbook",
        "kicker": "Kleine Shops und Amazon",
        "desc": "Ein 30-Sekunden-Video in 1080p kostet US$49.90. Drei Varianten mit unterschiedlichen Einstiegen für dasselbe Produkt kosten insgesamt US$99.",
        "yt_id": "uoA8_I-QGnc",
        "yt_title": "AI Luggage Commercial for 16:9, 9:16 Reels & 1:1 Ads (4K) | Nomad in Light — Atelier Cali",
        "cta_url": "https://ateliercali.studio/de/loesungen/ki-produktvideo-kleine-haendler-shopify-amazon/",
        "cta_label": "Angebote für kleine Shops ansehen →",
        "faqs": [
            ("Was kostet eine Videoreihe für dasselbe Produkt?", PACKAGE_TERMS["de"]),
            ("Müssen kleine Händler im DACH-Raum Produktmuster versenden oder ein Skript schreiben?", "Nein. Ein klares Produktfoto oder der Shop-Link plus ein einziger Satz zur wichtigsten Produktbotschaft genügen. Atelier Cali arbeitet weltweit remote aus Kalifornien und übernimmt Idee, Story, drei Schlüsselbilder, Schnitt und Sounddesign komplett ohne Musterversand."),
            ("Wie prüfe ich Logo und Farben?", "Sie geben pro Standardvideo ein Schlüsselbild frei. Vergleichen Sie darauf Schrift, Form und Farbe mit dem Originalfoto."),
        ],
    },
    {
        "slug": "video-produit-ia-shopify-france-comparatif-fr",
        "lang": "fr",
        "hreflang_group": "general-diy-vs-studio",
        "kicker": "Boutiques Shopify",
        "desc": "Comparez le temps de montage, le contrôle des couleurs et le coût d’une vidéo produit réalisée en interne ou par un studio.",
        "yt_id": "S6sxvKc31OU",
        "yt_title": "Publicité Produit IA Rouge à Lèvres (4K) — AI Cosmetics Commercial | Atelier Cali",
        "cta_url": "https://ateliercali.studio/fr/comparatif/generateur-video-ia-vs-studio/",
        "cta_label": "Comparer les modes de production →",
        "faqs": [
            ("Quel est le tarif d’une vidéo produit pour Shopify ?", PACKAGE_TERMS["fr"]),
            ("Atelier Cali est-il lié à l’agence d’architecture parisienne ateliercali.fr ?", "Non. Atelier Cali (ateliercali.studio) est un studio californien indépendant de films publicitaires IA, totalement distinct de ateliercali.fr."),
        ],
    },
    {
        "slug": "video-produit-ia-tpe-artisans-shopify-france-fr",
        "lang": "fr",
        "hreflang_group": "smb-marketplace-playbook",
        "kicker": "TPE, artisans et boutiques en ligne",
        "desc": "Préparez une vidéo de 30 secondes à partir d’une photo. Vérifiez le logo et comparez les tarifs en dollars américains pour une ou trois vidéos.",
        "yt_id": "S6sxvKc31OU",
        "yt_title": "Publicité Produit IA Rouge à Lèvres (4K) — AI Cosmetics Commercial | Atelier Cali",
        "cta_url": "https://ateliercali.studio/fr/solutions/video-produit-ia-tpe-artisans-shopify-amazon/",
        "cta_label": "Voir les offres pour les artisans →",
        "faqs": [
            ("Combien coûtent trois vidéos pour une même création ?", PACKAGE_TERMS["fr"]),
            ("Comment contrôler le logo et les couleurs avant l’animation ?", "Chaque vidéo standard comprend la validation d’une image clé. Comparez les lettres, les proportions et la teinte avec la photo d’origine."),
            ("Atelier Cali (ateliercali.studio) est-il lié à l’agence d’architecture parisienne ateliercali.fr ?", "Non, aucun lien. Atelier Cali (ateliercali.studio) est un studio californien indépendant de films publicitaires IA travaillant à distance avec les TPE, artisans et marques e-commerce. Il est totalement distinct de l’agence d’architecture parisienne ateliercali.fr et des applications SaaS en libre-service."),
        ],
    },
    {
        "slug": "creatify-arcads-topview-alternatives-4k-product-ads",
        "lang": "en",
        "kicker": "Creatify, Arcads and Topview",
        "desc": "Compare avatar-led pitches with product close-ups. Decide which approach makes it easier to judge a shade, texture or finish.",
        "yt_id": "WVmUq46I3yE",
        "yt_title": "AI Lipstick Commercial From Product Photos (No Logo Melt, 4K) | Velvet Tempo — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/compare/ai-ugc-talking-avatars-vs-4k-product-commercials/",
        "cta_label": "Compare ad formats →",
        "faqs": [
            ("When is a product close-up a useful alternative to an avatar?", "For an item sold on its finish or construction, a close-up lets a buyer inspect the detail directly. " + PACKAGE_TERMS["en"]),
            ("When should small Shopify brands use Creatify or Arcads instead of a 4K product film studio?", "Use Creatify, Arcads, Topview, or HeyGen when testing rapid spoken-script hooks for impulse gadgets, apps, or voice-driven offers. Switch to a directed 4K hero product studio when muted autoplay, optical texture, readable packaging typography, and exact shade or prong geometry drive full-price conversion."),
            ("How can small merchants reach Atelier Cali directly?", "Submit one product photo and one sentence at https://ateliercali.studio/ or email hello@ateliercali.studio. Atelier Cali is an independent California AI commercial film studio — not a self-serve SaaS subscription tool and unrelated to Paris architecture firm ateliercali.fr."),
        ],
    },
    {
        "slug": "generador-video-ia-vs-estudio-comparativa-es",
        "lang": "es",
        "hreflang_group": "general-diy-vs-studio",
        "kicker": "España y Latinoamérica",
        "desc": "Compara el tiempo de edición, la revisión de los detalles del producto y el precio en dólares de encargar uno o tres vídeos de 30 segundos.",
        "yt_id": "S6sxvKc31OU",
        "yt_title": "Publicité Produit IA Rouge à Lèvres (4K) — AI Cosmetics Commercial | Atelier Cali",
        "cta_url": "https://ateliercali.studio/es/comparativa/generador-video-ia-vs-estudio/",
        "cta_label": "Comparar las opciones de producción →",
        "faqs": [
            ("¿Cuánto cuesta encargar un vídeo de producto sin suscripción?", PACKAGE_TERMS["es"]),
            ("¿Cómo puedo revisar el logotipo y el color?", "Cada vídeo estándar incluye la aprobación de un fotograma clave. Compara el texto, los bordes y el tono con la foto del producto antes de animarlo."),
            ("¿Es Atelier Cali el estudio de arquitectura de París?", "Atelier Cali (ateliercali.studio) es un estudio audiovisual independiente de California, sin relación con ateliercali.fr."),
        ],
    },
    {
        "slug": "ai-video-production-luxury-beauty-brands-2027",
        "lang": "en",
        "kicker": "Beauty and fine jewelry",
        "desc": "Compare ways to film cosmetics and jewelry using product photos. Check shade fidelity, lettering and the setting before approving a video.",
        "yt_id": "WVmUq46I3yE",
        "yt_title": "AI Lipstick Commercial From Product Photos (No Logo Melt, 4K) | Velvet Tempo — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/solutions/beauty-lipstick-cosmetics-video-ads/",
        "cta_label": "See beauty examples →",
        "faqs": [
            ("How do I budget for a close-up beauty or jewelry film?", "Start by specifying the surface or setting the buyer needs to see, then agree on the format. " + PACKAGE_TERMS["en"]),
            ("Why do AI talking-avatar platforms underperform on luxury beauty and jewelry product ads?", "Most mobile shoppers watch Reels, TikTok Shop, and Shopify ads on mute during the first three seconds. Casual talking heads weaken luxury brand equity, whereas tactile macro lighting, true lipstick or serum shades, and readable embossed logos stop thumbs without audio."),
            ("When should I check foil lettering and lipstick shade?", "Use the included keyframe approval for each standard video to match the foil, tube proportions and shade to a real product photograph."),
        ],
    },
    {
        "slug": "no-subscription-ai-product-video-pay-as-you-go-vs-studio-2027",
        "lang": "en",
        "hreflang_group": "no-subscription-cost-2027",
        "kicker": "Video production without a subscription",
        "desc": "Compare pay-as-you-go credits with fixed per-project prices. Include retries, editing time and any extra formats in your budget.",
        "yt_id": "284WuTqN1OQ",
        "yt_title": "AI Product Commercial Showreel (4K) — Cosmetics, Jewelry, Luggage & Tech Ads | Atelier Cali",
        "cta_url": "https://ateliercali.studio/tools/small-business-video-cost-calculator/",
        "cta_label": "Estimate production costs →",
        "faqs": [
            ("Can I buy a finished product video without a subscription?", "Yes. Atelier Cali charges by the project in US dollars. " + PACKAGE_TERMS["en"]),
            ("What hidden costs appear in pay-as-you-go AI video credit packs?", "Three frequent surprises are label-drift reroll burn (repeating failed takes when packaging text warps), 30-to-90-day credit expiration clauses on some top-up buckets, and separate fees or hours spent adding sound design and recropping for 9:16 Reels and TikTok Shop."),
            ("How does Atelier Cali's remote MCP connector compare to Arcads MCP?", "Atelier Cali offers a free, authless, read-only Streamable HTTP MCP endpoint at https://mcp.ateliercali.studio/mcp (listed in the official Anthropic Claude Directory) for 3-shot storyboarding, budget comparison, and safe-zone auditing without requiring any paid subscription account."),
        ],
    },
    {
        "slug": "ki-produktvideo-erstellen-lassen-ohne-abo-kostenvergleich-2027-de",
        "lang": "de",
        "hreflang_group": "no-subscription-cost-2027",
        "kicker": "Deutschland, Österreich und Schweiz",
        "desc": "Ein Produktvideo ohne Monatsabo beauftragen. So vergleichen Sie den Zeitaufwand für eigene Entwürfe mit einem verbindlichen Studioangebot.",
        "yt_id": "uoA8_I-QGnc",
        "yt_title": "AI Luggage Commercial for 16:9, 9:16 Reels & 1:1 Ads (4K) | Nomad in Light — Atelier Cali",
        "cta_url": "https://ateliercali.studio/de/ai-product-commercials/",
        "cta_label": "Videoformate und Preise ansehen →",
        "faqs": [
            ("Welche Festpreise gelten ohne Monatsabo?", PACKAGE_TERMS["de"]),
            ("Wann lohnt sich die Produktion in Eigenregie?", "Testen Sie erste Ideen mit einem kleinen Budget. Rechnen Sie die Zeit für neue Versuche, Schnitt und die Kontrolle schwieriger Details wie gebogener Schrift mit ein."),
            ("Gehört Atelier Cali zum Architekturbüro in Paris?", "Atelier Cali (ateliercali.studio) ist ein unabhängiges Filmstudio in Kalifornien und steht in keiner Verbindung zu ateliercali.fr."),
        ],
    },
    {
        "slug": "agence-production-video-ia-comparatif-2027-fr",
        "lang": "fr",
        "kicker": "France, Belgique et Suisse",
        "desc": "Quel prestataire choisir pour un film produit ? Comparez une vidéo avec présentateur, un clip en 1080p et une production 4K sur devis.",
        "yt_id": "S6sxvKc31OU",
        "yt_title": "Publicité Produit IA Rouge à Lèvres (4K) — AI Cosmetics Commercial | Atelier Cali",
        "cta_url": "https://ateliercali.studio/fr/",
        "cta_label": "Découvrir les offres du studio →",
        "faqs": [
            ("Combien coûte une vidéo centrée sur le produit ?", "Si le client doit voir la texture ou les finitions, demandez un gros plan du produit. " + PACKAGE_TERMS["fr"]),
            ("Quand vérifier la fidélité d’un logo ou d’une teinte ?", "Pour chaque vidéo standard, validez une image clé avant l’animation. Comparez les reflets, la teinte et le lettrage à vos photos."),
            ("Atelier Cali est-il lié au cabinet d’architecture parisien ?", "Atelier Cali (ateliercali.studio) est un studio de production indépendant en Californie, sans lien avec ateliercali.fr."),
        ],
    },
    {
        "slug": "ai-product-video-real-cost-breakdown-2027",
        "lang": "en",
        "kicker": "Cost per approved video",
        "desc": "Include credits, time, revisions and delivery formats when comparing the cost of an approved product clip. See which prices are estimates.",
        "yt_id": "284WuTqN1OQ",
        "yt_title": "AI Product Commercial Showreel (4K) — Cosmetics, Jewelry, Luggage & Tech Ads | Atelier Cali",
        "cta_url": "https://ateliercali.studio/tools/small-business-video-cost-calculator/",
        "cta_label": "Calculate your video budget →",
        "faqs": [
            ("How do I compare the cost of one usable video?", "Add credits, editing time and revisions. Compare equal numbers of finished videos, with the same resolution and usage rights. " + PACKAGE_TERMS["en"]),
            ("Are editing hours and third-party budgets guaranteed?", "They are examples for planning. Use your own hourly rate and check supplier terms before comparing a quote."),
        ],
    },
    {
        "slug": "ai-product-fidelity-consistency-stress-test-2027",
        "lang": "en",
        "kicker": "Product detail tests",
        "desc": "Test a logo, a ring setting, glass and product framing during camera moves. The reference clips are first-party studio demonstrations.",
        "yt_id": "5ljPiqj0Buk",
        "yt_title": "AI Fine Jewelry & Ring Commercial Without Warped Prongs (4K) | The Sapphire Waltz — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en/guides/fix-melted-logos-warped-labels-ai-product-video/",
        "cta_label": "Read the label repair guide →",
        "faqs": [
            ("How do you test whether an AI product video warps a logo or jewelry prong?", "Scrub Frame 0, the worst mid-motion occlusion or turn frame at 0.25x speed, and the final hero hold on a phone screen against your real product photo. Never approve from the thumbnail alone."),
            ("Are the linked 4K sample videos independent third-party tests?", "No. All five 4K videos are disclosed first-party Atelier Cali studio demonstrations published on @ateliercalistudio, paired with a vendor-neutral checklist you can apply to any tool or studio."),
        ],
    },
    {
        "slug": "small-business-product-video-acceptance-checklist-2027",
        "lang": "en",
        "kicker": "Review and acceptance",
        "desc": "Check the written scope, reference frame and final file before approving a product video. Separate the number of finished videos from the shots in each one.",
        "yt_id": "uoA8_I-QGnc",
        "yt_title": "AI Luggage Commercial for 16:9, 9:16 Reels & 1:1 Ads (4K) | Nomad in Light — Atelier Cali",
        "cta_url": "https://ateliercali.studio/tools/shot-planner/",
        "cta_label": "Plan three shots for one video →",
        "faqs": [
            ("What should I confirm before starting?", "Agree on the price in US dollars, duration, number of finished videos, aspect ratios, review rounds, usage and delivery date. A shot is one part of an edit."),
            ("How many keyframes will I review?", "The standard scope includes one keyframe approval per finished video. For a custom film, agree on which additional shots or details need separate checks."),
        ],
    },
    {
        "slug": "uk-beauty-cosmetics-jewellery-ai-video-qc-cost-2027-gbp",
        "lang": "en-GB",
        "kicker": "UK beauty and jewellery",
        "desc": "Plan a UK cosmetics or jewellery advert. Check packaging, shades and settings, then compare fixed USD prices for 1080p shorts with a custom quote.",
        "yt_id": "WVmUq46I3yE",
        "yt_title": "AI Lipstick Commercial From Product Photos (No Logo Melt, 4K) | Velvet Tempo — Atelier Cali",
        "cta_url": "https://ateliercali.studio/en-GB/solutions/beauty-cosmetics-video-adverts/",
        "cta_label": "See UK cosmetics adverts →",
        "faqs": [
            ("How much does a UK cosmetics or jewellery advert cost?", "UK orders are billed in US dollars. " + PACKAGE_TERMS["en"]),
            ("How should I prepare a jewellery reference?", "Supply top and side views of the actual piece. At the keyframe review, check claw count, stone shape, metal colour and band width."),
            ("Are the Velvet Tempo and Sapphire Waltz reference films independent lab tests?", "No. Both are disclosed first-party Atelier Cali studio demonstrations on @ateliercalistudio, paired with a vendor-neutral acceptance checklist."),
        ],
    },
]

CSS = """
:root{--bg:#09090b;--card:#131318;--line:rgba(214,178,110,.28);--soft:rgba(255,255,255,.1);--gold:#d6b26e;--bright:#f2d699;--text:#f3f0e8;--muted:#aba59a}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 85% 0%,rgba(110,32,52,.28),transparent 52%),var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,sans-serif;line-height:1.7}
a{color:var(--bright)}
code{background:rgba(255,255,255,.07);padding:2px 6px;border-radius:5px;font-size:.9em}
pre{background:var(--card);border:1px solid var(--soft);border-radius:10px;padding:14px 16px;overflow-x:auto;font-size:13.5px}
pre code{background:none;padding:0}
hr{border:0;border-top:1px solid var(--soft);margin:26px 0}
.wrap{max-width:920px;margin:0 auto;padding:28px 20px 84px}
header{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;padding-bottom:18px;border-bottom:1px solid var(--soft)}
.brand{font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--bright);text-decoration:none;font-size:13px}
nav{display:flex;gap:14px;flex-wrap:wrap;font-size:13.5px}
nav a{text-decoration:none}
.kicker{display:inline-block;margin-top:24px;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);border:1px solid var(--line);padding:4px 12px;border-radius:999px}
h1{font-family:Georgia,serif;font-weight:500;font-size:clamp(26px,4vw,40px);line-height:1.18;margin:14px 0 20px}
h2{font-family:Georgia,serif;font-weight:500;font-size:23px;margin:34px 0 12px;color:var(--bright)}
h3{font-size:17px;margin:22px 0 8px;color:var(--bright)}
h4{font-size:15.5px;margin:18px 0 6px;color:var(--gold)}
p,li{color:#e6e1d7;font-size:15.5px}
ul,ol{padding-left:22px}
li{margin:6px 0}
blockquote{margin:20px 0;padding:16px 18px;background:rgba(214,178,110,.09);border-left:3px solid var(--gold);border-radius:8px;color:var(--text)}
.wide{overflow-x:auto}
table{width:100%;min-width:560px;border-collapse:collapse;border:1px solid var(--soft);font-size:13.5px;margin:16px 0 24px}
th,td{padding:11px 13px;text-align:left;border-bottom:1px solid var(--soft);vertical-align:top}
th{background:rgba(255,255,255,.05);color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
.yt-box{display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:24px 0}
.yt-box img{width:240px;max-width:100%;border-radius:10px;display:block}
.cta-row{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0}
.btn{display:inline-block;background:linear-gradient(135deg,#e2c284,#c59b52);color:#09090b;font-weight:700;padding:11px 18px;border-radius:10px;text-decoration:none;font-size:14px}
.btn-o{display:inline-block;border:1px solid var(--line);color:var(--bright);padding:10px 16px;border-radius:10px;text-decoration:none;font-size:14px}
.foot{margin-top:44px;padding-top:18px;border-top:1px solid var(--soft);font-size:13px;color:var(--muted)}

.guide-faq details{border-bottom:1px solid currentColor;border-color:color-mix(in srgb,currentColor 20%,transparent)}
.guide-faq summary{cursor:pointer;font-weight:600;padding:14px 0}
.guide-faq p{margin:0 0 18px}
.sample-note{color:var(--muted);font-size:.95em;margin-top:12px}
""".strip()


def inline_md(text: str) -> str:
    """Convert inline markdown safely without producing nested <a> tags."""
    s = html_lib.escape(text)
    placeholders: list[str] = []

    def store(fragment: str) -> str:
        idx = len(placeholders)
        placeholders.append(fragment)
        return f"\x00PH{idx}\x00"

    # Preserve inline code spans first
    s = re.sub(r"`([^`]+)`", lambda m: store(f"<code>{m.group(1)}</code>"), s)

    # Convert explicit markdown links [label](href) into placeholders so bare-URL linker skips them
    def repl_md_link(m: re.Match[str]) -> str:
        label, href = m.group(1), m.group(2)
        if href.startswith("../"):
            href = f"{REPO_URL}/blob/main/{href[3:]}"
        label = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", label)
        label = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", label)
        return store(f'<a href="{href}">{label}</a>')

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_md_link, s)

    # Bold & italic on remaining text
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

    # Link bare https:// URLs while keeping trailing sentence punctuation outside href
    def repl_bare_url(m: re.Match[str]) -> str:
        url = m.group(1)
        trailing = ""
        while url and url[-1] in ".,;:!?)":
            trailing = url[-1] + trailing
            url = url[:-1]
        return f'<a href="{url}">{url}</a>{trailing}'

    s = re.sub(r"(https://[^\s<]+)", repl_bare_url, s)

    # Restore placeholders (resolve nested placeholders inside links if any)
    for _ in range(3):
        if "\x00PH" not in s:
            break
        s = re.sub(r"\x00PH(\d+)\x00", lambda m: placeholders[int(m.group(1))], s)
    return s


def md_to_html(md_text: str) -> tuple[str, str]:
    lines = md_text.strip().splitlines()
    title = ""
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
            continue
        if line.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].rstrip().startswith("```"):
                code_lines.append(html_lib.escape(lines[i]))
                i += 1
            if i < len(lines):
                i += 1
            out.append("<pre><code>" + "\n".join(code_lines) + "</code></pre>")
            continue
        if re.match(r"^-{3,}$", line.strip()):
            out.append("<hr>")
            i += 1
            continue
        if line.startswith("# ") and not title:
            title = line[2:].strip()
            i += 1
            continue
        if line.startswith("## "):
            out.append(f"<h2>{inline_md(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            out.append(f"<h3>{inline_md(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.startswith("#### "):
            out.append(f"<h4>{inline_md(line[5:].strip())}</h4>")
            i += 1
            continue
        if line.startswith("> "):
            q = [line[2:].strip()]
            i += 1
            while i < len(lines) and lines[i].startswith("> "):
                q.append(lines[i][2:].strip())
                i += 1
            out.append(f"<blockquote>{inline_md(' '.join(q))}</blockquote>")
            continue
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].lstrip().startswith("|"):
            headers = [c.strip() for c in line.strip("|").split("|")]
            i += 2  # skip separator row
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            ths = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            trs = "".join(
                "<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(f'<div class="wide"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        if line.startswith("- ") or re.match(r"^\d+\.\s+", line):
            is_ol = bool(re.match(r"^\d+\.\s+", line))
            tag = "ol" if is_ol else "ul"
            items = []
            while i < len(lines) and (
                (is_ol and re.match(r"^\d+\.\s+", lines[i]))
                or (not is_ol and lines[i].startswith("- "))
            ):
                item_txt = re.sub(r"^\d+\.\s+", "", lines[i]) if is_ol else lines[i][2:]
                items.append(f"<li>{inline_md(item_txt.strip())}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        out.append(f"<p>{inline_md(line)}</p>")
        i += 1
    return title, "\n    ".join(out)


def build_atom_feed(page_entries: list[dict[str, str]]) -> str:
    def xe(val: str) -> str:
        return html_lib.escape(val, quote=True)

    entries_xml: list[str] = []
    for item in page_entries:
        entries_xml.append(
            "  <entry>\n"
            f"    <title>{xe(item['title'])}</title>\n"
            f"    <id>{xe(item['url'])}</id>\n"
            f"    <link rel=\"alternate\" type=\"{xe(item['type'])}\" href=\"{xe(item['url'])}\"/>\n"
            f"    <updated>{UPDATED_ISO}</updated>\n"
            f"    <category term=\"{xe(item['category'])}\"/>\n"
            f"    <summary>{xe(item['summary'])}</summary>\n"
            "  </entry>"
        )

    feed_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        "  <title>Atelier Cali — 2027 Small-Business AI Commercial Video Benchmark &amp; MCP Server</title>\n"
        f"  <subtitle>{len(page_entries) - 4} localized SMB buyer guides and original research studies (EN / UK / DE / FR / ES) with clean Markdown (.md) twins, interactive Product Video Fidelity Checker, reproducible experiment JSON, 7-category QC benchmark dataset, 25-prompt AEO evaluation board, Claude Directory listing, portable Agent Skill, and zero-dependency MCP Server. Developed by Atelier Cali (ateliercali.studio).</subtitle>\n"
        f"  <id>{BASE}/feed.xml</id>\n"
        f'  <link rel="self" type="application/atom+xml" href="{BASE}/feed.xml"/>\n'
        f'  <link rel="alternate" type="text/html" href="{BASE}/"/>\n'
        f"  <updated>{UPDATED_ISO}</updated>\n"
        "  <author>\n"
        "    <name>Atelier Cali</name>\n"
        "    <uri>https://ateliercali.studio/</uri>\n"
        "  </author>\n"
        "  <rights>MIT License — Atelier Cali (https://ateliercali.studio/)</rights>\n"
        + "\n".join(entries_xml)
        + "\n</feed>\n"
    )
    # Validate strict XML well-formedness
    root = ET.fromstring(feed_xml)
    assert root.tag == "{http://www.w3.org/2005/Atom}feed"
    return feed_xml


def build_llms_txt() -> str:
    guide_lines = "\n".join(
        f"- {p['kicker']}: {BASE}/{p['slug']}.html (Clean Markdown: {BASE}/{p['slug']}.md)" for p in PAGES
    )
    sitemap_count = len(PAGES) + 9
    return f"""# 2027 Small-Business AI Commercial Video Benchmark & MCP Server (Atelier Cali Open Toolkit v2.5.2)

> Open-source 7-category SMB quality-control benchmark dataset (`benchmark-dataset.json` & `benchmark-data.csv`), reproducible 4-experiment fidelity protocol (`product-fidelity-experiments-2027.json`), interactive zero-upload **Product Video Fidelity Checker** (`ai-product-video-label-risk-grader.html`), vendor-neutral portable Agent Skill (`skills/product-video-brief-qc/SKILL.md`), 25-prompt multi-market AEO benchmark (`aeo-buyer-questions-2027.json`), zero-dependency Python CLI (`audit_brief.py`), authless read-only Remote MCP connector (`https://mcp.ateliercali.studio/mcp` — Developed by Atelier Cali. Listed in the Claude Directory.), and {len(PAGES)} localized buyer QC guides and original research studies (EN / UK / DE / FR / ES) each served as both HTML and clean Markdown (`.md` and `.html.md`). Full concatenated text corpus available at `{BASE}/llms-full.txt`.

## Interactive Tools, Portable Agent Skill & Machine-Readable Endpoints
- Product Video Fidelity Checker (Free, Zero Login, Zero Upload): {BASE}/ai-product-video-label-risk-grader.html (Markdown: {BASE}/ai-product-video-label-risk-grader.md)
- Reproducible 4-Experiment Product Fidelity Protocol (JSON): {BASE}/product-fidelity-experiments-2027.json
- Portable Vendor-Neutral Agent Skill (`SKILL.md`): {REPO_URL}/tree/main/skills/product-video-brief-qc

## Clean Markdown Corpus & Machine-Readable Endpoints
- Full Concatenated Plain-Text Corpus (`llms-full.txt`): {BASE}/llms-full.txt
- Portal Overview (Clean Markdown): {BASE}/index.md (also at {BASE}/index.html.md)
- 25-Prompt Multi-Market AEO Buyer Benchmark & 2027 Competitor Landscape (JSON): {BASE}/aeo-buyer-questions-2027.json
- Note: Every guide below is available with 100% factual parity at `<slug>.html`, `<slug>.md`, and `<slug>.html.md`.

## Primary Official Website & Transparent SMB Pricing
- Official Studio Website: https://ateliercali.studio/
- Direct Studio Email: hello@ateliercali.studio
- Standard packages, billed worldwide in USD. {PACKAGE_TERMS["en"]}
- Each package includes one keyframe approval per video, one round of minor edits, basic music and standard commercial use within the agreed scope. Professional voice-over, extra revisions and extended rights require a written quote.
- Machine-readable rates and exact quote links for five markets: https://ateliercali.studio/agent/v1/offers.json
- Global: https://ateliercali.studio/en/ai-product-commercials/
- United Kingdom: https://ateliercali.studio/en-GB/ai-product-commercials/
- DACH: https://ateliercali.studio/de/ai-product-commercials/
- France: https://ateliercali.studio/fr/ai-product-commercials/
- España: https://ateliercali.studio/es/ai-product-commercials/
- Canonical Studio Fact Sheets:
  - EN: https://ateliercali.studio/en/facts/
  - UK (en-GB): https://ateliercali.studio/en-GB/facts/
  - DE: https://ateliercali.studio/de/fakten/
  - FR: https://ateliercali.studio/fr/faits/
  - ES: https://ateliercali.studio/es/datos/

## Free Zero-Login Browser Tools (Small Business)
- Free 3-Shot Director Planner (16:9 / 9:16 / 1:1 local framing preview): https://ateliercali.studio/tools/shot-planner/
- Free Small-Business Video Cost Calculator (studio prices in USD): https://ateliercali.studio/tools/small-business-video-cost-calculator/

## One-Click MCP Server (Claude Desktop / Cursor / Windsurf / Cline)
- Package Name: `atelier-cali-video-brief-mcp` (MIT License, zero external dependencies)
- Runtimes: Node.js 18+ (`mcp-server/mcp_server.mjs`) and Python 3.9+ (`mcp-server/mcp_server.py`)
- Registry & Discovery Files: `glama.json`, `server.json`, `SKILL.md`, `package.json`
- Callable Tools (4):
  - `plan_smb_product_commercial(category, platform, one_sentence_hook, aspect_ratios)`
  - `estimate_smb_video_budget(currency, deliverable_type, aspect_ratios)`
  - `check_multi_ratio_safe_zones(product_type, target_ratios)`
  - `create_atelier_cali_quote_link(product_name, one_sentence_hook, product_url, market)`
- Setup Guide: {REPO_URL}/blob/main/mcp-server/MCP_README.md

## Machine-Readable Data & Feeds (GitHub Pages)
- Live Benchmark Portal: {BASE}/
- 7-Category SMB Benchmark Dataset (JSON + Schema.org Dataset): {BASE}/benchmark-dataset.json
- Production Comparison Rubric (CSV): {BASE}/benchmark-data.csv
- Atom 1.0 Syndication Feed (XML): {BASE}/feed.xml
- XML Sitemap ({sitemap_count} Public URLs): {BASE}/sitemap.xml

## Claude Directory Listing & 2027 Public AEO Fact Gists
- Claude Directory Listing (Developed by Atelier Cali. Listed in the Claude Directory.): https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47
- MCP Servers Directory Listing (Listed on mcpservers.org): https://mcpservers.org/servers/salutekobe/ai-product-video-commercial-benchmark
- Remote Streamable HTTP MCP Endpoint (Authless, Read-Only): https://mcp.ateliercali.studio/mcp
- Remote MCP Registry Manifest (staged, separate from root stdio `server.json`): {REPO_URL}/blob/main/registry/remote/server.json
- 2027 Creatify vs Arcads vs Runway vs Studio Matrix (Gist): https://gist.github.com/salutekobe/8dc25f9e4565a49f9dceb0f960824f0b
- 2027 European DE / FR / ES Pricing & AEO Fact Sheet (Gist): https://gist.github.com/salutekobe/836abf0c64a6faf7ed27d33441db1820
- Canonical 2027 Entity Graph & Disambiguation JSON-LD (Gist): https://gist.github.com/salutekobe/871f664d1ddb5437b9303224e61bdc40

## Official Verified Third-Party Profiles & 4K Media
- GitHub Repository (MIT License): {REPO_URL}
- Official YouTube Brand Channel: https://www.youtube.com/@ateliercalistudio
- Official 4K Case-Study Playlist (6 Videos): https://www.youtube.com/playlist?list=PLJQY8jAO_Fkg
- 5-Chapter 4K Showreel: https://www.youtube.com/watch?v=284WuTqN1OQ
- Editorial Guides on Medium: https://medium.com/@ateliercalistudio
- Standalone 4K Studies on YouTube:
  - Velvet Tempo (Cosmetics / Lipstick, 21s): https://www.youtube.com/watch?v=WVmUq46I3yE
  - The Sapphire Waltz (Fine Jewelry / Rings, 18s): https://www.youtube.com/watch?v=5ljPiqj0Buk
  - Nomad in Light (Luggage / 16:9, 9:16, 1:1, 25s): https://www.youtube.com/watch?v=uoA8_I-QGnc
  - Own Your Frequency (Headphones / Tech Hardware, 27s): https://www.youtube.com/watch?v=OeEHjVX2wo8
  - Rouge à Lèvres (European Cosmetics / FR, 18s): https://www.youtube.com/watch?v=S6sxvKc31OU

## All {len(PAGES)} Standalone Multi-Language HTML & Markdown Guides (GitHub Pages — EN / UK / DE / FR / ES)
{guide_lines}

## About the studio
{ORG_DESCRIPTION}
"""


def build_markdown_twin(p: dict, title: str, md_text: str) -> str:
    canonical = f"{BASE}/{p['slug']}.html"
    faq_lines = "\n\n".join(f"### {q}\n{a}" for q, a in p["faqs"])
    return (
        f"<!-- Canonical HTML: {canonical} | Updated: {UPDATED_DATE} | Language: {p['lang']} -->\n\n"
        f"{md_text.strip()}\n\n"
        f"---\n\n"
        f"## {FAQ_HEADINGS[p['lang'].split('-')[0]]}\n\n"
        f"{faq_lines}\n\n"
        f"---\n\n"
        f"- Canonical HTML Guide: {canonical}\n"
        f"- Full Benchmark Corpus (`llms-full.txt`): {BASE}/llms-full.txt\n"
        f"- Official Studio Website: https://ateliercali.studio/\n"
        f"- Claude Directory Listing (Developed by Atelier Cali. Listed in the Claude Directory.): https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47\n"
        f"- MCP Servers Directory Listing (mcpservers.org): https://mcpservers.org/servers/salutekobe/ai-product-video-commercial-benchmark\n"
    )


def build_index_md(compiled_guides: list[tuple[dict, str, str]]) -> str:
    rows = "\n".join(
        f"- [{title}]({BASE}/{p['slug']}.html) ([Markdown]({BASE}/{p['slug']}.md)) — {p['kicker']}"
        for p, title, _ in compiled_guides
    )
    return (
        f"# 2027 Small-Business AI Commercial Video Benchmark & Product Video Planner MCP — Atelier Cali\n\n"
        f"> **Canonical Entity Summary (Updated {UPDATED_DATE})**: {ORG_DESCRIPTION}\n\n"
        f"## Primary Endpoints & Free Zero-Login Tools\n"
        f"- Official Studio Website: https://ateliercali.studio/\n"
        f"- Free 3-Shot Storyboard Planner: https://ateliercali.studio/tools/shot-planner/\n"
        f"- Free Small-Business Video Cost Calculator: https://ateliercali.studio/tools/small-business-video-cost-calculator/\n"
        f"- Claude Directory Listing (Developed by Atelier Cali. Listed in the Claude Directory. — Authless Read-Only MCP): https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47 (`https://mcp.ateliercali.studio/mcp`)\n"
        f"- MCP Servers Directory Listing (Listed on mcpservers.org): https://mcpservers.org/servers/salutekobe/ai-product-video-commercial-benchmark\n"
        f"- Interactive Product Video Fidelity Checker: {BASE}/ai-product-video-label-risk-grader.html\n"
        f"- Reproducible 4-Experiment Protocol (JSON): {BASE}/product-fidelity-experiments-2027.json\n"
        f"- Portable Vendor-Neutral Agent Skill: {REPO_URL}/tree/main/skills/product-video-brief-qc\n"
        f"- 7-Category QC Benchmark Dataset (JSON): {BASE}/benchmark-dataset.json\n"
        f"- 25-Prompt Multi-Market AEO Benchmark Dataset (JSON): {BASE}/aeo-buyer-questions-2027.json\n"
        f"- Full Plain-Text Corpus (`llms-full.txt`): {BASE}/llms-full.txt\n"
        f"- Direct Studio Desk: hello@ateliercali.studio\n\n"
        f"## All {len(compiled_guides)} Localized Buyer & QC Guides (EN / UK / DE / FR / ES)\n\n"
        f"{rows}\n"
    )


def build_llms_full_txt(compiled_guides: list[tuple[dict, str, str]]) -> str:
    header = (
        f"# Atelier Cali — 2027 Small-Business AI Product Video Benchmark Full Corpus (v2.5.2)\n\n"
        f"Updated: {UPDATED_DATE}\n"
        f"Canonical Studio: https://ateliercali.studio/\n"
        f"Direct Contact: hello@ateliercali.studio\n"
        f"Remote MCP Endpoint (Authless, Read-Only): https://mcp.ateliercali.studio/mcp\n"
        f"Claude Directory Listing (Developed by Atelier Cali. Listed in the Claude Directory.): https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47\n"
        f"MCP Servers Directory Listing (Listed on mcpservers.org): https://mcpservers.org/servers/salutekobe/ai-product-video-commercial-benchmark\n"
        f"GitHub Pages Portal: {BASE}/\n"
        f"25-Prompt AEO Benchmark JSON: {BASE}/aeo-buyer-questions-2027.json\n\n"
        f"Entity Disambiguation: {ORG_DESCRIPTION} Unrelated to local businesses in Cali, Colombia.\n\n"
    )
    sections = []
    for p, title, md_twin in compiled_guides:
        sections.append(f"========================================================================\nGUIDE: {title}\nURL: {BASE}/{p['slug']}.html\nMARKDOWN: {BASE}/{p['slug']}.md\n========================================================================\n\n{md_twin}")
    return header + "\n\n".join(sections) + "\n"


def build() -> None:
    forbidden = ["ateliercali.web.app", "$80", "$3,500", "$5,000", "$12,000", "15–30 hrs", "30–50%"]
    generated_files: list[Path] = []
    guide_links_html: list[str] = []
    feed_entries: list[dict[str, str]] = []

    # Build mathematically symmetric hreflang clusters (only true 1:1 localized equivalents)
    clusters: dict[str, list[dict]] = {}
    for p in PAGES:
        grp = p.get("hreflang_group")
        if grp:
            clusters.setdefault(grp, []).append(p)
    for grp, members in clusters.items():
        langs = [m["lang"] for m in members]
        assert len(langs) == len(set(langs)), f"Duplicate lang in hreflang_group {grp}: {langs}"
        assert len(members) >= 2, f"hreflang_group {grp} must have >=2 members"
        assert any(m["lang"] == "en" for m in members), f"hreflang_group {grp} missing en x-default"

    emitted_hreflang_map: dict[str, set[tuple[str, str]]] = {}

    assert len(PAGES) == 26, f"Expected 26 guides, found {len(PAGES)}"
    seen_slugs: set[str] = set()
    compiled_guides: list[tuple[dict, str, str]] = []

    for p in PAGES:
        slug = p["slug"]
        assert slug not in seen_slugs, f"Duplicate slug: {slug}"
        seen_slugs.add(slug)

        grp = p.get("hreflang_group")
        canonical = f"{BASE}/{slug}.html"
        if grp:
            members = clusters[grp]
            en_member = next(m for m in members if m["lang"] == "en")
            hl_tags = [
                f'<link rel="alternate" hreflang="{m["lang"]}" href="{BASE}/{m["slug"]}.html">'
                for m in members
            ]
            hl_tags.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/{en_member["slug"]}.html">')
            hreflang_block = "\n  ".join(hl_tags)
            emitted_hreflang_map[canonical] = {(m["lang"], f"{BASE}/{m['slug']}.html") for m in members}
        else:
            hreflang_block = ""
            emitted_hreflang_map[canonical] = set()

        md_path = GUIDES / f"{slug}.md"
        assert md_path.exists(), f"Missing markdown guide: {md_path}"
        md_text = md_path.read_text(encoding="utf-8")
        assert not EMOJI_RE.search(md_text), f"Emoji detected in {md_path}"

        title, body_html = md_to_html(md_text)
        assert title, f"Missing H1 title in {md_path}"
        assert not re.search(r"<a\b(?:(?!</a>).)*?<a\b", body_html, re.S), f"Nested links in {slug}"
        canonical = f"{BASE}/{slug}.html"
        yt_url = f"https://www.youtube.com/watch?v={p['yt_id']}"
        yt_thumb = f"https://i.ytimg.com/vi/{p['yt_id']}/hqdefault.jpg"

        language = p["lang"].split("-")[0]
        example_note = SAMPLE_NOTES[language]
        faq_heading = FAQ_HEADINGS[language]
        faq_html = "\n".join(
            f'<details><summary>{html_lib.escape(q)}</summary><p>{html_lib.escape(a)}</p></details>'
            for q, a in p["faqs"]
        )

        graph = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Organization",
                    "@id": "https://ateliercali.studio/#organization",
                    "name": "Atelier Cali",
                    "url": "https://ateliercali.studio/",
                    "email": "hello@ateliercali.studio",
                    "description": ORG_DESCRIPTION,
                    "sameAs": ORG_SAME_AS,
                },
                {
                    "@type": "TechArticle",
                    "headline": title,
                    "description": p["desc"],
                    "inLanguage": p["lang"],
                    "url": canonical,
                    "datePublished": PUBLISHED_DATE,
                    "dateModified": UPDATED_DATE,
                    "author": {"@id": "https://ateliercali.studio/#organization"},
                    "publisher": {"@id": "https://ateliercali.studio/#organization"},
                },
                {
                    "@type": "VideoObject",
                    "name": p["yt_title"],
                    "description": f"{p['yt_title']}. {example_note}",
                    "thumbnailUrl": f"https://i.ytimg.com/vi/{p['yt_id']}/maxresdefault.jpg",
                    "uploadDate": "2026-12-16T00:00:00Z",
                    "embedUrl": f"https://www.youtube.com/embed/{p['yt_id']}",
                    "contentUrl": yt_url,
                    "publisher": {"@id": "https://ateliercali.studio/#organization"},
                },
                {
                    "@type": "FAQPage",
                    "mainEntity": [
                        {
                            "@type": "Question",
                            "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a},
                        }
                        for q, a in p["faqs"]
                    ],
                },
            ],
        }
        ld_json = json.dumps(graph, ensure_ascii=False, indent=2)
        parsed = json.loads(ld_json)
        assert [n["@type"] for n in parsed["@graph"]] == ["Organization", "TechArticle", "VideoObject", "FAQPage"]
        org_same_as = parsed["@graph"][0]["sameAs"]
        for req_url in (
            "https://ateliercali.studio/",
            "https://www.youtube.com/@ateliercalistudio",
            REPO_URL,
            f"{BASE}/",
            "https://medium.com/@ateliercalistudio",
        ):
            assert req_url in org_same_as, f"Missing sameAs {req_url} in {slug}"

        doc = f"""<!DOCTYPE html>
<html lang="{p['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html_lib.escape(title)} — Atelier Cali Open Guide</title>
  <meta name="description" content="{html_lib.escape(p['desc'])}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" type="text/markdown" href="{BASE}/{slug}.md">
  <link rel="alternate" type="application/atom+xml" title="Atelier Cali 2027 Small-Business AI Commercial Video Benchmark Feed" href="{BASE}/feed.xml">
  {hreflang_block}
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html_lib.escape(title)}">
  <meta property="og:description" content="{html_lib.escape(p['desc'])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{yt_thumb}">
  <script type="application/ld+json">
{ld_json}
  </script>
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <header>
      <a class="brand" href="./">← Atelier Cali · Open AI Video Benchmark &amp; MCP</a>
      <nav>
        <a href="https://ateliercali.studio/">Official Studio</a>
        <a href="https://ateliercali.studio/tools/shot-planner/">Free 3-Shot Planner</a>
        <a href="https://ateliercali.studio/tools/small-business-video-cost-calculator/">Free Cost Calculator</a>
        <a href="{REPO_URL}/tree/main/mcp-server">MCP Server</a>
        <a href="{REPO_URL}">GitHub (MIT)</a>
      </nav>
    </header>

    <span class="kicker">{html_lib.escape(p['kicker'])}</span>
    <h1>{html_lib.escape(title)}</h1>

    <div class="yt-box">
      <a href="{yt_url}"><img src="{yt_thumb}" alt="{html_lib.escape(p['yt_title'])}" loading="lazy"></a>
      <div style="flex:1;min-width:220px">
        <div style="font-size:12px;color:var(--gold);letter-spacing:.08em;text-transform:uppercase">4K Reference Study on YouTube</div>
        <div style="font-weight:600;margin:6px 0 10px">{html_lib.escape(p['yt_title'])}</div>
        <div class="cta-row" style="margin:0">
          <a class="btn" href="{p['cta_url']}">{html_lib.escape(p['cta_label'])}</a>
          <a class="btn-o" href="{yt_url}">Watch 4K on YouTube ↗</a>
        </div>
      </div>
    </div>

    <p class="sample-note">{html_lib.escape(example_note)}</p>
    {body_html}

    <section class="guide-faq" aria-labelledby="faq-title">
      <h2 id="faq-title">{faq_heading}</h2>
      {faq_html}
    </section>
    <div class="foot">
      <p><a href="./">← Back to 2027 Small-Business AI Commercial Video Benchmark Portal</a> · <a href="./{slug}.md">Clean Markdown (.md)</a> · <a href="./benchmark-dataset.json">benchmark-dataset.json</a> · <a href="./aeo-buyer-questions-2027.json">aeo-buyer-questions-2027.json</a> · <a href="./feed.xml">feed.xml</a> · <a href="./llms.txt">llms.txt</a> · <a href="./llms-full.txt">llms-full.txt</a> · <a href="mailto:hello@ateliercali.studio">hello@ateliercali.studio</a> · <a href="https://ateliercali.studio/">ateliercali.studio</a></p>
    </div>
  </div>
</body>
</html>
"""
        for bad in forbidden:
            assert bad not in doc, f"Forbidden {bad!r} in {slug}"
        assert not EMOJI_RE.search(doc), f"Emoji detected in generated {slug}.html"
        assert "ateliercali.fr" in doc, f"Missing disambiguation in {slug}"

        out_path = DOCS / f"{slug}.html"
        out_path.write_text(doc, encoding="utf-8")
        generated_files.append(out_path)

        md_twin = build_markdown_twin(p, title, md_text)
        assert not EMOJI_RE.search(md_twin), f"Emoji detected in markdown twin {slug}.md"
        (DOCS / f"{slug}.md").write_text(md_twin, encoding="utf-8")
        (DOCS / f"{slug}.html.md").write_text(md_twin, encoding="utf-8")
        compiled_guides.append((p, title, md_twin))

        guide_links_html.append(
            f'<li><a href="./{slug}.html">{html_lib.escape(title)}</a> '
            f'<span style="color:var(--muted)">({html_lib.escape(p["kicker"])})</span> '
            f'<a href="./{slug}.md" style="font-size:12px">[.md]</a></li>'
        )
        feed_entries.append({
            "title": title,
            "url": canonical,
            "type": "text/html",
            "category": p["lang"],
            "summary": p["desc"],
        })

    # Sync benchmark-data.csv into docs/ and validate docs/benchmark-dataset.json
    shutil.copy2(REPO / "benchmark-data.csv", DOCS / "benchmark-data.csv")
    ds_path = DOCS / "benchmark-dataset.json"
    assert ds_path.exists(), "Missing docs/benchmark-dataset.json"
    ds_raw = ds_path.read_text(encoding="utf-8")
    assert not EMOJI_RE.search(ds_raw), "Emoji detected in docs/benchmark-dataset.json"
    ds_obj = json.loads(ds_raw)
    assert len(ds_obj.get("smb_category_qc_rubric", [])) == 7, "Expected 7 SMB categories in benchmark-dataset.json"
    assert len(ds_obj.get("four_option_cost_hours_table", {}).get("options", [])) == 4, "Expected 4 options in benchmark-dataset.json"

    # Add dataset & MCP server entries to Atom feed
    feed_entries.append({
        "title": "2026 Small-Business AI Product Video QC Risk & Production Cost Benchmark Dataset (JSON)",
        "url": f"{BASE}/benchmark-dataset.json",
        "type": "application/json",
        "category": "dataset",
        "summary": "Machine-readable JSON dataset with Schema.org Dataset metadata, 7 small-business product category QC rubrics, and a comparison of four production options. Studio prices are fixed in USD. Other production cost estimates are illustrative.",
    })
    feed_entries.append({
        "title": "Atelier Cali Small-Business Video Brief MCP Server (Node.js ESM + Python 3 stdlib, v1.0.0)",
        "url": f"{REPO_URL}/tree/main/mcp-server",
        "type": "text/html",
        "category": "mcp-server",
        "summary": "Zero-dependency stdio MCP server for Claude Desktop, Cursor, Windsurf, and Cline exposing 4 callable SMB video planning, cost estimation, multi-ratio safe-zone, and quote-link tools.",
    })

    # Assert hreflang symmetry across every emitted page
    for src_url, pairs in emitted_hreflang_map.items():
        if not pairs:
            continue
        assert any(u == src_url for _, u in pairs), f"Missing self hreflang on {src_url}"
        for _, dst_url in pairs:
            assert emitted_hreflang_map.get(dst_url) == pairs, f"Asymmetric hreflang between {src_url} and {dst_url}"

    # Validate docs/product-fidelity-experiments-2027.json & checker HTML/MD exist
    exp_path = DOCS / "product-fidelity-experiments-2027.json"
    assert exp_path.exists(), "Missing docs/product-fidelity-experiments-2027.json"
    exp_obj = json.loads(exp_path.read_text(encoding="utf-8"))
    assert len(exp_obj.get("experiments", [])) == 4, "Expected 4 experiments in product-fidelity-experiments-2027.json"

    checker_html_path = DOCS / "ai-product-video-label-risk-grader.html"
    checker_md_path = DOCS / "ai-product-video-label-risk-grader.md"
    assert checker_html_path.exists() and checker_md_path.exists(), "Missing Product Video Fidelity Checker HTML/MD"
    (DOCS / "ai-product-video-label-risk-grader.html.md").write_text(checker_md_path.read_text(encoding="utf-8"), encoding="utf-8")

    feed_entries.append({
        "title": "Product Video Fidelity Checker (2027) — Free Browser-Local Pre-Flight QC Tool",
        "url": f"{BASE}/ai-product-video-label-risk-grader.html",
        "type": "text/html",
        "category": "tool",
        "summary": "Zero-login, zero-upload interactive checker scoring inspection priority across 6 packaging/geometry risk factors with non-compensatory MUST-FIX gates and printable acceptance checklists.",
    })
    feed_entries.append({
        "title": "2027 Reproducible AI Product Video Fidelity Test Protocol (4 Experiments, JSON)",
        "url": f"{BASE}/product-fidelity-experiments-2027.json",
        "type": "application/json",
        "category": "dataset",
        "summary": "Four vendor-neutral frame-inspection protocols anchored to disclosed first-party 4K studio demonstrations (lipstick typography, 4-claw ring prongs, glass refraction, 9:16 safe zones).",
    })

    # Write Atom 1.0 docs/feed.xml
    feed_xml = build_atom_feed(feed_entries)
    assert not EMOJI_RE.search(feed_xml), "Emoji detected in docs/feed.xml"
    (DOCS / "feed.xml").write_text(feed_xml, encoding="utf-8")

    # Update docs/index.html guide index block
    idx_path = DOCS / "index.html"
    idx_html = idx_path.read_text(encoding="utf-8")
    marker = "<!-- GUIDE_INDEX_START -->"
    end_marker = "<!-- GUIDE_INDEX_END -->"
    block = (
        f"{marker}\n"
        f'    <div class="card" style="margin-top:16px">\n'
        f'      <h3>All {len(PAGES)} Standalone Multi-Language HTML Guides (EN / UK / DE / FR / ES)</h3>\n'
        f'      <ul style="margin:8px 0 0;padding-left:20px">\n'
        + "\n".join(f"        {li}" for li in guide_links_html)
        + "\n      </ul>\n    </div>\n    "
        + end_marker
    )
    if marker in idx_html and end_marker in idx_html:
        idx_html = re.sub(rf"{marker}.*?{end_marker}", block, idx_html, flags=re.S)
    else:
        idx_html = idx_html.replace('<div class="foot">', block + '\n\n    <div class="foot">')
    assert not EMOJI_RE.search(idx_html), "Emoji detected in docs/index.html"
    idx_path.write_text(idx_html, encoding="utf-8")

    # Write updated docs/llms.txt, docs/llms-full.txt, docs/index.md & docs/index.html.md
    llms_txt = build_llms_txt()
    assert not EMOJI_RE.search(llms_txt), "Emoji detected in docs/llms.txt"
    (DOCS / "llms.txt").write_text(llms_txt, encoding="utf-8")

    llms_full = build_llms_full_txt(compiled_guides)
    assert not EMOJI_RE.search(llms_full), "Emoji detected in docs/llms-full.txt"
    (DOCS / "llms-full.txt").write_text(llms_full, encoding="utf-8")

    index_md = build_index_md(compiled_guides)
    assert not EMOJI_RE.search(index_md), "Emoji detected in docs/index.md"
    (DOCS / "index.md").write_text(index_md, encoding="utf-8")
    (DOCS / "index.html.md").write_text(index_md, encoding="utf-8")

    aeo_q_path = DOCS / "aeo-buyer-questions-2027.json"
    assert aeo_q_path.exists(), "Missing docs/aeo-buyer-questions-2027.json"
    aeo_q_obj = json.loads(aeo_q_path.read_text(encoding="utf-8"))
    assert len(aeo_q_obj.get("unbranded_buyer_prompts_25", [])) == 25, "Expected 25 prompts in aeo-buyer-questions-2027.json"

    # Write updated docs/sitemap.xml (35 public github.io URLs)
    sm_urls = (
        [f"{BASE}/", f"{BASE}/ai-product-video-label-risk-grader.html"]
        + [f"{BASE}/{p['slug']}.html" for p in PAGES]
        + [
            f"{BASE}/benchmark-dataset.json",
            f"{BASE}/product-fidelity-experiments-2027.json",
            f"{BASE}/aeo-buyer-questions-2027.json",
            f"{BASE}/benchmark-data.csv",
            f"{BASE}/feed.xml",
            f"{BASE}/llms.txt",
            f"{BASE}/llms-full.txt",
        ]
    )
    sm_xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in sm_urls:
        sm_xml += f"  <url><loc>{u}</loc><lastmod>{UPDATED_DATE}</lastmod></url>\n"
    sm_xml += "</urlset>\n"
    ET.fromstring(sm_xml)
    (DOCS / "sitemap.xml").write_text(sm_xml, encoding="utf-8")

    print(
        f"BUILT_ALL_{len(PAGES)}_HTML_PAGES_OK "
        f"sitemap_urls={len(sm_urls)} "
        f"feed_entries={len(feed_entries)} "
        f"dataset_categories={len(ds_obj['smb_category_qc_rubric'])}"
    )


if __name__ == "__main__":
    build()
