# Worked Example — Fine Jewellery (Four-Claw Ring)

**Input Brief**: Four-claw sapphire solitaire ring in yellow gold for Etsy UK and Instagram Reels (`9:16`). Two photos provided (front + side).

## Audit Output
- **Missing Inputs**: Straight overhead macro confirming all four claws symmetrically; real worn-on-hand photo showing true stone-to-finger scale (`F5` pending reference).
- **Active Gates**:
  - `F3` (**MUST-FIX**): Exact claw count (4 must remain 4), stone facet geometry, and band thickness across all frames.
  - `F5`: Hand scale realism if a worn shot is included.
  - `F6`: `9:16` Reels UI safe-zone clearance.
- **3-Shot Plan**:
  1. `0–4s` Disciplined caustic light glide across the stone facets.
  2. `4–10s` Slow profile/silk reveal preserving gallery height and metal tone.
  3. `10–15s` Symmetrical hero hold centered inside the safe band.
- **Final Acceptance**: Count prongs individually on Frame 0, worst `0.25x` mid-motion frame, and end hero hold.
