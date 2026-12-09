# AI image generation on fal.ai for old-master / Romantic oil-painting styles, and isolated cut-out layers

Research date: 2026-12-09. fal.ai renames and reprices models often. The newer model names below (FLUX 3 Image, GPT Image 2.6, Nano Banana 2.1, Seedream 5.5, Ideogram 4.6, MAI-Image-2.7) come from fal pages crawled in late 2026. Check every endpoint id and price at `https://fal.ai/models/<endpoint-id>/llms.txt` before use. fal itself recommends this ([fal pricing](https://fal.ai/pricing)).

## Which fal.ai models suit painterly fine-art styles, what are their endpoint ids and prices, and which accept a style reference?

### Takeaway
fal hosts every family named in the brief. For painterly work with a style reference, the practical choices are:
- the FLUX.2 family (`fal-ai/flux-2`, `fal-ai/flux-2/edit`, `fal-ai/flux-2-pro`), which takes multiple reference images and is cheap at about $0.012–0.03 per megapixel
- FLUX.1 Kontext pro (`fal-ai/flux-pro/kontext`, $0.04 per image) for "using this style…" edits
- LoRA endpoints (`fal-ai/flux-lora`, `fal-ai/flux-2/lora`, the FLUX 3 Klein LoRA endpoints) when a trained style must stay locked across a series

GPT Image 2.x, Nano Banana, Seedream and Ideogram are the 2026 top-ranked general models, but fal's comparison does not rate how painterly they are.

### Cited Findings
- **FLUX.1 prices and endpoints on fal:**
  - `fal-ai/flux/schnell`: $0.003/MP
  - `fal-ai/flux/dev`: $0.025/MP
  - `fal-ai/flux/dev/image-to-image`: $0.03/MP
  - `fal-ai/flux-lora`: $0.035/MP
  - `fal-ai/flux-lora/image-to-image`: $0.035/MP

  — [fal pricing](https://fal.ai/pricing)
- **FLUX.2 on fal:**
  - `fal-ai/flux-2` (dev): $0.012/MP
  - `fal-ai/flux-2/edit`: $0.012 per processed MP
  - `fal-ai/flux-2/flash` and `/flash/edit`: $0.005/MP

  — [fal pricing](https://fal.ai/pricing)
- **FLUX.2 [pro]** (`fal-ai/flux-2-pro`) costs $0.03 for the first output megapixel plus $0.015 per extra input or output megapixel. A 1024×1024 image is $0.03; 1920×1080 is $0.045. It has a `safety_tolerance` setting from 1 to 5. — [fal flux-2-pro llms.txt](https://fal.ai/models/fal-ai/flux-2-pro/llms.txt)
  - A fal product page instead lists flat rates: pro $0.03/MP, flex $0.05/MP, max $0.07/MP. The two fal pages disagree. — [fal.ai/flux-2](https://fal.ai/flux-2)
- **FLUX.2 multi-reference:** "[pro] API has a 9MP total limit for input+output", which allows up to 8 references at a 1 MP output. BFL advises: "When using multiple input images, clearly describe the role of each." — [BFL FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2)
- **FLUX.1 Kontext [pro]** (`fal-ai/flux-pro/kontext`) costs $0.04 per image.
  - Inputs: `image_url`, `prompt`, `guidance_scale` (default 3.5), `aspect_ratio`, `seed`, `num_images` (1–4).
  - It accepts "both text and reference images as inputs."

  — [fal Kontext llms.txt](https://fal.ai/models/fal-ai/flux-pro/kontext/llms.txt)
- **Kontext style references work.** BFL's example uses an input style image with the prompt "Using this style, a bunny, a dog and a cat are having a tea party seated around a small white table". — [BFL Kontext i2i guide](https://docs.bfl.ai/guides/prompting_guide_kontext_i2i) (via search summary)
- **FLUX 3 Image** (`blackforestlabs/flux-3/text-to-image`) costs $0.048 per 1 MP image.
  - The edit endpoint `blackforestlabs/flux-3/edit-image` is $0.048 per image.
  - FLUX 3 Klein (`blackforestlabs/flux-3/klein/text-to-image`) is $0.009 per image.

  — [fal best text-to-image APIs 2026, updated 2026-11-25](https://fal.ai/learn/tools/best-text-to-image-apis-2026); [fal pricing](https://fal.ai/pricing)
- **FLUX 3 Image Klein** is an open 5.6B image model released in October 2026. "FLUX 3" on its own refers to BFL's video model. — [fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)
- **fal's top-10 ranking, Nov 2026:**
  1. GPT Image 2.6 Sunburst (`openai/gpt-image-2.6/sunburst/text-to-image`), $30 per 1M output tokens
  2. GPT Image 2.5 Sunburst, about $0.053 per high-quality 1024² image
  3. Ideogram 4.6 (`ideogram/v4.6`), $0.06
  4. GPT Image 2.6 Flare
  5. MAI-Image-2.7
  6. Nano Banana 2.1 (`google/nano-banana-2.1`), about $0.04 per 1K image
  7. MAI-Image-2.7 Flash
  8. Seedream 5.5 (`bytedance/seedream/v5.5/text-to-image`), $0.03
  9. FLUX 3 Image
  10. FLUX 3 Klein

  The article does not discuss painterly strength, style references or negative prompts. Nano Banana 2.1 has a `system_prompt` field "that keeps one style across a request." — [fal best text-to-image APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026)
- **Other prices on fal's pricing page:**
  - Seedream V4.5 t2i/edit: $0.04
  - Seedream 5.0 Pro: $0.0675
  - Nano Banana: $0.0398
  - Nano Banana 2: $0.08
  - Nano Banana Pro: $0.15 (each has an `/edit` variant that takes reference images)

  — [fal pricing](https://fal.ai/pricing)
- **Third-party price figures** (unverified on fal pages):
  - Recraft V3: $0.04 raster, $0.08 vector
  - Ideogram V3: $0.03/$0.06/$0.09 by speed tier
  - Imagen 4 on fal: $0.0398 standard, $0.02 fast, $0.06 ultra
  - Qwen Image: about $0.021
  - Qwen Image Max: $0.075

  One source says Imagen 4 Fast's $0.02 price ends with an Aug 17, 2026 shutdown, possibly of the Gemini API only. Imagen 4 may therefore be deprecated. — [invideo pricing roundup Aug 2026](https://invideo.io/blog/ai-image-model-pricing/); [Bifrost fal model library](https://www.getmaxim.ai/bifrost/model-library/provider/fal_ai); [perkstack Recraft tracker](https://perkstack.co/blog/cheapest-recraft-v3-api)
- **Inference prices for LoRA endpoints**, per megapixel:
  - Klein distilled: $0.012
  - Klein base: $0.035
  - FLUX.2 LoRA (`fal-ai/flux-2/lora`): $0.021
  - FLUX.1 LoRA: $0.035

  — [fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)

### Inferences
- **Mapping each model to a style mechanism:**

  | Model | Style-reference mechanism |
  |---|---|
  | FLUX.2 edit / pro | multi-reference images described in the prompt |
  | Kontext pro | single reference: "Using this style…" |
  | FLUX.1 dev | image-to-image (strength) for loose restyling of a sketch or photo |
  | flux-lora / flux-2 LoRA / Klein LoRA | trained style LoRA |
  | Nano Banana, Seedream, GPT Image | `/edit` endpoints accept reference images; the style is described in words |

- **Recommended default:** FLUX.2 [dev]/edit or Kontext pro for exploration, then a FLUX.2 or Klein LoRA for production consistency. This is cost-effective (well under $0.05 per image) and gives the most control.
- **Redux and IP-Adapter** endpoints for FLUX.1 (e.g. `fal-ai/flux/dev/redux`, `fal-ai/flux-pro/v1.1-ultra/redux`) existed in 2025. This session did not re-verify them for late 2026; treat them as possibly legacy.

### Gaps
- I did not verify fal-hosted model pages for Recraft, Ideogram, Imagen 4, or Qwen-Image (`fal-ai/qwen-image`, `fal-ai/qwen-image-2512`, `fal-ai/qwen-image-2.1` appear in search results) for current prices or style-reference parameters.
- Several 2026 models (GPT Image 2.x, Nano Banana 2.1) bill per unit or per token on fal's pricing page ("$1 per unit"), so the effective per-image price is unclear.
- I found no head-to-head benchmark of "painterly / old-master" quality across these models. OpenRouter has a "style-switching" image benchmark that was not examined ([openrouter](https://openrouter.ai/benchmarks/media/images/style-switching)).

## Prompt-writing techniques for an authentic old-painting look, and the ethics of naming artists

### Takeaway
BFL's official guidance for FLUX.2:
- Put the style early in the prompt ("Subject + Action + Style + Context"; "FLUX.2 pays more attention to what comes first").
- Aim for 30–80 words.
- Name eras and techniques.
- FLUX.2 does **not** support negative prompts. Phrase what you want positively instead.

For edits, name the medium, describe the brushwork, and state what to preserve. Prefer long-dead masters and movements by name. Artistic style itself is not clearly protected, but naming living artists is the contested area in the Andersen v. Stability litigation.

### Cited Findings
- **FLUX.2 prompt structure:**
  - Framework: "Subject + Action + Style + Context".
  - "Word order matters - FLUX.2 pays more attention to what comes first."
  - Priority order: "Main subject → Key action → Critical style → Essential context → Secondary details."
  - "30-80 words is usually ideal."
  - "Reference specific eras, cameras, and techniques for distinctive looks."

  — [BFL FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2)
- **No negative prompts:** "FLUX.2 does not support negative prompts." Describe the desired result instead, e.g. "sharp focus throughout" rather than "no blur." — [BFL FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2)
- **JSON prompts:** FLUX.2 accepts structured JSON prompts with fields such as `style`, `color_palette`, `lighting`, `mood`, `background`, `camera`. — [BFL FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2)
- **Hex colours:** they work when signalled with "color" or "hex" and tied to specific objects. This is useful for pinning a period palette, e.g. a raw umber ground or a vermilion cloak. — [BFL FLUX.2 prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2)
- **BFL style-transfer example prompts:**
  - "Turn the image into an oil painting with thick, textured brushstrokes"
  - "Change the style of the image to impasto with very thick and heavy brush strokes"
  - State what to keep, e.g. pose, proportions, lighting, composition.

  — [BFL style transfer use case](https://docs.bfl.ai/guides/usecases_editing_style_transfer)
- **Kontext guidance:**
  - Name the exact style, reference an artist or movement, describe its visual traits, and explicitly state what must not change.
  - Adding "while maintaining the same style of the painting" improves style retention across successive edits.

  — [BFL Kontext i2i guide](https://docs.bfl.ai/guides/prompting_guide_kontext_i2i); [eachlabs Kontext prompts](https://www.eachlabs.ai/blog/flux-kontext-prompts) (via search summary)
- **Naming artists, legal risk:**
  - In Andersen v. Stability AI, the plaintiffs pleaded a California right-of-publicity claim over the use of their names to generate images "in the style of" their work.
  - In 2024 Judge Orrick let the core copyright (training) claims proceed and dismissed the unjust-enrichment and breach-of-contract claims.
  - Sources disagree on the 2026 schedule (trial "September 8, 2026" vs. fact discovery closing March 13, 2026). I found no 2026 ruling on style.

  — [Fenwick](https://www.fenwick.com/insights/publications/artists-copyright-claim-against-stability-ai-moves-forward-following-a-first-of-its-kind-ruling); [The Art Newspaper 2024](https://www.theartnewspaper.com/2024/08/14/artists-win-small-victory-artificial-intelligence-copyright-case); [BakerHostetler case page](https://www.bakerlaw.com/andersen-v-stability-ai/)

### Inferences
These are craft recommendations, not from a single cited source. They follow from the BFL guidance to name medium, era and technique and to phrase things positively.
- **Suggested prompt skeleton** (put the style in the first clause):
  > "[Subject + action], painted as a 19th-century Romantic oil painting in the manner of Caspar David Friedrich / J.M.W. Turner / Eugène Delacroix. Oil on canvas, thin translucent glazes over a warm umber ground, visible but soft brushwork, scumbled skies, chiaroscuro lighting from a single window, muted earth palette (raw umber, yellow ochre, vermilion, lead white, ultramarine), aged amber varnish, fine craquelure, subtle canvas weave texture, museum photograph, matte finish."
- **Old-master and Renaissance variants:** name the movement and long-dead artists, e.g. "Dutch Golden Age, Rembrandt-like tenebrism", "Venetian Renaissance, Titian", "Baroque, Caravaggesque". Naming artists who died centuries ago carries no publicity-right or living-artist ethical concern, because their works are public domain.
- **Avoid naming living artists.** It is ethically contested and is the precise theory pleaded in Andersen. Movements, periods and techniques usually reach the look.
- **Countering the glossy "AI look" without negative prompts** (FLUX.2, Kontext): write positive opposites, e.g. "matte, low-contrast, muted desaturated earth tones, soft diffuse window light, naturalistic skin with visible brushstrokes, painterly loose edges, slightly imperfect drawing." Don't write "no HDR, no plastic skin."
  - On models that accept `negative_prompt` (e.g. Qwen-Image-Layered lists one; some Qwen/SD-style endpoints do too), add: "photograph, 3D render, CGI, HDR, oversaturated, glossy, plastic skin, airbrushed, smooth digital gradients, extra fingers, deformed hands, text, watermark, frame."
- **Remove "museum photograph", "frame" and "varnish/craquelure"** if the image will be cut into layers. Craquelure and canvas texture baked into a cut-out sprite look wrong when the layer moves against the background. Apply age texture as a shared overlay in the compositor instead.

### Gaps
- I did not retrieve a published, authoritative FLUX or Midjourney guide specific to classical or old-master painting. Third-party pages exist ([fluxnote oil painting prompts](https://fluxnote.io/guides/oil-painting-ai-prompts), [HF flux_oilscape LoRA](https://huggingface.co/bingbangboom/flux_oilscape)) but were not read.
- I found no source quantifying how well each model renders craquelure or glazing.

## Keeping a consistent style across a set of images

### Takeaway
Use the same model, a fixed seed, an identical style suffix, and the same reference image(s) for every call. For strong consistency across many images, train a style LoRA on fal: roughly 9–50 consistent images, about $2–6.40 per 1,000 steps.

### Cited Findings
- **Seed:** most fal endpoints expose `seed`. On Qwen-Image-Layered, the same seed and prompt give the same output. — [fal qwen-image-layered llms.txt](https://fal.ai/models/fal-ai/qwen-image-layered/llms.txt)
- **Nano Banana 2.1** has a `system_prompt` field that keeps one style across a request. — [fal best text-to-image APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026)
- **Trainers on fal (late 2026):**

  | Trainer | Serve with | Price |
  |---|---|---|
  | `fal-ai/flux-lora-fast-training` | `fal-ai/flux-lora` | $2.00 / 1,000 steps, min 4 images |
  | `fal-ai/flux-2-trainer-v2` | `fal-ai/flux-2/lora` | $6.40 / 1,000 steps |
  | `blackforestlabs/flux-3/klein/base/trainer` | `blackforestlabs/flux-3/klein/base/text-to-image/lora` | $4.30 / 1,000 steps |
  | `fal-ai/flux-kontext-trainer` | `fal-ai/flux-kontext-lora` | $2.50 / 1,000 steps |

  FLUX.2 [klein] 4B/9B base trainers also exist. fal recommends Klein for new projects.

  — [fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)
- **Training data and settings:**
  - Upload one zip of PNG/JPG/WebP images at 1024px or larger, with optional matching `.txt` captions.
  - "Style: 9 to 50 images is typical"; "Consistency matters more than volume."
  - Crop watermarks and borders, since the LoRA learns them.
  - Use a made-up trigger token.
  - FLUX.1 fast auto-captions unless `is_style` is enabled.
  - FLUX.2 requires captions or a `default_caption`, and its field is `image_data_url`; the others use `images_data_url`.
  - Train at 500, 1,000 and 2,000 steps and compare.

  — [fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)
- **LoRA compatibility:** LoRAs from different base models are not interchangeable. FLUX.2 [klein] and FLUX 3 Klein LoRAs are incompatible. — [fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)
- **Qwen-Image-Layered** has its own trainer, `fal-ai/qwen-image-layered-trainer`, costing 0.00425 × steps × num_layers, and a LoRA endpoint, `fal-ai/qwen-image-layered/lora`. — [fal search results / trainer page](https://fal.ai/models/fal-ai/qwen-image-layered-trainer)

### Inferences
- **Training images:** high-resolution scans of public-domain paintings (see the copyright section) are a lawful, coherent dataset for a style LoRA. Use 20–40 images from one painter or school, cropped to remove frames, with `is_style` set on the FLUX.1 trainer.
- **Production recipe:** a fixed style suffix, a fixed seed per shot, and the LoRA at a fixed scale. Pass one "style anchor" image to FLUX.2 edit or Kontext as a reference for every new subject.

### Gaps
- I did not verify whether `fal-ai/flux-2-trainer` (v1) and v2 differ in quality. Both are listed at the same per-step rate.

## Making cut-out layers: isolation, background removal, segmentation, layer splitting, inpainting, depth

### Takeaway
fal covers the whole pipeline:
1. Generate the subject on a plain background.
2. Matte it with BiRefNet v2 (`fal-ai/birefnet/v2`), Bria RMBG 2.0 (`fal-ai/bria/background/remove`, $0.018) or RMBG-3.0 (`bria/rmbg-3`).
3. Pick specific objects with SAM 3 (`fal-ai/sam-3/image`, $0.005, text-promptable).
4. Optionally auto-split a finished painting into RGBA layers with Qwen-Image-Layered (`fal-ai/qwen-image-layered`, $0.05, 1–10 layers).
5. Fill the hole behind removed figures with an object-removal or inpaint endpoint.
6. Order layers by depth with Depth Anything v2 (`fal-ai/image-preprocessors/depth-anything/v2`).

### Cited Findings
- **Qwen-Image-Layered** (`fal-ai/qwen-image-layered`, image-to-image) costs $0.05 per image.
  - Inputs: `image_url` (required), plus `prompt` (a caption), `negative_prompt`, `num_inference_steps` (28), `guidance_scale` (5), `seed`, `num_layers` (default 4, range 1–10), `output_format` png/webp, `acceleration`.
  - Output: `images[]`, with the count equal to `num_layers`.
  - Example:
    ```python
    fal_client.subscribe("fal-ai/qwen-image-layered", arguments={"image_url": ..., "num_layers": 4, "output_format": "png"})
    ```

  — [fal qwen-image-layered llms.txt](https://fal.ai/models/fal-ai/qwen-image-layered/llms.txt)
- **Background removal endpoints:**
  - BiRefNet: `fal-ai/birefnet` and `fal-ai/birefnet/v2`. Modes include BiRefNet, BiRefNet_lite-2K, BiRefNet-matting, BiRefNet-portrait and BiRefNet_dynamic. v2 is billed at "$0 per compute second" on the pricing page, i.e. effectively negligible. — [fal BiRefNet docs](https://fal.ai/docs/model-api-reference/image-generation-api/birefnet); [fal pricing](https://fal.ai/pricing)
  - Bria RMBG 2.0 (`fal-ai/bria/background/remove`): $0.018 per image, trained on licensed data. — [fal Bria RMBG llms.txt](https://fal.ai/models/fal-ai/bria/background/remove/llms.txt); [fal pricing](https://fal.ai/pricing)
  - Bria RMBG-3.0 (`bria/rmbg-3`) returns a transparent PNG. One aggregator gives its price as about $0.02, which I did not confirm. — [fal RMBG-3 llms.txt](https://fal.ai/models/bria/rmbg-3/llms.txt); [llmreference](https://www.llmreference.com/model/rmbg-3.0/fal-api)
- **SAM 3** (`fal-ai/sam-3/image`) costs $0.005 per request.
  - Inputs: `image_url`, text `prompt` (e.g. "wheel"), `point_prompts`, `box_prompts` (x_min, y_min, x_max, y_max), `apply_mask` (default true), `return_multiple_masks`, `max_masks` (1–32), `include_scores`, `include_boxes`.
  - Output: `masks[]`, plus optional scores and boxes.

  — [fal SAM 3 llms.txt](https://fal.ai/models/fal-ai/sam-3/image/llms.txt)
- **Depth Anything v2** (`fal-ai/image-preprocessors/depth-anything/v2`) takes `image_url` and is billed at "$0 per compute second." Marigold v2 depth (`fal-ai/marigold-v2`) is an alternative. — [fal depth-anything v2](https://fal.ai/models/fal-ai/image-preprocessors/depth-anything/v2/llms.txt); [fal marigold](https://fal.ai/models/fal-ai/marigold-v2/llms.txt)
- **Inpainting and object-removal endpoints:**
  - `fal-ai/image-apps-v2/object-removal`: text `object_to_remove`, $0.04 per image
  - `fal-ai/object-removal/bbox`: box-based
  - `fal-ai/ideogram/object-removal`: image + mask; also removes shadows and reflections
  - `fal-ai/qwen-image-edit/inpaint`: mask-based, $0.03/MP
  - `fal-ai/flux-kontext-lora/inpaint`
  - `fal-ai/image-editing/object-removal`

  — [fal search results](https://fal.ai/models/fal-ai/image-apps-v2/object-removal); [fal ideogram object removal](https://fal.ai/models/fal-ai/ideogram/object-removal/llms.txt); [fal qwen inpaint](https://fal.ai/models/fal-ai/qwen-image-edit/inpaint/llms.txt)
- **Native transparent output:** Ideogram 4.6, MAI-Image-2.7 and Seedream 5.5 support transparent backgrounds or transparent PNG output directly. — [fal best text-to-image APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026)

### Inferences
- **Recommended cut-out pipeline:**
  1. Generate each subject separately: "[subject], full figure, isolated on a plain flat neutral grey background, even lighting, no cast shadow, painted in [style suffix]". A flat mid-grey or warm-ochre background keeps painterly edges and hair mattable. Pure white tends to make the model paint a "white studio photo" look.
  2. Matte the subject. BiRefNet-matting (or BiRefNet_dynamic / lite-2K at high resolution) gives soft edges for brushy contours. Use RMBG 2.0/3.0 as the alternative.
  3. For subjects inside a full composed painting, use SAM 3 with a text prompt ("horse", "rider", "tree") to get per-object masks. Then composite the alpha locally, e.g. with PIL: `Image.putalpha(mask)`.
  4. Fill the hole on the background plate. Dilate the mask by about 10–20 px and run `fal-ai/qwen-image-edit/inpaint` or `ideogram/object-removal`. Repeat per depth plane.
  5. Alternatively, run Qwen-Image-Layered on the finished painting with `num_layers` 3–6 to get RGBA layers directly, then clean them up with the steps above.
  6. Use the Depth Anything v2 map to order layers (near/mid/far) and set parallax speeds.
- **Paper cut-out look:** in the compositor, add a slight white or off-white paper border (stroke) and a drop shadow under each layer. This sells the paper-cut effect better than prompting for it.

### Gaps
- I did not confirm on fal pages whether SAM 3's output masks are alpha-applied RGBA PNGs or binary masks. `apply_mask` defaults to true, but its exact behaviour is undocumented.
- I found no independent quality evaluation of Qwen-Image-Layered on painterly (rather than graphic or photographic) images.
- The pricing page did not list a SAM 2 endpoint; I did not check whether one still exists.

## Copyright: public-domain status of 19th-century and Renaissance paintings, and using them as style references

### Takeaway
Renaissance through 19th-century paintings are long out of copyright. Faithful photographic reproductions of them are not separately protected in the US (Bridgeman v. Corel, 1999) or the EU (DSM Directive Art. 14). Major museums such as the Met release such images under CC0. Using them as style references or LoRA training data is therefore on solid ground. Artistic style itself is not what the live AI litigation turns on; that litigation concerns living artists' works and names.

### Cited Findings
- **US (Bridgeman v. Corel):** in Bridgeman Art Library v. Corel Corp. (S.D.N.Y. 1999, 36 F. Supp. 2d 191), the court held that exact photographic reproductions of public-domain 2D artworks lack the originality needed for copyright. Commentators remain divided on the reasoning. — [Wikipedia: Bridgeman v. Corel](https://en.wikipedia.org/wiki/Bridgeman_Art_Library_v._Corel_Corp.)
- **UK caveat:** UK law on photographs of paintings has been less settled. — [Osborne Clarke](https://marketinglaw.osborneclarke.com/media-and-ip/is-there-copyright-in-photos-of-paintings-and-antiques-ukyesusno/)
- **EU (DSM Directive 2019/790, Art. 14):** material resulting from reproducing a public-domain work of visual art is not subject to copyright or related rights unless it is itself original. Some member states' cultural-heritage laws (e.g. Italy's) still claim control over reproductions. — [Kluwer Copyright Blog](https://legalblogs.wolterskluwer.com/copyright-blog/the-new-copyright-directive-article-14-or-when-the-public-domain-enters-the-new-copyright-directive/); [Kluwer: Italian cultural heritage](https://legalblogs.wolterskluwer.com/copyright-blog/the-eu-imperative-to-a-free-public-domain-the-case-of-italian-cultural-heritage/); [Communia](https://communia-association.org/2024/02/09/the-post-dsm-copyright-report-public-domain-and-cultural-heritage-rights/)
- **The Met Open Access:**
  - Since February 2017, images of public-domain works are released under CC0, with over 492,000 works per a recent Met page.
  - Eligible images carry an "OA" icon.
  - An API offers high-resolution JPEGs.

  — [Met Open Access](https://www.metmuseum.org/en/hubs/open-access); [Met image resources](https://www.metmuseum.org/en/policies/image-resources)
- **Living artists:** the live AI litigation (Andersen v. Stability AI) concerns training on living artists' works and use of their names, not public-domain masters. — [Fenwick](https://www.fenwick.com/insights/publications/artists-copyright-claim-against-stability-ai-moves-forward-following-a-first-of-its-kind-ruling)

### Inferences
- **Safe reference sources:** public-domain painting scans from CC0 sources (the Met, plus other open-access museums and Wikimedia Commons PD-Art files). They are safe to upload to fal as style references or LoRA training data, and outputs can be used commercially.
- **Check the reproduction's licence, not just the painting's date.** In the UK and in some EU states (Italy), rights in the reproduction or heritage-law claims may still apply.
- **Caution on attribution:** don't present outputs as genuine period works, and avoid near-copies of a specific painting if originality matters. That is ethics and provenance, not copyright.

### Gaps
- I did not verify Rijksmuseum, National Gallery of Art (US) or Art Institute of Chicago open-access terms in this session; the search returned nothing on them.
- I found no 2026 court ruling on whether prompting "in the style of [living artist]" infringes. The status of the Andersen case as of December 2026 is unconfirmed.
- I did not check the US Copyright Office's position on the copyrightability of AI outputs (Part 2 report, 2025) in this session. It matters if the user wants to copyright the animation frames.
