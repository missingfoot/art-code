# Paint Like the Old Masters with AI

What makes both traditions look old is restraint. That means a few costly colours, one light source, detail that thins out with distance, and a physical surface of gesso, glaze, varnish and cracks. AI image models tend to get every one of these wrong by default. Italian Renaissance religious painting is built on gem-like ultramarine kept for the Virgin's mantle, burnished and punched gold leaf over red clay, cool green underpainting in the flesh, and calm pyramidal groups set against pale, hazy landscapes. The 19th-century Romantic and sublime landscape is built on large dark masses around a single small light (moon, sunset, lantern, a shaft through cloud), tiny figures, and a staged recession from dark foreground to pale distance. Of your references, several are firmly identified: Thomas Cole's *Consummation* and *Destruction* (1836), *The Past* and *The Present*, Bierstadt's *Puget Sound* (1870) and *Sunrise on the Matterhorn*, J.C. Dahl's *Copenhagen Harbor by Moonlight* (1846) and Peter Nicolai Arbo's *Åsgårdsreien* (1872). The Pezolt and Pether images match known types of work, but no specific painting was found. The Böcklin-like storm matches no documented Böcklin and is probably an AI composite. For making your own, the cheapest controllable route on fal.ai is FLUX.2 (about $0.012–0.03 per megapixel) or FLUX.1 Kontext pro ($0.04 per image), fed with public-domain museum scans as style references. Once a look is settled, train a style LoRA (about $2–6.40 per 1,000 steps). Generate each element on a flat background, then matte it (BiRefNet, Bria RMBG), segment it (SAM 3) or auto-split it (Qwen-Image-Layered, $0.05) into paper cut-out layers. Cleveland, NGA Washington, the Art Institute of Chicago and SMK Copenhagen release CC0 or public-domain-mark images safe for commercial use. The Met is also safe, but check each object's public-domain flag. The one big exception is Nasjonalmuseet Oslo, which tags its images CC BY-NC.

