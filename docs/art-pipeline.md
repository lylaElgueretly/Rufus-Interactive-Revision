# Art pipeline

Rufus was generated in Meshy's image tool and art-directed to match the painted look of the "Pablo the Flamingo" web toy: painterly, lineless, with flicked brush strokes and glossy eyes. No artwork from that site is included in this repository.

## Method

1. **Make one master image** and perfect it before anything else.
2. **Make every expression as an edit of the master**, attaching only the master as the reference. Never edit an edit, or Rufus slowly drifts.
3. **Check each edit lines up** with `tools/check_alignment.py`. Aim for an outline overlap of 96% or more, with changes only in the eye and mouth bands.
4. **Fix eye style locally instead of regenerating.** Meshy tends to swap Rufus's crescent pupils for plain cartoon pupils on any open-eye edit. Moving the master's own pupils with `tools/shift_pupils.py` keeps the style and saves credits.
5. **Cut out and compress** with `tools/make_web_assets.py`.

Settings used: square images, Refine Prompt turned off (it pushes results towards a cartoon style), and a plain background that is easy to remove.

## Colours

Sampled from the reference artwork and used by name in the prompts.

| Role | Colours |
|---|---|
| Fur | `#ee4320`, shading `#de3506` and `#c61b00`, highlights `#f15f3f` `#f66949` `#ef7860` |
| Muzzle, cheeks, chest | `#fde3d8` `#f7d4c6`, shading `#f4bea8` `#eaa687` |
| Inner ears, paw pads | `#fccfc2` |
| Ear tips, nose, lower legs | `#2a2f14` |
| Eyes | whites `#fef5f0`, iris `#b9b6bf` `#c3c6cb` |
| Page | background glow `#f1cf98` to `#e6aa3e`, text `#422f0b`, teal `#1a747f` |

## Status

| File | Expression | Used for | Source |
|---|---|---|---|
| `02_base_v2_MASTER.png` | Calm, eyes open | Default | Meshy (base, then a deeper-shading edit) |
| `03_front_leg.png` | Raised paw | Pressing the sound button | Meshy |
| `A_dancing.png` | Blissful closed eyes | Music playing | Meshy edit |
| `B_blink.png` | Neutral blink | Blinking | Meshy edit |
| `C_look_eyes_fixed.png` | Glancing left | Reading the question | Master with pupils moved by script |
| `C_look_talking_meshy.png` | Talking mouth | Talking overlay | Meshy edit (mouth only used) |
| `D_happy.png` | Happy crescents, big grin | End of round | Meshy edit |
| `F_sassy_squint.png` | Narrowed squint, smirk | Wrong answer | Meshy edit, using the reference squint |
| `H_thinking_eyes_fixed.png` | Looking up and right | Thinking | Master with pupils moved by script |
| *to do* | Kind eyes (G) | Explaining | Currently uses the master's open eyes |
| *to do* | Wink (E) | Cheerful moments | Can be made from A and the master without Meshy |
| *optional* | Ears back (I) | Mild concern | |

## Prompts

### Master (head and short chest)

```
Paint Rufus, a friendly young red fox, in EXACTLY the same painting style and colours as the reference images. Copy the style only.

Subject: head and a short chest only, cropped at the bottom edge like a bust. No legs, no paws, no body below the chest. Facing the viewer, turned slightly to his left. Head in the upper half, centred. Calm, friendly expression: eyes open, mouth closed in a slight smile.

Style: painterly digital illustration, stylised realism, lineless (no outlines). Soft blended base colour with darker shading down one side. Short flicked brush strokes following the direction the fur grows: light streaks for highlights and fine dark hairlines. Ragged fur tufts breaking the outline at the cheeks, chest and ears. Glossy eye and nose with tiny white specks.

Colours: fur red #ee4320, shading #de3506 and #c61b00, highlights #f15f3f, #f66949 and #ef7860. Muzzle, cheeks and chest pale pink #fde3d8 and #f7d4c6, with peach shading #f4bea8 and #eaa687. Inner ears #fccfc2. Ear tips and nose #2a2f14. Eye whites #fef5f0, grey iris #b9b6bf and #c3c6cb.

Avoid: outlines, cartoon style, 3D render, photo, text, legs, clothing.
```

### Deeper shading (applied to the first base to make the master)

```
Edit the reference image. Keep everything identical: pose, framing, face, eyes, fur strokes, colours and background. Add ONLY deeper red shading (#c61b00 and #de3506) down his left side, under the ears, under the chin and at the edges of the chest, so he looks more rounded, with soft, painterly shadows.
```

### Front leg (reference: the master)

```
Using the reference image as the exact guide, paint ONE front leg of this same fox, on its own, as a separate piece. Match the reference exactly: the same painterly, lineless style, the same flicked fur brush strokes, the same ragged fur tufts, the same deep red fur with darker red shading at the edges, the same soft lighting and paint texture. The leg: bent and raised, from the shoulder at the bottom to the paw at the top, as if reaching out to press a button. Red fur on the upper leg, turning into the same dark olive-black as the fox's ear tips on the lower leg and paw. The paw faces the viewer, showing soft pink paw pads in the same pink as the inside of the ears. Background: the same plain, flat off-white as the reference, with no shadow. Avoid: a body, head, second leg, outlines, cartoon style, 3D render, text.
```

### Expression edits (reference: the master only)

Every edit starts with this lock:

```
Edit the reference image. It is the master: keep everything identical: the pose, framing, size, position, head shape, ears, fur, brush strokes, colours, shading, nose and the plain off-white background.
```

For open eyes, add:

```
Keep the exact same eyeballs and pupils as the reference: glossy pale grey eyes with dark crescent-shaped "C" pupils. Do not use round pupils.
```

Then the change:

| Edit | Change |
|---|---|
| A, dancing | Eyes gently closed in a relaxed, blissful way, as if enjoying music; mouth closed in a soft, happy smile. |
| B, blink | A simple neutral blink, eyelids fully closed in a straight, relaxed line, no smile in the eyes. Mouth unchanged. |
| C, looking | Both pupils moved towards the viewer's left, as if reading something beside him; mouth slightly open mid-word, showing a little pink tongue. |
| D, happy | Eyes closed in happy upward-curved crescents; a big, warm, open grin showing a pink tongue. |
| F, sassy squint | Attach the squint reference as a second image. Both eyes narrowed to a slit, upper lids down and lower lids up, painted in the soft pink-red around his eyes; one eyebrow lowered, one raised, as if saying "Really?"; a cheeky lopsided smirk. Playful, never angry. |
| G, kind | Upper eyelids lowered slightly, covering the top quarter of each eye; eyebrows raised gently in the middle, like a kind teacher. Never sad, angry or disappointed. |
| I, ears back | Both ears folded gently backwards and slightly down, keeping their dark tips and pink insides. |
