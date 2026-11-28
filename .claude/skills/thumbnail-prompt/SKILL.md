---
name: thumbnail-prompt
description: "Develops and generates Dirty Dollar YouTube thumbnails in the approved painted style, or writes ready-to-use image prompts. Use after the video is rendered and for thumbnail review or revisions."
---

# Painted Dirty Dollar thumbnails

The owner approved the painted Part 3 set on 28 Nov 2026. Use [the feed-size comparison](../../../videos/nvidia-files-part3/thumbnails/painted/feed-preview.jpg) and the three full-size JPEGs in that folder as style references. The [generation prompts](../../../videos/nvidia-files-part3/thumbnails/painted/prompts.json) show how the artwork was generated. The older Ponzi generator remains a reference for its own episode.

## Art direction

- Use a hand-painted digital gouache and editorial illustration finish. Give the hair, skin, leather, metal, paper, and setting visible brush shapes and dimensional shading. Use directional warm light and rich blue shadows to make the action stand out.
- Carry the video's approved character identity into the painting. Match the head silhouette, hair, glasses, clothing, and other signature traits. Show an expression, gaze, and gesture that fit the story moment.
- Build the thumbnail around one visible event. Make the character interact with a key object, or use a prop or graphic as the focal point. Keep the setting subdued around the headline and action.
- Use deep navy (#14213D) and blue-black for the setting, white and cream for clarity, gold (#FCA311) for emphasis, and orange (#F35B04) for loss, danger, or a cutoff. Use green for real brand marks or flags where applicable. Keep the original Dirty Dollar visual language when studying outside references.
- Use a short, bold headline in Alfa Slab One or a close heavy slab-serif treatment. Fit its position to the composition so the words and the main subject read together. Use exact spelling and verified figures. The headline should add a clue to the video title.

## Workflow

1. Review the finished story, current title, approved cast, and owner-supplied references. Choose three genuinely distinct visual hooks. Part 3 uses timing in “SAME DAY,” the supply cutoff in “CUT OFF,” and the market reaction in “+31.5%.”
2. Sketch a 16:9 composition using the video's cast and story props. Use the shared [drawing and export helpers](thumbnail_art.py) when a code-drawn composition guide is useful. The [Part 3 guide generator](../../../videos/nvidia-files-part3/thumbnails/make_thumb.py) is one worked example.
3. When the owner requests generation, use image generation with the composition guide and an approved painted thumbnail. Identify which image controls composition and which controls the finish. Specify the action, character traits, light, and all exact text. Provide the prompts when the owner asks for prompt options.
4. Inspect each image for readable text, correct story details, a recognizable character, and clear action at 180 pixels wide. Keep the key elements comfortably inside the edges and clear of the lower-right duration overlay.
5. Deliver three 1280×720 upload JPEGs with their native PNG masters and save the exact prompts for future iterations. Recommend the first option to test and explain its hook.

## Prompt template

```text
Create one full-bleed 16:9 YouTube thumbnail for Dirty Dollar.
Use [composition reference] for framing, action, and character identity. Use [approved painted Part 3 reference] for brushwork, light, and surface finish.
Scene: [one moment from the finished story, with one focal action or prop].
Character: [approved identity and signature traits], [expression, eye line, and gesture].
Finish: dimensional digital gouache with visible brush strokes, warm light from [source], deep navy shadows, and strong silhouettes.
Text: "[EXACT HEADLINE]" in heavy slab-serif type at [clear position]. Render "[OTHER ESSENTIAL TEXT]" verbatim.
Check that the action, subject, and headline read together at 180 pixels wide.
```