A note on evidence. The art-historical facts and tool specifications below are cited. The lists of differences between real paintings and AI pastiche, and the prompt recipes, are my own synthesis from those documented material facts. No museum or scholarly source catalogues AI tells for these genres. fal.ai renames and reprices models often, so check every endpoint at `https://fal.ai/models/<endpoint-id>/llms.txt` before use, as fal itself advises ([fal pricing](https://fal.ai/pricing)).

## Six of your reference images match catalogued paintings

The most secure identifications are the American ones. Cole's *The Course of Empire* (1833–36) is a five-canvas series owned by the New-York Historical Society. **_The Consummation of Empire_ (1836, 51 × 76 in.) is the only canvas of a different, larger size.** It shows a marble city of colonnades and domes at midday in early autumn, with a triumphal procession crossing a bridge and a statue of Minerva on a columned pedestal ([Wikipedia](https://en.wikipedia.org/wiki/The_Course_of_Empire_(paintings))). The burning city, the bridge battle and the headless statue all belong to the next canvas, **_Destruction_ (1836)**, not to *Consummation*, which shows only incense smoke. In *Destruction* a colossal headless hero in the pose of the Borghese Gladiator strides forward with Cole's name and "1836" on its base, while an enemy fleet sacks the city in a late-afternoon tempest ([Wikipedia](https://en.wikipedia.org/wiki/The_Course_of_Empire_(paintings))). The source does not mention a shield. The Borghese type normally carries one, so check this against your image. Both images are on Commons ([Consummation](https://commons.wikimedia.org/wiki/File:Cole_Thomas_The_Consummation_The_Course_of_the_Empire_1836.jpg), [Destruction](https://commons.wikimedia.org/wiki/File:Cole_Thomas_The_Course_of_Empire_Destruction_1836.jpg)).

Your "The Present / The Return (1837), knights near a castle and a Gothic cathedral with autumn trees" almost certainly merges two different Cole pairs. *The Past* and *The Present* (Mead Art Museum, Amherst, accessions 1950.189 and 1950.190) show the same castle twice: first full of spectators watching a joust, then in ruins at an autumn sunset, with goats and a lone herder lit through the one remaining arch ([Amherst blog](https://artofweather.wordpress.amherst.edu/2025/06/09/thomas-coles-the-present)). *The Present* is dated 1838 in most catalogues but 1837 on the Amherst blog. The knights and the church belong to **_The Departure_ and _The Return_ (1837, National Gallery of Art, Washington)**, a sunrise and sunset pair that the NGA describes as turning the landscape into a backdrop for a medieval tale ([NGA, The Return](https://www.nga.gov/artworks/166438-return); [NGA, The Departure](https://www.nga.gov/artworks/166439-departure)). Compare your image with both pairs.

Bierstadt's **_Puget Sound on the Pacific Coast_ (1870, Seattle Art Museum, 52½ × 82 in.)** has a useful backstory. He had never visited Washington Territory and painted it "solely by written description of the Sound" ([Wikipedia](https://en.wikipedia.org/wiki/Puget_Sound_on_the_Pacific_Coast); [SAM](https://art.seattleartmuseum.org/objects/26759)). **_Sunrise on the Matterhorn_ (the Met dates it "after 1875", accession 66.114)** is a tall vertical canvas from one of his many Swiss trips ([Met](https://www.metmuseum.org/art/collection/search/10158)). The Met's own CC0 photograph is on Commons ([file](https://commons.wikimedia.org/wiki/File:Sunrise_on_the_Matterhorn_MET_DT218107.jpg)). No specific Achenbach canvases were identified among your images. Their main works are listed below for comparison.

Among the European images, **"Dahl 1846" is very likely J.C. Dahl's _Copenhagen Harbor by Moonlight_ (1846, oil on canvas, 95.9 × 154 cm, Met 2019.167.2)**. It is a much larger reprise of an 1816 night view of the Copenhagen waterfront, crowded with fully rigged ships ([Wikipedia](https://en.wikipedia.org/wiki/Copenhagen_Harbor_by_Moonlight); [Met](https://www.metmuseum.org/art/collection/search/439343)). The windmill on your skyline fits Copenhagen's ramparts. Dahl painted many replicas, however, so compare with the [Commons file](https://commons.wikimedia.org/wiki/File:Johan_Christian_Dahl_-_Copenhagen_Harbor_by_Moonlight_-_2019.167.2_-_Metropolitan_Museum_of_Art.jpg). **Arbo's _Åsgårdsreien_ (The Wild Hunt of Odin) is confirmed as the 1872 canvas in Nasjonalmuseet, Oslo (NG.M.00258, 166 × 240.5 cm).** An earlier 1868 version belongs to Drammen Museum ([Nasjonalmuseet](https://www.nasjonalmuseet.no/en/collection/object/NG.M.00258); [Wikipedia](https://en.wikipedia.org/wiki/The_Wild_Hunt_of_Odin)).

The rest are types rather than specific paintings. Georg Pezolt (1810–1878) really was the painter of Salzburg views. He was also an architect and restorer who directed the 1851 restoration of rooms in the Hohensalzburg fortress ([DomQuartier catalogue PDF](https://www.domquartier.at/wp-content/uploads/2019/12/Ein-Traum-von-einer-Stadt.pdf)). However, no Pezolt work with an arcade, vines and a Madonna statue turned up in English or German searches, so your image is either an unpublished private-collection work or misattributed. The moonlit arched bridge with a ruined castle and a boatman is the stock repertoire of the Pether family. Dealers routinely confuse Abraham, Sebastian and Henry Pether, and many works sell as "circle of" ([Christie's](https://www.christies.com.cn/lot/lot-768650); [V&A, Windsor Castle by Moonlight](https://collections.vam.ac.uk/item/O134321/windsor-castle-and-town-by-oil-painting-pether-sebastian/)). The storm with a boatman, a cypress island and a ghostly white woman rising from a wave borrows the boat, oarsman, white figure and cypress islet of Böcklin's *Isle of the Dead*. Böcklin, though, called that picture a "dream picture" meant to produce stillness, not a storm ([Wikipedia](https://en.wikipedia.org/wiki/Isle_of_the_Dead_(painting))). His wave paintings have tritons and nereids but no boatman ([GHDI, In the Play of the Waves](https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/arnold-boecklin-in-the-play-of-the-waves-im-spiel-der-wellen-1883)). Treat that image as a probable AI pastiche, which also makes it a useful example of the errors described later. The Aivazovsky-like storm is the genre whose landmark is *The Ninth Wave* (1850, State Russian Museum) ([Wikipedia](https://en.wikipedia.org/wiki/Ivan_Aivazovsky)).

| Your image | Identification | Where | Confidence |
|---|---|---|---|
| Classical city, procession | Cole, *The Consummation of Empire*, 1836 | New-York Historical Society | Confirmed |
| Burning city, headless statue | Cole, *Destruction*, 1836 | New-York Historical Society | Confirmed |
| Castle / ruins at autumn sunset | Cole, *The Past* / *The Present*, 1838 | Mead Art Museum, Amherst | Confirmed |
| Knights, castle, church | Cole, *The Departure* / *The Return*, 1837 | NGA Washington | Likely (title merged) |
| Storm over forested inlet | Bierstadt, *Puget Sound on the Pacific Coast*, 1870 | Seattle Art Museum | Confirmed |
| Alpine peak at dawn | Bierstadt, *Sunrise on the Matterhorn*, after 1875 | The Met | Confirmed |
| "Dahl 1846" moonlit harbour | Dahl, *Copenhagen Harbor by Moonlight*, 1846 | The Met | Very likely |
| Sky cavalcade | Arbo, *Åsgårdsreien*, 1872 | Nasjonalmuseet, Oslo | Confirmed |
| Salzburg through arcade | Pezolt, painting unidentified | — | Painter type only |
| Moonlit bridge and castle | Pether family type | — | Type only |
| Storm, cypress isle, white woman | Böcklin motifs, no matching work | — | Probably AI |

## Renaissance holiness is ultramarine, gold leaf and green shadows

The Italian look runs in four stages, and you need to choose one before prompting.

The first stage is **gold-ground tempera** (Fra Angelico and earlier). Gold-ground panels came out of Byzantine models and dominated 13th–14th-century Italy ([Met](https://www.metmuseum.org/essays/italian-painting-of-the-later-middle-ages)). Panels were coated with gesso. Red or yellow clay **bole** went under the gold leaf, which was laid as individual square sheets, burnished and then punched with tiny dot patterns so it sparkled from every angle. Where the leaf wears thin, the red bole shows through and gives the gold its warm undertone ([Fitzwilliam, gold tooling](https://fitzmuseum.cam.ac.uk/illuminated/manuscript/discover/initials-from-choir-books/technique/gold-tooling-46); [Heritage Science 2019](https://link.springer.com/doi/10.1186/s40494-019-0271-0)). Flesh was underpainted in green: Cennino Cennini's handbook (c.1400) tells painters to lay in shadows with liquid green *verdaccio* before any flesh colour, and calls those who start with pink people who "know little about the profession" ([Cennini text](https://noteaccess.com/Texts/Cennini/3.htm)). That is why many early Italian faces now look green-grey where the thin pink layers have worn ([Jackson's Art](https://www.jacksonsart.com/blog/2023/08/16/green-earth-the-subtle-but-powerful-colour-of-early-italian-painting/)).

The second stage is **High Renaissance oil and mixed media**: Leonardo, Raphael, Perugino and Bellini. Oil arrived from the Netherlands, and many Italian works of c.1470–1510 are "tempera and oil" ([Met](https://www.metmuseum.org/it/essays/painting-in-oil-in-the-low-countries-and-its-spread-to-southern-europe)). Raphael learned from Leonardo how a **pyramidal group** could unify Mary, the Christ Child and the infant John. He kept "Perugino's lighter tonalities and blue skies", and his landscapes recede "into a pale atmospheric horizon" ([Smarthistory/UEN](https://uen.pressbooks.pub/arth2720/chapter/raphaels-madonna-of-the-meadow/)). Leonardo's *Virgin of the Rocks* shows the other half of the toolkit: **sfumato** (soft smoky edges at the temples and nose) and **aerial perspective** (a landscape that grows paler and bluer with distance) ([National Gallery](https://www.nationalgallery.org.uk/exhibitions/past/leonardo-experience-a-masterpiece/leonardo-and-the-virgin-of-the-rocks); [NG glossary](https://www.nationalgallery.org.uk/paintings/glossary/aerial-perspective)).

The third stage is the **Venetian** warmth of Bellini and Titian, with fuller faces, evening light and richer clouds. The fourth is the **17th-century devotional revival**. Sassoferrato's *The Virgin in Prayer* (1640–50, National Gallery London) is the template: an almost life-size Virgin with head bowed, hands pressed together and a white headdress. She sits on a plain dark background in strong light, with "radiant, porcelain-like skin" and a palette limited to **red, white and blue**. It imitates Raphael and Perugino 120 years after them ([National Gallery](https://www.nationalgallery.org.uk/paintings/sassoferrato-the-virgin-in-prayer)). Carlo Dolci pushed the same idea to a "smooth, enamel-like technique with an extremely high finish" ([Museo Thyssen](https://museothyssen.org/en/node/14506)). Your references span this whole range, so the sweet-faced Umbrian type is the common thread from 1480 to 1680.

Colour is rationed. Ultramarine came from lapis lazuli mined in Afghanistan. It was "the most expensive of blue pigments" ([National Gallery](https://www.nationalgallery.org.uk/paintings/sassoferrato-the-virgin-in-prayer)) and was used sparingly, chiefly for the Virgin's mantle ([National Gallery, Vermeer's palette](https://www.nationalgallery.org.uk/research/about-research/the-meaning-of-making/vermeer-and-technique/vermeer-s-palette)). Everything else lives in earth tones under a warm varnish veil.

Symbols carry meaning, and getting them right is half of what makes a pastiche convincing. **Lily**: Mary's purity, and also the emblem of Florence. **Dove on gold rays**: the Holy Spirit descending in an Annunciation ([Fitzwilliam](https://www.fitzmuseum.cam.ac.uk/explore-our-collection/highlights/context/sign-and-symbols/the-annunciation)). **Goldfinch**: a foreshadowing of the Crucifixion, from the legend that it got its red spot pulling a thorn from Christ's crown ([Wikipedia: Madonna del Cardellino](https://en.wikipedia.org/wiki/Madonna_del_Cardellino)). **Apple**: the Fall. **Open pomegranate**: the Church ([Haig, Floral Symbolism](https://gutenberg.org/files/70433/70433-h/70433-h.htm)). **Ox**: St Luke ([Wikipedia](https://en.wikipedia.org/wiki/Animals_in_Christian_art)).

Other conventions are standard but were not sourced in this research, so check them before building a scene on them:

- **Annunciation layout:** Gabriel on the left, Mary on the right with a book, in a loggia.
- **Haloes:** solid tooled discs before about 1470, thin perspective ellipses by 1500, often gone entirely in Leonardo.
- **Saints' attributes:** Jerome's red hat and lion, Catherine's wheel, Peter's keys, Sebastian's arrows.

### Renaissance prompt recipes

Every recipe below is written positively and puts the style first, because FLUX.2 "pays more attention to what comes first", works best at 30–80 words, and does not support negative prompts ([BFL FLUX.2 guide](https://docs.bfl.ai/guides/prompting_guide_flux2)). FLUX.2 also honours hex colours when they are tied to objects ([BFL](https://docs.bfl.ai/guides/prompting_guide_flux2)). That is used here to pin ultramarine (around #1F3A8A) and vermilion (around #C8371D). These hex values are my approximations, not measured pigment colours.

**Gold-ground tempera altarpiece (Fra Angelico, c.1430–50)**
```
The Annunciation: kneeling angel Gabriel at left holding a white lily, the Virgin Mary seated at right with an open book, early Italian Renaissance egg tempera on gold-ground wood panel, c. 1440, Florentine. Flat burnished gold leaf background with punched dot haloes and incised rays, ultramarine mantle (hex #1F3A8A) over rose-red dress, fine parallel hatching in the flesh with cool green-earth shadows, crisp contours, matte surface, slender loggia columns in simple one-point perspective.
```

**High Renaissance Madonna in a landscape (Raphael / Perugino, c.1505)**
```
The Virgin Mary seated in a meadow with the Christ Child and the infant Saint John forming a stable pyramid, Umbrian High Renaissance oil on poplar panel, c. 1505. Idealised oval faces with downcast eyes, soft sfumato modelling, ultramarine mantle (hex #1F3A8A) over carmine dress, thin gold ellipse haloes seen in perspective, low horizon at the Virgin's knees, feathery slender trees, winding river and distant hill town fading into pale blue haze, sky shading from clear blue to cream, calm soft daylight from upper left.
```

**Venetian sacra conversazione (Bellini / Titian, c.1500–20)**
```
Madonna and Child enthroned between two saints, Venetian Renaissance oil on panel, c. 1505, in the manner of Giovanni Bellini. Warm golden evening light, fuller faces with gentle expressions, deep ultramarine and crimson draperies with heavy sculptural folds, green cloth of honour behind the throne, glimpse of a hilly landscape and soft clouds, translucent glazes, smooth thin surface, symmetrical but relaxed composition.
```

**Baroque devotional Virgin (Sassoferrato / Dolci / Reni, c.1640–60)**
```
Half-length Virgin Mary in prayer, head bowed and tilted, hands pressed together, white linen headdress framing the face, 17th-century Italian devotional oil on canvas in the manner of Sassoferrato. Plain near-black brown background, single strong light from upper left, porcelain-smooth matte flesh with soft pink cheeks, brilliant ultramarine mantle, white veil and rose dress as the only colours, enamel-like finish with invisible brushwork, sculptural stillness.
```

**Optional "old surface" suffix:** "aged amber varnish, fine craquelure following the wood grain, slight abrasion of the gold revealing red bole, museum photograph." Add it only to full-frame finished paintings, never to cut-out layers (see the animation section).

## Romantic sublimity is one small light inside large darkness

The 19th-century references share one grammar, with regional dialects. **The Hudson River School** treated wilderness as valuable "for its qualities of ruggedness and sublimity" and often as a reflection of God. Its named influences are Claude, Constable and Turner. The canvases of Church and Bierstadt were so large that visitors paid 25 cents to see a single picture ([Wikipedia](https://en.wikipedia.org/wiki/Hudson_River_School)).

**Cole** tells stories through time of day and season: dawn after a storm for the savage state, midday early autumn for the empire at its height, late-afternoon tempest for its fall, moonrise over ivy-grown ruins for the end. The same crag with a balanced boulder appears in all five canvases to mark the same valley ([Wikipedia](https://en.wikipedia.org/wiki/The_Course_of_Empire_(paintings))). In *The Present*, the same tree outlasts the castle and plants grow out of the stonework ([Amherst blog](https://artofweather.wordpress.amherst.edu/2025/06/09/thomas-coles-the-present)). **Durand** urged painters to make work that "represents the model—not that it merely resembles it", and built foregrounds from outdoor studies of rocks and bark ([Yale](https://artgallery.yale.edu/collections/objects/3263)). **Church** "hid" his brushstrokes, used low horizons and huge skies, and assembled scenes from several sketch sites ([Wikipedia](https://en.wikipedia.org/wiki/Frederic_Edwin_Church)). **Bierstadt** took detailed, sculpted rock surfaces and the "multiple views" idea from Düsseldorf. His glowing, diffuse haze often tipped into the theatrical, enough for Mark Twain to mock his misty mountains ([The Art Story](https://www.theartstory.org/artist/bierstadt-albert/); [New Statesman](https://www.newstatesman.com/culture/art-design/2022/09/albert-bierstadt-unveiled-the-epic-vistas-of-the-american-west)).

**The Düsseldorf School** produced "finely detailed yet fanciful landscapes" in a relatively subdued, even palette ([Wikipedia](https://en.wikipedia.org/wiki/D%C3%BCsseldorf_school_of_painting)). The Achenbach brothers split the map between them. **Andreas** painted dramatic northern seas, for example *Clearing Up—Coast of Sicily* (1847, Walters) and *Storm on the Sea at the Norwegian Coast* (1837, Städel) ([Wikipedia](https://en.wikipedia.org/wiki/Andreas_Achenbach)). **Oswald** painted Naples, Amalfi and the Campagna. After 1860 he moved from brown restraint to thick paint laid with brush, palette knife and fingers, and from the mid-1880s to pastel colour ([Wikipedia](https://en.wikipedia.org/wiki/Oswald_Achenbach)).

The northern Europeans darken the key:

- **Dahl** set the fashion for Scandinavian ports by night, following Vernet's port nocturnes. He liked a large, low "moon illusion" near the skyline ([Eclectic Light](https://eclecticlight.co/2024/04/10/sea-of-mists-jc-dahl-1829-1856/)).
- **Friedrich** used the *Rückenfigur*, a figure seen from behind ([thehistoryofart.org](https://www.thehistoryofart.org/caspar-david-friedrich/ruckenfigur/)). He traced figures and reused them in new settings ([technique](https://www.thehistoryofart.org/caspar-david-friedrich/technique-and-studio-practice/)). For *Moonlit Landscape* he cut a hole in the paper and pasted translucent paper over it, so the moon would glow when a candle lit it from behind ([Morgan Library](https://themorgan.org/node/2948)). That is a direct 200-year-old precedent for your paper cut-out project.
- **Arbo** composed on a strong diagonal: black horses, one white horse in front, ravens, valkyries and a crowned Thor in a goat-drawn chariot sweep out of the clouds ([Wikipedia](https://en.wikipedia.org/wiki/The_Wild_Hunt_of_Odin)).
- **Böcklin's** *Isle of the Dead* is a rocky islet of tall dark cypresses with tomb portals, approached by a rowing boat carrying a white-clad figure and a coffin ([Wikipedia](https://en.wikipedia.org/wiki/Isle_of_the_Dead_(painting))).
- **Aivazovsky** "never painted his pictures from nature, always from memory". His colour moved from the "fantastic" 1840s–50s to silver-toned late seas ([Wikipedia](https://en.wikipedia.org/wiki/Ivan_Aivazovsky)).
- **The Pethers** returned again and again to moonlit rivers, Gothic ruins, castles and boatmen ([Bridgeman](https://bridgemanimages.com/it/pether/moonlit-landscape-with-gothic-ruin-oil-on-panel/oil-on-panel/asset/1155420)).
- **Atkinson Grimshaw** is a useful neighbour. From the 1870s he painted almost only moonlight and twilight in a muted palette: wet streets and warm windows, with surfaces that showed "no marks of handling or brushwork" ([Art UK](https://artuk.org/discover/stories/moonlight-and-northern-towns-the-enduring-appeal-of-john-atkinson-grimshaw); [Wikipedia](https://en.wikipedia.org/wiki/John_Atkinson_Grimshaw)).

**The English village watercolour** inverts all of this. Myles Birket Foster worked in a fine stipple with much opaque white bodycolour, a habit traced to his early wood-engraving work ([Victorian Web](https://www.victorianweb.org/victorian/painting/foster/index.html)). The stipple is most visible in foliage ([Christchurch Art Gallery](https://christchurchartgallery.org.nz/collection/2008-056/myles-birket-foster/bringing-in-the-calf)). These are small, high-key, sentimental cottage scenes, not saturated oils. Helen Allingham belongs to the same tradition but was not researched separately.

### Romantic and sublime prompt recipes

**Thomas Cole allegory**
```
A ruined Gothic castle at sunset on an autumn evening, goats and a lone herder lit by a shaft of light through the last standing arch, American Romantic allegorical landscape oil on canvas, 1838, in the manner of Thomas Cole. Golden-orange autumn trees, a leaning tree framing the lower left, vines growing from the stonework, pink-tinted clouds, deep valley receding to hazy blue hills, small figures dwarfed by the scene, warm amber varnish tone.
```
For an Empire variant, use: "marble classical city of colonnades and domes on both banks of a river, triumphal procession crossing a bridge, midday early-autumn light, a single steep crag with a balanced boulder on the skyline". For *Destruction*, use: "same city sacked under a late-afternoon storm, smoke from palace windows, colossal headless warrior statue striding in the foreground".

**Bierstadt / Church sublime panorama**
```
A sunlit snow peak glowing pink with alpenglow above a valley full of mist, American Romantic sublime landscape oil on canvas, 1870s, in the manner of Albert Bierstadt. Dark silhouetted pines in the foreground, a single shaft of sunlight spotlighting the lake, glowing diffuse haze, low horizon with an enormous luminous sky, tiny figures and canoes at the shore, smooth enamel-like surface with hidden brushwork, three distinct planes from dark foreground to pale blue distance.
```

**Durand forest interior**
```
Forest interior with mossy boulders and tall birches opening onto a sunlit distant valley, Hudson River School oil on canvas, 1850s, in the manner of Asher B. Durand. Precisely observed bark, rocks and ferns in the foreground, calm noon light, muted greens and browns, hazy luminous blue distance, quiet and reverent mood.
```

**Andreas Achenbach northern sea storm (Düsseldorf)**
```
Small fishing boats fighting heavy grey-green surf beside a rocky Norwegian coast, Düsseldorf School Romantic seascape oil on canvas, 1840s, in the manner of Andreas Achenbach. Low heavy storm clouds with a break of cold silvery light on the water, detailed wave forms, subdued even palette of slate, olive and grey, figures small and tense, finely finished surface.
```

**Oswald Achenbach southern evening**
```
Evening market square on the Amalfi coast with peasants and festival lanterns, Düsseldorf School oil on canvas, 1870s, in the manner of Oswald Achenbach. Warm golden light raking across buildings with strong masses of shadow, thick tactile impasto laid with palette knife, visible canvas texture, terracotta, ochre and deep blue-green shade.
```

**J.C. Dahl harbour nocturne**
```
A full moon low over a Copenhagen harbour, partly veiled by grey clouds with silver edges, fully rigged sailing ships silhouetted with correct masts and rigging, Danish-Norwegian Romantic nocturne oil on canvas, 1846, in the manner of J.C. Dahl. Church spire and windmill as small dark shapes on the skyline, broken silver path of moonlight on the water, small figures on the quay, one warm lantern, muted blue-grey, olive and umber, sky filling more than half the canvas.
```

**Caspar David Friedrich contemplation**
```
Two figures seen from behind standing on a rocky ledge beside a bare oak, gazing at a thin crescent moon, German Romantic oil on canvas, c. 1825, in the manner of Caspar David Friedrich. Strict horizontal bands of land and sky, sky gradating from violet-grey to pale yellow-green at the horizon, very smooth almost invisible brushwork, stillness and solitude, small dark silhouettes against a luminous sky.
```

**Pether moonlight**
```
A round full moon with a halo in a ragged gap of cloud, reflected in a still river beneath a stone arched bridge, English Romantic moonlight oil on panel, c. 1820, in the manner of Sebastian Pether. Ruined castle on a wooded hill, a boatman in a small punt, cottage window glowing orange with firelight, strong chiaroscuro, deep brown-green shadows, warm yellowed varnish glow.
```

**Pezolt-type Salzburg view through an arcade**
```
View of Salzburg at sunset seen through a stone arcade, Austrian Biedermeier Romantic oil on canvas, c. 1840. Dark arcade columns and arches framing the scene, grapevines climbing the pillars, a small stone Madonna statue in a niche, fortress and baroque cathedral domes glowing on the skyline, apricot-to-lemon sunset sky, precise architectural drawing, smooth finish.
```

**Arbo wild hunt**
```
A diagonal cavalcade of black horses and one white lead horse galloping through a dark storm-cloud sky, Norse gods, valkyries with loose hair and a crowned Thor in a goat chariot, ravens flying ahead, Scandinavian academic history painting oil on canvas, 1872, in the manner of Peter Nicolai Arbo. Riders lit from upper left, polished academic finish, dark landscape strip below.
```

**Böcklin symbolist island**
```
A small rowing boat carrying a standing white-shrouded figure toward a rocky islet crowned by a dense grove of tall black-green cypresses, carved tomb doorways in ochre-grey cliffs, still dark teal water, Swiss Symbolist oil on panel, 1880s, in the manner of Arnold Böcklin. Solemn symmetrical frieze-like composition, matte tempera-like surface, saturated deep greens, dusk stillness.
```

**Aivazovsky storm**
```
A huge translucent wave rising in the foreground, its crest glowing turquoise-green where light passes through, a small foundering sailing ship far off, Russian Romantic marine oil on canvas, 1850, in the manner of Ivan Aivazovsky. Low horizon, the sun breaking through storm clouds in gold and rose, sharp white spray, deep blue-green troughs, one dominant light source.
```

**Grimshaw street nocturne**
```
A wet suburban lane at dusk shining with moonlight and gaslight, leafless trees in fine black lacework against a lemon-green twilight sky, warm amber windows, a tiny figure walking, Victorian nocturne oil on canvas, 1880s, in the manner of John Atkinson Grimshaw, photographic precision with no visible brushwork, muted palette.
```

**Birket Foster village watercolour**
```
A tile-roofed Surrey cottage with a garden gate, children and hens on the path, Victorian watercolour, 1870s, in the manner of Myles Birket Foster. Fine stipple and hatching in the foliage, opaque white bodycolour highlights, pale spring palette of soft greens, rose-red brick and light blue sky, small intimate format, white paper vignetted at the edges.
```

## Real old paintings differ from AI pastiche in eight ways

The fastest way to spot an AI pastiche is to look at **how much of the picture is calm**. Real works ration their means: saturated colour only in the mantle, light only from one place, detail only where the eye should rest. The documented facts behind each item below are cited. The comparison with AI is my analysis, not a published study. The research found no museum or scholarly source cataloguing AI tells for these genres. The closest academic work is Case Western's brushstroke-topography attribution method, which is built for attribution, not forgery detection ([Case Western](https://case.edu/news/case-western-reserve-researchers-using-ai-hair-width-scale-reveal-renaissance-masters-hidden-hand)).

| Aspect | Typical AI pastiche | Genuine work (documented basis) |
|---|---|---|
| Colour | Neon blues, candy reds, teal-orange sunsets everywhere | Ultramarine rationed to the mantle ([NG](https://www.nationalgallery.org.uk/research/about-research/the-meaning-of-making/vermeer-and-technique/vermeer-s-palette)); Sassoferrato limited to red, white and blue ([NG](https://www.nationalgallery.org.uk/paintings/sassoferrato-the-virgin-in-prayer)); Grimshaw "muted" ([Art UK](https://artuk.org/discover/stories/moonlight-and-northern-towns-the-enduring-appeal-of-john-atkinson-grimshaw)) |
| Light | Sun plus glowing windows plus rim light, cinematic bokeh | One source, consistent shadows; depth from aerial perspective rather than blur ([NG glossary](https://www.nationalgallery.org.uk/paintings/glossary/aerial-perspective)) |
| Gold | Shiny yellow-gradient metal, glowing light rings | Flat square leaves over red bole, burnished and punched ([Heritage Science](https://link.springer.com/doi/10.1186/s40494-019-0271-0)) |
| Skin | Glossy, airbrushed, photographic specular highlights | Tempera hatching over green underpaint ([Cennini](https://noteaccess.com/Texts/Cennini/3.htm)); devotional "porcelain" is matte, modelled form |
| Detail | Every tile and petal equally sharp to the horizon | Sharp studied foreground, simplified hazy distance ([Yale on Durand](https://artgallery.yale.edu/collections/objects/3263)) |
| Structure | Rigging that attaches nowhere, arches that don't meet, wrong iconography | Nautically correct ships; archaeologically literate architecture; attributes held by the right figure |
| Surface | Pristine, or a uniform "crackle" filter | Directional cracks on panel following the grain ([CCI](https://www.canada.ca/en/conservation-institute/services/preventive-conservation/guidelines-collections/paintings.html)); yellowed varnish that flattens depth ([Fitzwilliam](https://www.hki.fitzmuseum.cam.ac.uk/projects/cracks)) |
| Composition | Centred cosy focal point, mirror symmetry, oversized figures | Low horizon, 50–60% sky in nocturnes, tiny figures, tilted heads and asymmetric gestures |

Two things complicate any simple "old means cracked and yellow" rule. First, **conservation changes the look**. 19th-century American landscapes often reach museums under dense grime and yellowed varnish, which conservators remove ([Cincinnati Art Museum](https://cincinnatiartmuseum.org/about/blog/conservation-blog-532018)). On one Bierstadt, the conservator instead kept the old varnish and reduced its yellowing ([McKay Lodge](https://mckaylodge.com/preserving-the-oregon-trail-conservation-treatment-of-a-bierstadt-painting/)). Cleaned museum photos are cooler and brighter than "attic" old paintings, so choose which state you are imitating. Second, **the right surface varies by painter**: Church and Grimshaw are glass-smooth, while Oswald Achenbach is thick impasto ([Wikipedia: Church](https://en.wikipedia.org/wiki/Frederic_Edwin_Church); [Wikipedia: Oswald Achenbach](https://en.wikipedia.org/wiki/Oswald_Achenbach)). Your Böcklin-like storm is a textbook case of the "structure" tell. It mixes the motifs of the still *Isle of the Dead* with a storm, a mood Böcklin explicitly avoided in that picture.

Since FLUX.2 and Kontext take no negative prompts, write the opposites positively: "matte, low-contrast, muted earth palette, one soft light source, simplified distant forms, large empty sky, slightly imperfect drawing." On endpoints that accept a `negative_prompt` (Qwen-family endpoints such as Qwen-Image-Layered list one, per [fal](https://fal.ai/models/fal-ai/qwen-image-layered/llms.txt)), paste:

```
photograph, 3D render, CGI, HDR, oversaturated, neon colours, glossy plastic skin, airbrushed, smooth digital gradients, lens bokeh, rim lighting, multiple light sources, extra fingers, deformed hands, garbled text, watermark, picture frame
```

## FLUX.2 and Kontext give the most style control per dollar

fal.ai hosts every major image model. For painterly work with a style reference, three tiers matter. **FLUX.2** costs $0.012 per megapixel for `fal-ai/flux-2` and `fal-ai/flux-2/edit`, and $0.005 for the flash variants ([fal pricing](https://fal.ai/pricing)). **FLUX.2 [pro]** (`fal-ai/flux-2-pro`) costs $0.03 for the first megapixel plus $0.015 per extra input or output megapixel, so 1920×1080 costs $0.045 ([fal llms.txt](https://fal.ai/models/fal-ai/flux-2-pro/llms.txt)). A separate fal product page lists flat rates instead (pro $0.03/MP, flex $0.05, max $0.07), so the two pages disagree ([fal.ai/flux-2](https://fal.ai/flux-2)). FLUX.2 pro accepts up to about 8 reference images within a 9 MP input-plus-output limit, and BFL advises you to "clearly describe the role of each" ([BFL](https://docs.bfl.ai/guides/prompting_guide_flux2)). **FLUX.1 Kontext pro** (`fal-ai/flux-pro/kontext`, $0.04 per image) takes one reference image plus text ([fal llms.txt](https://fal.ai/models/fal-ai/flux-pro/kontext/llms.txt)). BFL's own example prompt is "Using this style, a bunny, a dog and a cat are having a tea party…" ([BFL Kontext guide](https://docs.bfl.ai/guides/prompting_guide_kontext_i2i)). Adding "while maintaining the same style of the painting" helps the style survive repeated edits ([eachlabs](https://www.eachlabs.ai/blog/flux-kontext-prompts)).

The headline general models rank higher on fal's November 2026 list: GPT Image 2.6 Sunburst, Ideogram 4.6, Nano Banana 2.1, Seedream 5.5, and FLUX 3 Image and Klein. **No source rates their painterly quality**, so treat them as alternatives to test rather than defaults ([fal best APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026)).

| Model | Endpoint | Price | Style mechanism / note |
|---|---|---|---|
| FLUX.2 dev / edit | `fal-ai/flux-2`, `fal-ai/flux-2/edit` | $0.012/MP | Multi-reference; cheapest serious option |
| FLUX.2 pro | `fal-ai/flux-2-pro` | $0.03 first MP + $0.015/extra MP | Up to ~8 refs; `safety_tolerance` 1–5 |
| FLUX.1 Kontext pro | `fal-ai/flux-pro/kontext` | $0.04/image | "Using this style…" single reference |
| FLUX.1 dev img2img | `fal-ai/flux/dev/image-to-image` | $0.03/MP | Restyle your own sketch by strength |
| FLUX 3 Image / edit | `blackforestlabs/flux-3/text-to-image`, `/edit-image` | $0.048/image | Newest BFL image model |
| FLUX 3 Klein | `blackforestlabs/flux-3/klein/text-to-image` | $0.009/image | Open 5.6B model; fal's recommended LoRA base |
| Nano Banana 2.1 | `google/nano-banana-2.1` | ~$0.04 per 1K image | `system_prompt` keeps one style across a request |
| Seedream 5.5 | `bytedance/seedream/v5.5/text-to-image` | $0.03 | Native transparent output |
| Ideogram 4.6 | `ideogram/v4.6` | $0.06 | Native transparent output |
| GPT Image 2.6 Sunburst | `openai/gpt-image-2.6/sunburst/text-to-image` | $30 per 1M output tokens | Top-ranked generalist |

Sources for the table: [fal pricing](https://fal.ai/pricing); [fal best APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026).

A practical workflow follows from this. **Explore** with FLUX.2 edit or Kontext pro, passing one or two museum scans as the style anchor plus a recipe from above. **Lock** the look with the same model, a fixed seed and an identical style suffix on every call. **Industrialise** by training a style LoRA once you know what you want.

On fal in late 2026 the LoRA trainers are:

| Trainer | Price per 1,000 steps | Notes |
|---|---|---|
| `fal-ai/flux-lora-fast-training` | $2.00 | Minimum 4 images; has an `is_style` flag |
| `fal-ai/flux-kontext-trainer` | $2.50 | |
| `blackforestlabs/flux-3/klein/base/trainer` | $4.30 | Recommended for new projects |
| `fal-ai/flux-2-trainer-v2` | $6.40 | |

fal's guidance for style LoRAs ([fal fine-tuning guide](https://fal.ai/learn/devs/how-to-fine-tune-flux-with-the-api)):

- **"9 to 50 images is typical" for a style, and "consistency matters more than volume."**
- Crop frames and watermarks out of the training images, because the LoRA will learn them.
- Use an invented trigger word.
- Train at 500, 1,000 and 2,000 steps and compare the results.
- LoRAs do not transfer between base models.

A good LoRA dataset is 20–40 CC0 scans of a single painter or school, such as Met and NGA Hudson River canvases, or SMK Danish Golden Age nocturnes. Train one LoRA per style family rather than one for everything. A Sassoferrato LoRA and a Dahl LoRA want opposite things.

Artist names are the last practical question. Naming painters who died centuries ago raises no publicity-right issue, because their works are public domain. The live legal dispute, *Andersen v. Stability AI*, concerns living artists, including a publicity claim over prompts "in the style of" named artists ([Fenwick](https://www.fenwick.com/insights/publications/artists-copyright-claim-against-stability-ai-moves-forward-following-a-first-of-its-kind-ruling)). Name dead masters freely, describe movements and techniques rather than living painters, and never present outputs as genuine period works.

## Paper cut-outs need flat backgrounds and ageing applied afterwards

These paintings already sit in planes, so they suit multiplane paper animation. The Renaissance Madonna stacks into figure group, feathery middle-ground trees, bluer hills and sky gradient. Cole and Bierstadt stack into a dark repoussoir frame of trees or rocks, a lit middle-ground stage, two or three paler mountain layers and drifting clouds. Dahl's harbour stacks into sky and moon, a cloud bank, the far skyline, masts and rigging, the quay and figures, and a water sheet. The general rule follows aerial perspective: **the nearest layer is darkest and least detailed, and each layer back is lighter, bluer and lower in contrast**. The light source sits on the deepest layer or is literally backlit. Friedrich's candlelit paper moon ([Morgan Library](https://themorgan.org/node/2948)) suggests the physical version: cut the moon or the wave crest from tissue or vellum and light it from behind. Cole's constant crag across *The Course of Empire* ([Wikipedia](https://en.wikipedia.org/wiki/The_Course_of_Empire_(paintings))) suggests an animation device: keep one landmark cut-out fixed and swap the city layers to show a time-lapse of rise and fall.

The fal pipeline covers each step:

1. **Generate each element separately**, with your style recipe plus "full figure, isolated on a plain flat neutral grey background, even lighting, no cast shadow". Mid-grey or warm ochre mattes better than white, which pushes the model toward a studio-photo look. Seedream 5.5, Ideogram 4.6 and MAI-Image-2.7 can output transparent PNGs directly ([fal](https://fal.ai/learn/tools/best-text-to-image-apis-2026)).
2. **Matte the element** with BiRefNet v2 (`fal-ai/birefnet/v2`). Its matting mode keeps soft brushy edges, and fal bills it at $0 per compute second ([fal BiRefNet](https://fal.ai/docs/model-api-reference/image-generation-api/birefnet)). The alternative is Bria RMBG 2.0 (`fal-ai/bria/background/remove`, $0.018), which is trained on licensed data ([fal](https://fal.ai/models/fal-ai/bria/background/remove/llms.txt)).
3. **Cut objects out of a finished composition** with SAM 3 (`fal-ai/sam-3/image`, $0.005). It takes text prompts such as "horse" or "rider", or box and point prompts, and returns up to 32 masks ([fal](https://fal.ai/models/fal-ai/sam-3/image/llms.txt)).
4. **Auto-split a whole painting into RGBA layers** with Qwen-Image-Layered (`fal-ai/qwen-image-layered`, $0.05, `num_layers` 1–10, default 4) ([fal](https://fal.ai/models/fal-ai/qwen-image-layered/llms.txt)). Its quality on painterly images is untested, so budget time for cleanup.
5. **Fill the holes** left behind removed figures. Dilate the mask 10–20 px and run `fal-ai/qwen-image-edit/inpaint` ($0.03/MP) or Ideogram object removal, which also removes shadows and reflections ([fal](https://fal.ai/models/fal-ai/qwen-image-edit/inpaint/llms.txt); [fal](https://fal.ai/models/fal-ai/ideogram/object-removal/llms.txt)).
6. **Order the layers and set parallax** using a depth map from Depth Anything v2 (`fal-ai/image-preprocessors/depth-anything/v2`) ([fal](https://fal.ai/models/fal-ai/image-preprocessors/depth-anything/v2/llms.txt)).

The one rule that matters most: **strip "craquelure", "varnish", "canvas texture", "museum photograph" and "frame" from prompts for cut-out layers.** Baked-in cracks slide visibly against the background when a layer moves. Add age as a single shared overlay in your compositor instead: a warm amber multiply layer and one crack texture over the whole stack. That is also what makes separate layers read as one painting. Sell the paper effect in the compositor too, with a thin off-white edge stroke and a soft drop shadow under each layer, rather than by asking the model for "paper cut-out".

A ready-to-paste cut-out suffix:

```
[style recipe without surface-ageing words], single element only, full silhouette clearly readable, isolated on a plain flat warm grey background, even soft lighting, no cast shadow, crisp outer contour
```

## CC0 museum scans are free; Oslo's are not

Renaissance and 19th-century paintings are long out of copyright. Faithful photos of them are not separately protected in the US under *Bridgeman v. Corel* (S.D.N.Y. 1999) ([Wikipedia](https://en.wikipedia.org/wiki/Bridgeman_Art_Library_v._Corel_Corp.)). In the EU, Article 14 of the DSM Directive keeps non-original reproductions of public-domain art in the public domain ([Art. 14](https://www.legislation.gov.uk/eudr/2019/790/article/14)). The UK remains less settled ([Osborne Clarke](https://marketinglaw.osborneclarke.com/media-and-ip/is-there-copyright-in-photos-of-paintings-and-antiques-ukyesusno/)), and Italian heritage law still claims control over reproductions ([Kluwer](https://legalblogs.wolterskluwer.com/copyright-blog/the-eu-imperative-to-a-free-public-domain-the-case-of-italian-cultural-heritage/)). So check the licence on the file, not just the painting's date. Two APIs changed in 2026 in ways that break older tutorials. **The Met's `/v1/search` was retired on 2026-10-01; use `/v1.1/search`.** **The Rijksmuseum's old `rijksmuseum.nl/api` returns 410 Gone; use `data.rijksmuseum.nl`.** Both were tested live on 2026-12-09.

| Source | Licence | Best for | Access |
|---|---|---|---|
| The Met | CC0 for public-domain works ([Met API](https://metmuseum.github.io/)) | Bellini, Cole, Bierstadt, Church, Friedrich, Dahl, Aivazovsky | `collectionapi.metmuseum.org/public/collection/v1.1/search?q=Thomas%20Cole&isPublicDomain=true&hasImages=true&medium=Paintings`. Verify `isPublicDomain` on each object, because the filter leaks |
| NGA Washington | CC0, credit requested ([NGA](https://nga.gov/imagepolicy)) | Raphael Madonnas, Cole's *Departure*/*Return* | Object-page downloads; daily CSV with IIIF on [GitHub](https://github.com/NationalGalleryOfArt/opendata) |
| Art Institute of Chicago | CC0 images and metadata ([AIC](https://api.artic.edu/docs/)) | Correggio, Albani, Turner | POST to `api.artic.edu/api/v1/artworks/search` with an `is_public_domain` term (the GET filter doesn't work); IIIF `artic.edu/iiif/2/{image_id}/full/843,/0/default.jpg` |
| Cleveland | CC0 ([CMA](https://www.clevelandart.org/open-access)) | Seascapes; print-res TIFFs | `openaccess-api.clevelandart.org/api/artworks/?q=seascape&cc0=1&type=Painting` |
| SMK Copenhagen | Public Domain Mark | J.C. Dahl, Danish Golden Age, images up to ~4,200 px | `api.smk.dk/api/v1/art/search/?keys=dahl&filters=[public_domain:true],[has_image:true]` ([SMK Open](https://open.smk.dk/en)) |
| Nationalmuseum Stockholm | ~6,000 free images on Commons ([FAQ](https://nationalmuseum.se/en/explore-art-and-design/images/faq)) | Nordic Romantics | Commons category |
| Smithsonian | CC0, other rights may apply ([si.edu](https://www.si.edu/openaccess/devtools)) | Thomas Moran, Hudson River | Free api.data.gov key |
| Europeana | Per item; `reusability=open` = PDM/CC0/CC BY/BY-SA ([Europeana](https://pro.europeana.eu/page/apis)) | Aivazovsky and European works | Watch out for copies "after" the artist |
| Wikimedia Commons | PD-Art policy ([Commons](https://commons.wikimedia.org/wiki/Commons:When_to_use_the_PD-Art_tag)) | Everything, often 5,000–10,000 px | Send a descriptive User-Agent; rate-limited |
| Nasjonalmuseet Oslo | **CC BY-NC**; commercial use is paid ([terms](https://nasjonalmuseet.no/en/about-the-national-museum/collection-management---behind-the-scenes/photo/photo-agency/delivery-terms-for-photographic-materials)) | Arbo, Dahl's *Larvik by Moonlight* | Non-commercial only |
| Google Arts & Culture | Partner-owned, no API ([FAQ](https://support.google.com/culturalinstitute/partners/answer/6002688?hl=en)) | Gigapixel zoom to study craquelure | View only, except Met downloads |

Here are specific CC0 works at the Met, each confirmed `isPublicDomain: True` via the API.

**Renaissance:**

- Bellini, *Madonna and Child*, late 1480s ([435641](https://www.metmuseum.org/art/collection/search/435641))
- Bellini, *Madonna Adoring the Sleeping Child* ([435640](https://www.metmuseum.org/art/collection/search/435640))
- Duccio, *Madonna and Child* ([438754](https://www.metmuseum.org/art/collection/search/438754))
- Sassetta, *The Annunciation* ([458966](https://www.metmuseum.org/art/collection/search/458966))

**Hudson River School:**

- Cole, *The Oxbow* ([10497](https://www.metmuseum.org/art/collection/search/10497))
- Cole, *View on the Catskill—Early Autumn* ([10501](https://www.metmuseum.org/art/collection/search/10501))
- Bierstadt, *The Rocky Mountains, Lander's Peak* ([10154](https://www.metmuseum.org/art/collection/search/10154))
- Church, *Heart of the Andes* ([10481](https://www.metmuseum.org/art/collection/search/10481))

**German and Nordic Romantics:**

- Friedrich, *Two Men Contemplating the Moon* ([438417](https://www.metmuseum.org/art/collection/search/438417))
- Dahl, *Two Men before a Waterfall at Sunset* ([439344](https://www.metmuseum.org/art/collection/search/439344))

**Moonlight and sea:**

- Aivazovsky, *A Ship in a Stormy Sea* ([435570](https://www.metmuseum.org/art/collection/search/435570))
- Aivazovsky, *Ship by Moonlight* ([437979](https://www.metmuseum.org/art/collection/search/437979))
- Ryder, *Moonlight Marine* ([11979](https://www.metmuseum.org/art/collection/search/11979))

Elsewhere, the NGA holds Raphael's *Alba Madonna* ([NGA](https://www.nga.gov/artworks/26-alba-madonna)) and AIC holds Correggio's *Virgin and Child with the Young Saint John* ([AIC](https://www.artic.edu/artworks/23972)). For Arbo's *Åsgårdsreien*, commercial users should rely on the Commons PD-Art file ([Commons category](https://commons.wikimedia.org/wiki/Category:Aasgaardsreien_(1872)_by_Peter_Nicolai_Arbo)) rather than Nasjonalmuseet's own CC BY-NC download, and accept the jurisdictional caveat that comes with PD-Art.

Several details remain unverified:

- the current image licences at the Rijksmuseum and the Getty;
- NGA's current maximum download resolution;
- dates and locations for the canonical Fra Angelico, Botticelli, Perugino, Titian and Correggio works, which come from reference listings only;
- the exact Commons category names.

None of this is legal advice.

## Conclusion

The key finding is that an old-painting look comes from what gets left out, and that is exactly where AI image models are weakest by default. Each of the eight tells is a case of excess: too many colours, lights or details, too much shine, too much symmetry. So the most effective prompt work describes restraint in positive terms. Ration the blue, choose one light, soften the distance, keep figures small. Then anchor that restraint with real CC0 scans as references, and later as LoRA training data. Several of your own reference images show the same problem. The Böcklin-like storm and the unlocatable Pezolt and Pether scenes show how readily pastiche passes as attribution, so keep museum originals beside you as the standard to judge against.

For animation, the planar construction that historians describe as aerial perspective is close to a layer specification already: dark repoussoir, lit stage, paler and bluer distance, backlit sky. Friedrich's cut-paper moon shows the idea is older than cinema. The practical consequence is to keep generation clean and push "age" downstream: produce clean, flat-backed elements, and add varnish, cracks and paper edges once, in the compositor, over the whole stack. That single decision does more to make the layers read as one painting than any prompt.
