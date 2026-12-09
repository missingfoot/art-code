# Public-domain image sources for Italian Renaissance religious painting and 19th-century Romantic landscape/seascape

Research date: 2026-12-09. Method: web search and page fetches, plus live API calls (curl) from this session. Wherever something says "tested live", the API was actually called on 2026-12-09 and the quoted results came back. Some sites (nga.gov, si.edu, github.com, europeana.eu web, metmuseum.org web pages) returned 403 or 429 to scripted requests from this environment. That reflects bot blocking or rate limits and does not mean the URLs are dead.

## 1. Collection directory: licence, resolution, API, how to query, restrictions

### Takeaway
The best combination of CC0 licensing, a key-free API and a strong collection in both target styles comes from The Met, NGA Washington, Art Institute of Chicago and Cleveland. SMK (Copenhagen) is the best source for J.C. Dahl and other Danish/Nordic Romantics (Public Domain Mark, key-free API). Nasjonalmuseet Oslo is the main exception: its public-domain images are tagged CC BY-NC, and its API is in transition. Two APIs changed in a way that breaks older tutorials. The Met's old `/v1/search` endpoint was retired on 2026-10-01, and the Rijksmuseum's old `rijksmuseum.nl/api` returns HTTP 410 Gone.

### Cited findings

**The Metropolitan Museum of Art (Open Access)**
- Licence: CC0 for images of works the museum considers public domain. The objects API exposes an `isPublicDomain` flag, plus `primaryImage` (full resolution) and `primaryImageSmall` fields. — [Met Collection API docs](https://metmuseum.github.io/)
- **API change (tested live):** `https://collectionapi.metmuseum.org/public/collection/v1/search` now returns: "/public/collection/v1/search was retired on 2026-10-01 … use /public/collection/v1.1/search, which is Elastic-backed and paginated via offset and limit. To enumerate the whole collection, use /public/collection/v1/objects or the Open Access CSV dataset." The response gives the documentation link https://metmuseum.github.io/ — [live response](https://collectionapi.metmuseum.org/public/collection/v1/search?q=x)
- Working search query (tested live, returned `{"total":36,...}` for an unfiltered Cole query and 18 with the medium filter): `https://collectionapi.metmuseum.org/public/collection/v1.1/search?q=Thomas%20Cole&isPublicDomain=true&hasImages=true&medium=Paintings&limit=6`. Object details come from `https://collectionapi.metmuseum.org/public/collection/v1/objects/{objectID}`. No key is needed.
- Caveat (tested live): with `isPublicDomain=true`, v1.1 still returned some objects whose own record says `isPublicDomain: False`, e.g. Raphael Soyer works for q=Raphael, and Thomas Fearnley 439374. **Check `isPublicDomain` on each object record before you use the image.**
- The Met's CC0 images are also on Google Arts & Culture, where a download button was added for Met public-domain works. — [Met: Met collection API (2)](https://www.metmuseum.org/perspectives/met-collection-api-2); [Google blog](https://blog.google/outreach-initiatives/arts-culture/new-ways-experience-met-google-arts-culture)
- Open Access hub: https://www.metmuseum.org/hubs/open-access (returned 429 rate-limit to curl, so the page exists but its content was not fetched)

**National Gallery of Art, Washington (NGA Open Access)**
- Licence: images of works the Gallery presumes are in the public domain are free for any use, commercial or not, under CC0. No permission or fees are needed. A credit line "Courtesy National Gallery of Art, Washington" is requested as a courtesy, not required. — [NGA Open Access / image policy](https://nga.gov/imagepolicy); [NGA free images and open access](https://www.nga.gov/artworks/free-images-and-open-access)
- Scale: NGA pages give different totals, "more than 60,000" on one page and "over 50,000" on another. — same sources (via search summaries)
- Resolution: the 2012 launch release said up to 3,000 px. The current maximum could not be confirmed. Downloads are on object pages, and the Gallery also serves images through IIIF. — [2012 press release (PDF)](https://nga.gov/content/dam/ngaweb/research/gallery-archives/PressReleases/2012-2010/2012/14A11_66427_20120316.pdf)
- API / data: there is no REST search API. Collection metadata, including the image table with IIIF URLs, is a CC0 CSV dataset on GitHub, updated daily. — [NGA open data](https://nga.gov/open-access-images/open-data.html); [github.com/NationalGalleryOfArt/opendata](https://github.com/NationalGalleryOfArt/opendata)
- NGA also uploads to Wikimedia Commons and Wikidata. — [NGA Wikimedia Commons/Wikidata page](https://nga.gov/open-access-images/wikimedia-commons-wikidata.html)

**Rijksmuseum (Rijksstudio / Data Services)**
- **The old API is gone (tested live):** `https://www.rijksmuseum.nl/api/en/collection` returns HTTP 410 Gone. Code and tutorials that use `?key=...&q=...` no longer work. `rijksmuseum.nl/en/rijksstudio` now redirects (301).
- New search API (tested live, no key): `https://data.rijksmuseum.nl/search/collection?creator=Rembrandt&type=painting&imageAvailable=true` returned a Linked Art `OrderedCollectionPage` with `totalItems: 24`. Parameters are `type`, `creator`, `imageAvailable`, `title`, `description`, `aboutActor`, `material`, `technique`, `creationDate`, `objectNumber` and `pageToken`. Each page holds up to 100 results; follow `next.id` for the next page. Results are Linked Open Data URIs, which you resolve through the PID resolver. — [Rijksmuseum search API docs](https://data.rijksmuseum.nl/docs/search)
- Images are served by IIIF. — [Rijksmuseum IIIF docs](https://data.rijksmuseum.nl/docs/iiif)
- Licence: the search-docs page did not state a licence. The Rijksmuseum's public-domain images have long been released as public domain/CC0, but this was **not re-verified** on a current page; see Gaps.
- Relevance: the collection is mostly Dutch, so it has few Italian Renaissance works. It is useful for Dutch Romantic marine painters.

**Art Institute of Chicago (AIC API)**
- Licence: metadata is CC0, except the `description` field, which is CC BY 4.0. This is stated in every API response's `info.license_text` (tested live). Images of public-domain works are CC0. — [AIC API docs](https://api.artic.edu/docs/); [AIC open access images](https://www.artic.edu/open-access/open-access-images)
- No key is needed. AIC asks you to send an `AIC-User-Agent` header with contact info.
- **Query tip (tested live):** a GET with `query[term][is_public_domain]=true` in the URL did *not* filter; the total stayed at 62,317. An Elasticsearch-style POST body does filter. This query returned 2,027 public-domain painting hits for "madonna and child":
  ```
  curl -X POST https://api.artic.edu/api/v1/artworks/search -H 'Content-Type: application/json' -d '{"q":"madonna and child","query":{"bool":{"must":[{"term":{"is_public_domain":true}},{"term":{"artwork_type_title.keyword":"Painting"}}]}},"fields":["id","title","artist_title","image_id","is_public_domain"],"limit":10}'
  ```
- Image URL (IIIF): `https://www.artic.edu/iiif/2/{image_id}/full/843,/0/default.jpg`. The response returned `config.iiif_url = https://www.artic.edu/iiif/2`. AIC's documented standard size is 843 px wide; larger sizes such as 1686 px are often available. That size detail comes from AIC documentation as I remember it and was not re-verified in this session.

**Cleveland Museum of Art (Open Access)**
- Licence: CC0 for public-domain works and for metadata. The API needs no key or token. — [CMA Open Access](https://www.clevelandart.org/open-access) (200 OK); [CMA API](https://openaccess-api.clevelandart.org/)
- Query (tested live): `https://openaccess-api.clevelandart.org/api/artworks/?q=seascape&cc0=1&type=Painting&limit=3` returned works with `share_license_status: CC0` (e.g. Henry Ward Ranger, *Seascape*, https://clevelandart.org/art/1967.21). Each record carries an `images.web / print / full` set. The "full" TIFFs are print resolution, often several thousand px.
- Bulk data: [github.com/ClevelandMuseumArt/openaccess](https://github.com/ClevelandMuseumArt/openaccess)

**Smithsonian Open Access**
- Licence: CC0. The 2020 launch released 2.8M 2D/3D images. CC0 covers only copyright, and other permissions (for example publicity rights) may still apply. Objects with possible restrictions carry CC0 metadata but no media file. — [Smithsonian Open Access dev tools](https://www.si.edu/openaccess/devtools); [21st-century diffusion](https://www.si.edu/openaccess/updates/21st-century-diffusion)
- API: `https://api.si.edu/openaccess/api/v1.0/search?q=...&api_key=KEY`. Keys come from api.data.gov. The `DEMO_KEY` hit `OVER_RATE_LIMIT` in testing, so register a free key. Bulk data is on GitHub and refreshed weekly. — [si.edu devtools](https://www.si.edu/openaccess/devtools)
- Relevance: the Smithsonian American Art Museum holds Hudson River School and Thomas Moran works. Suggested query: `q=Thomas Moran AND online_media_type:Images` (not tested because of the rate limit).

**J. Paul Getty Museum (Open Content)**
- Program page: https://www.getty.edu/projects/open-content-program/ (200 OK, but the fetch returned only the title). Data and API: REST and SPARQL Linked Art API, with IIIF behind the Museum Collections Online site. — [Getty Open Data and APIs](https://www.getty.edu/projects/open-data-apis); [data.getty.edu](https://data.getty.edu/); [collection API docs](https://data.getty.edu/museum/collection/docs/)
- Licence: the Getty has historically released open-content images of public-domain works without restriction (CC0 since about 2020). **Not verified from a fetched page in this session.**

**Nationalmuseum, Stockholm**
- About 6,000 high-resolution images of the most popular paintings and drawings can be downloaded free on Wikimedia Commons, "free to use for any purpose, no authorisation is required." The museum's own online database shows zoomable images, but they "are not available to download in high resolution". A separate media portal serves other high-resolution files. — [Nationalmuseum images FAQ](https://nationalmuseum.se/en/explore-art-and-design/images/faq); [free images](https://www.nationalmuseum.se/en/samlingarna/bilder/fria-bilder)
- Requested credit format: "[Artist]: [Title], [Date], Nationalmuseum (Photo: [photographer]), public domain". This is a request, not a legal requirement. — same FAQ
- Release history: a 2016 press release reported 3,000 images on Commons. — [Nationalmuseum press release](https://www.nationalmuseum.se/en/nationalmuseum-releases-3-000-images-on-wikimedia-commons)
- API: no public REST API was found. Use the Commons category "Paintings in the Nationalmuseum Stockholm" through the Commons API.

**Nasjonalmuseet, Oslo — the restrictive outlier**
- Licence: images of public-domain works are tagged **CC BY-NC**, free to download for non-commercial use only. Commercial or higher-resolution use goes through the Photo Agency, which charges. — [Delivery terms for image files](https://nasjonalmuseet.no/en/about-the-national-museum/collection-management---behind-the-scenes/photo/photo-agency/delivery-terms-for-photographic-materials); [About copyright](https://www.nasjonalmuseet.no/en/collection/about-the-collection/about-copyright)
- Conflicting evidence: a DigitaltMuseum page for a Nasjonalmuseet image showed CC BY. Check the licence tag on each object. — [DigitaltMuseum example](https://digitaltmuseum.no/0210414986607/portrett-av-en-eldre-herre-maleri/media?slide=1)
- API: Collection API v1 was retired in January 2025 and v2 is in development. In the meantime the museum points to the DigitaltMuseum API, which needs a key from KulturIT. API images are capped at 4,000 px on the long side. — [Nasjonalmuseet API page](https://beta.nasjonalmuseet.no/2021/18/nasjonalmuseets-api)
- Collection search UI: https://www.nasjonalmuseet.no/en/collection/

**Statens Museum for Kunst, Copenhagen (SMK Open)**
- Licence (tested live): public-domain records carry `rights: https://creativecommons.org/publicdomain/mark/1.0/` (Public Domain Mark). Free for any use.
- API (tested live, no key): `https://api.smk.dk/api/v1/art/search/?keys=dahl&filters=[public_domain:true],[has_image:true]&offset=0&rows=5` returned 134 hits, with `image_width` values up to 4,214 px in the sample and `image_native` / `image_iiif_id` fields. Front-end URL pattern: `https://open.smk.dk/artwork/image/{object_number}`. — [SMK Open](https://open.smk.dk/en)
- Tip: `keys=dahl` matches portraits *of* Dahl as well as works by him. Filter on `production.creator`. My attempt to use a `[creator:...]` filter returned non-JSON, so its exact syntax is unconfirmed.

**Wikimedia Commons**
- Licence: under the PD-Art policy, faithful photographic reproductions of 2D public-domain artworks are treated as public domain. This is official Commons policy. Commons warns that reuse is at your own risk in jurisdictions that protect such photos. — [Commons:When to use the PD-Art tag](https://commons.wikimedia.org/wiki/Commons:When_to_use_the_PD-Art_tag); [Commons:Reuse of PD-Art photographs](https://commons.wikimedia.org/wiki/Commons:Reuse_of_PD-Art_photographs)
- API: MediaWiki API at `https://commons.wikimedia.org/w/api.php`. Examples:
  - Category listing: `?action=query&list=categorymembers&cmtitle=Category:Paintings_by_Johan_Christian_Dahl&cmtype=file&cmlimit=50&format=json`
  - Full-resolution URL and licence: `?action=query&titles=File:NAME.jpg&prop=imageinfo&iiprop=url|size|extmetadata&format=json`
- **Restriction (tested live):** anonymous curl requests got "You are making too many requests to the API. Please follow the best practices at https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits". You must send a descriptive User-Agent and throttle requests.
- Resolution: often the museum's original master, sometimes 5,000–10,000+ px (for example the NGA and Nationalmuseum uploads). Quality and colour vary by uploader.

**Europeana**
- API (tested live): `https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=Aivazovsky&reusability=open&media=true&qf=TYPE:IMAGE&rows=3` returned 7 results with `rights` of CC0 or CC BY 4.0. `reusability=open` limits results to PDM, CC0, CC BY and CC BY-SA. The demo key `api2demo` works for testing; register a personal key for real use. — [Europeana APIs](https://pro.europeana.eu/page/apis)
- Restriction: rights are set per item by the contributing institution, so check the `rights` field on each item. The sample included a "copy after Aivazovsky" rather than an original, which shows the need for curation.

**Google Arts & Culture**
- There is no public API. Images remain the property of the partner institutions ("you will keep ownership of images you upload"). — [GA&C partner FAQ](https://support.google.com/culturalinstitute/partners/answer/6002688?hl=en)
- Downloads: a download button exists for Met CC0 works. — [Google blog](https://blog.google/outreach-initiatives/arts-culture/new-ways-experience-met-google-arts-culture)
- Its gigapixel zoom views are good for close study of brushwork and craquelure, but treat GA&C as a viewing tool rather than a download source. For downloads, go to the holding museum's own open-access file.

### Inferences
- The fastest path to CC0 masters at real high resolution: NGA (Italian Renaissance and Hudson River School), Met (both styles), CMA (full TIFFs), SMK (Danish Golden Age and Dahl), and Commons for Nationalmuseum.
- For commercial animation, avoid Nasjonalmuseet's own files (CC BY-NC). Look for the same Dahl or Fearnley works at SMK, the Met, Nationalmuseum or on Commons, or rely on the PD-Art position in a jurisdiction where it holds; see section 4.
- For paper cut-out layer animation, CMA "full" TIFFs, NGA downloads and Commons originals are most likely to have enough pixels for clean segmentation. Use IIIF `full/max` requests where a museum supports them.

### Gaps
- Current Rijksmuseum image licence (CC0 vs PDM) and maximum image size were not confirmed on a fetched page.
- NGA's current maximum download resolution and image count were not confirmed (the sources disagree).
- The Getty's licence text was not retrieved (the page fetch was truncated).
- Smithsonian queries were not run because of `DEMO_KEY` rate limits.
- Nationalmuseum's media-portal URL and terms were not checked.

## 2. Pre-filtered search URLs (Madonna and Child, Annunciation, Hudson River School, moonlight, seascape)

### Takeaway
The web URLs below follow each museum's own filter parameters. API URLs marked "tested live" returned results. The web-UI URLs follow documented or observed patterns, but scripted fetches were blocked (403 or 429) on some hosts, so open them in a browser.

### Cited findings
**Met (web UI, `showOnly=openAccess`; the URL pattern was confirmed to exist, but returned 429 to curl):**
- https://www.metmuseum.org/art/collection/search?showOnly=openAccess&q=madonna+and+child
- https://www.metmuseum.org/art/collection/search?showOnly=openAccess&q=annunciation
- https://www.metmuseum.org/art/collection/search?showOnly=openAccess&q=hudson+river+school
- https://www.metmuseum.org/art/collection/search?showOnly=openAccess&q=moonlight
- https://www.metmuseum.org/art/collection/search?showOnly=openAccess&q=seascape

**Met API (v1.1, tested live for these terms):**
- `https://collectionapi.metmuseum.org/public/collection/v1.1/search?q=Madonna%20and%20Child&isPublicDomain=true&hasImages=true&medium=Paintings&limit=50` (total 421)
- `...q=Annunciation...` (63), `...q=moonlight...` (66)
- Replace `q=` with `seascape` or `Hudson%20River%20School` for the other themes (pattern verified, those specific terms not run).

**Art Institute of Chicago:**
- Web: `https://www.artic.edu/collection?q=madonna+and+child&is_public_domain=1&classification_ids=painting`. This uses the AIC website's filter parameters and was not fetched in this session. Use the POST API example in section 1 for reliable filtering.

**Cleveland (API, tested live with q=seascape):**
- `https://openaccess-api.clevelandart.org/api/artworks/?q=seascape&cc0=1&type=Painting`
- Same pattern for `q=madonna%20and%20child`, `q=annunciation`, `q=moonlight` and `q=hudson%20river`.

**SMK (API, tested pattern):**
- `https://api.smk.dk/api/v1/art/search/?keys=m%C3%A5neskin&filters=[public_domain:true],[has_image:true]` ("måneskin" means moonlight in Danish; try also `keys=marine`, `keys=Madonna`)

**Europeana (API, tested pattern):**
- `https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=seascape&reusability=open&media=true&qf=TYPE:IMAGE`

**Rijksmuseum (API, tested pattern):**
- `https://data.rijksmuseum.nl/search/collection?type=painting&imageAvailable=true&description=maanlicht` ("maanlicht" means moonlight in Dutch; search parameter documented in [docs](https://data.rijksmuseum.nl/docs/search))

**Wikimedia Commons categories (well-established category names; not fetched because of rate limiting):**
- https://commons.wikimedia.org/wiki/Category:Hudson_River_School_paintings
- https://commons.wikimedia.org/wiki/Category:Paintings_by_Johan_Christian_Dahl
- https://commons.wikimedia.org/wiki/Category:Paintings_by_Ivan_Aivazovsky
- https://commons.wikimedia.org/wiki/Category:Paintings_by_Caspar_David_Friedrich

### Inferences
- When a web UI blocks scripts, use the API equivalent for batch work. The Met, Cleveland, AIC, SMK, Europeana and Rijksmuseum need no key; Smithsonian needs a free key.

### Gaps
- NGA web-search URLs with an open-access filter could not be verified, because nga.gov returned 403 to scripted requests. NGA's site has an "open access / has images" facet, but its URL parameter was not confirmed.
- The exact Commons category names above were not fetched in this session.

## 3. Notable public-domain works (direct collection pages)

### Takeaway
The Met has a deep, API-verified public-domain set for both styles: Bellini Madonnas, Cole, Bierstadt, Church, Friedrich, Dahl and Aivazovsky. NGA's Raphael Madonnas have confirmed object pages. SMK is the strongest Danish/Nordic source.

### Cited findings
Every Met entry below was confirmed via the API with `isPublicDomain: True` on 2026-12-09.

**Italian Renaissance religious (Met)**
- Giovanni Bellini, *Madonna and Child*, ca. 1465 — https://www.metmuseum.org/art/collection/search/459023
- Giovanni Bellini, *Madonna Adoring the Sleeping Child*, early 1460s — https://www.metmuseum.org/art/collection/search/435640
- Giovanni Bellini, *Madonna and Child*, late 1480s — https://www.metmuseum.org/art/collection/search/435641
- Giovanni Bellini, *Madonna and Child*, ca. 1510 — https://www.metmuseum.org/art/collection/search/435644
- Giovanni Bellini, *Madonna and Child with Saints*, ca. 1505–10 — https://www.metmuseum.org/art/collection/search/435642
- Duccio, *Madonna and Child*, ca. 1290–1300 — https://www.metmuseum.org/art/collection/search/438754
- Simone Martini, *Madonna and Child*, ca. 1326 — https://www.metmuseum.org/art/collection/search/459136
- Vincenzo Foppa, *Madonna and Child*, ca. 1480 — https://www.metmuseum.org/art/collection/search/436311
- Sassetta, *The Annunciation*, 1437–44 — https://www.metmuseum.org/art/collection/search/458966
- Raphael, *Giuliano de' Medici* (portrait) — https://www.metmuseum.org/art/collection/search/437373

**Italian Renaissance (NGA Washington)**
- Raphael, *The Alba Madonna*, c. 1510, Andrew W. Mellon Collection 1937.1.24 — https://www.nga.gov/artworks/26-alba-madonna (legacy URL: https://www.nga.gov/collection/art-object-page.26.html) — [search result](https://www.nga.gov/artworks/26-alba-madonna)
- Raphael, *The Small Cowper Madonna*, c. 1505, Widener Collection 1942.9.57 — NGA object page not resolved. It was a highlight of the [Raphael and America exhibition](https://www.nga.gov/exhibitions/raphael-and-america).

**AIC (API-confirmed `is_public_domain: True`)**
- Correggio, *Virgin and Child with the Young Saint John the Baptist* — https://www.artic.edu/artworks/23972
- Francesco Albani, *Virgin and Child Adored by Saint Francis* — https://www.artic.edu/artworks/15305
- J.M.W. Turner, *Fishing Boats with Hucksters Bargaining for Fish* (seascape) — https://www.artic.edu/artworks/4796
- Caspar David Friedrich, *Statue of the Madonna in the Mountains* (id 50276, a work on paper; its public-domain flag was not checked) — https://www.artic.edu/artworks/50276

**Hudson River School / American Romantic (Met)**
- Thomas Cole, *View from Mount Holyoke … after a Thunderstorm — The Oxbow*, 1836 — https://www.metmuseum.org/art/collection/search/10497
- Thomas Cole, *View on the Catskill — Early Autumn*, 1836–37 — https://www.metmuseum.org/art/collection/search/10501
- Thomas Cole, *A View near Tivoli (Morning)*, 1832 — https://www.metmuseum.org/art/collection/search/10500
- Thomas Cole, *Clouds*, ca. 1838 — https://www.metmuseum.org/art/collection/search/21693
- Albert Bierstadt, *The Rocky Mountains, Lander's Peak*, 1863 — https://www.metmuseum.org/art/collection/search/10154
- Albert Bierstadt, *Merced River, Yosemite Valley*, 1866 — https://www.metmuseum.org/art/collection/search/10150
- Albert Bierstadt, *Nevada Falls, Yosemite*, 1872/73 — https://www.metmuseum.org/art/collection/search/10152
- Albert Bierstadt, *Canadian Rockies (Lake Louise)*, ca. 1889 — https://www.metmuseum.org/art/collection/search/10149
- Frederic Edwin Church, *Heart of the Andes*, 1859 — https://www.metmuseum.org/art/collection/search/10481
- Frederic Edwin Church, *The Aegean Sea*, ca. 1877 — https://www.metmuseum.org/art/collection/search/10480

**Moonlight and seascape (Met)**
- Albert Pinkham Ryder, *Moonlight Marine*, 1870–90 — https://www.metmuseum.org/art/collection/search/11979
- Ralph Albert Blakelock, *A Waterfall, Moonlight*, by 1886 — https://www.metmuseum.org/art/collection/search/10183
- Dwight William Tryon, *Moonlight*, 1887 — https://www.metmuseum.org/art/collection/search/12833
- Ivan Aivazovsky, *A Ship in a Stormy Sea*, 1892 — https://www.metmuseum.org/art/collection/search/435570
- Ivan Aivazovsky, *Ship by Moonlight* — https://www.metmuseum.org/art/collection/search/437979

**German and Nordic Romantic (Met)**
- Caspar David Friedrich, *Two Men Contemplating the Moon*, ca. 1825–30 — https://www.metmuseum.org/art/collection/search/438417
- Johan Christian Dahl, *Two Men before a Waterfall at Sunset*, 1823 — https://www.metmuseum.org/art/collection/search/439344
- Carl Gustav Carus, *An Overgrown Mineshaft*, ca. 1824 — https://www.metmuseum.org/art/collection/search/438947
- Julius von Leypold, *Wanderer in the Storm*, 1835 — https://www.metmuseum.org/art/collection/search/439333
- Note: Thomas Fearnley, *Monolith and Trees* (439374), is flagged `isPublicDomain: False` at the Met, so no Open Access image is available there.

**SMK (J.C. Dahl and Danish Golden Age)**
- The SMK API returned 134 hits for "dahl" with public_domain and has_image filters (`rights` = Public Domain Mark, images up to about 4,200 px). The top hits were portraits *of* Dahl, so filter by creator to get Dahl's own paintings. Front-end pattern: `https://open.smk.dk/artwork/image/{object_number}` — [SMK Open](https://open.smk.dk/en)

**Cleveland seascape examples (CC0)**
- Henry Ward Ranger, *Seascape* — https://clevelandart.org/art/1967.21; William Merritt Chase, *Marine* — https://clevelandart.org/art/1957.422

### Inferences
- The Met's Cole, Bierstadt, Church, Friedrich and Aivazovsky holdings together cover the "sublime landscape" and "moonlit seascape" moods. Its Bellini group covers the Venetian Madonna type.
- *Two Men Contemplating the Moon* and *Moonlight Marine* are strong candidates for silhouette-based paper cut-out layering, because they read as strong figure/ground silhouettes against luminous skies.

### Gaps
- Not resolved in this session: NGA object pages for the Small Cowper Madonna, NGA's Bellini works (e.g. *The Feast of the Gods*), and Cole's *The Voyage of Life* series at NGA. nga.gov blocked scripted access and searches did not surface them.
- J.C. Dahl and Friedrich object pages at Nasjonalmuseet (for example Dahl's *View of Dresden by Moonlight* and *Shipwreck on the Coast of Norway*) were not resolved. Specific Dahl painting pages at SMK were not resolved either.
- Aivazovsky's major works are mostly in Russian, Armenian and Ukrainian collections without open-access APIs. Check Commons for those.

## 4. Legal notes

### Takeaway
In the US, faithful photographs of 2D public-domain paintings are generally uncopyrightable (*Bridgeman v. Corel*, S.D.N.Y. 1999). In the EU, Article 14 of the DSM Directive (2019/790) now says that non-original reproductions of public-domain visual art stay in the public domain. Museum CC0 or PDM labels remove remaining doubt. The main practical restrictions are Nasjonalmuseet's CC BY-NC tagging and per-item rights in aggregators.

### Cited findings
- *Bridgeman Art Library v. Corel Corp.* (S.D.N.Y. 1999): there is no copyright in a photographic reproduction of a 2D public-domain artwork, for lack of originality. The court said it would reach the same result under US law (it had applied UK law first). It is a district-court ruling and has divided experts. — [Wikisource text of the decision](https://en.wikisource.org/wiki/Bridgeman_Art_Library,_Ltd._v._Corel_Corp.); [Wikipedia summary](https://en.wikipedia.org/wiki/Bridgeman_v._Corel)
- DSM Directive Art. 14: when the term of protection of a work of visual art has expired, material from its reproduction is not subject to copyright or related rights, *unless* the material is itself original. This applies to reproductions made before and after the work entered the public domain. — [Directive 2019/790 Art. 14 (legislation.gov.uk)](https://www.legislation.gov.uk/eudr/2019/790/article/14); [Kluwer Copyright Blog](https://legalblogs.wolterskluwer.com/copyright-blog/the-new-copyright-directive-article-14-or-when-the-public-domain-enters-the-new-copyright-directive/); [COMMUNIA](https://communia-association.org/2019/12/11/implementing-new-eu-provision-protects-public-domain/)
- Wikimedia Commons PD-Art is official policy. It treats faithful 2D reproductions as public domain even where local law might assert copyright, and warns reusers to consider their own jurisdiction. — [Commons:When to use the PD-Art tag](https://commons.wikimedia.org/wiki/Commons:When_to_use_the_PD-Art_tag); [Commons:Reuse of PD-Art photographs](https://commons.wikimedia.org/wiki/Commons:Reuse_of_PD-Art_photographs)
- Creative Commons recommends that institutions use CC0 or PDM for faithful reproductions of public-domain works. — [Creative Commons blog](https://creativecommons.org/?p=44734)
- Example dispute: the National Portrait Gallery (London) vs Wikimedia (2009), over UK-law claims in reproductions. — [Wikipedia](https://en.wikipedia.org/wiki/National_Portrait_Gallery_and_Wikimedia_Foundation_copyright_dispute)
- Museum-imposed restrictions:
  - Nasjonalmuseet: CC BY-NC on public-domain images, with commercial use paid through the Photo Agency. — [delivery terms](https://nasjonalmuseet.no/en/about-the-national-museum/collection-management---behind-the-scenes/photo/photo-agency/delivery-terms-for-photographic-materials)
  - Smithsonian: CC0 covers only copyright, and other rights may apply. — [si.edu devtools](https://www.si.edu/openaccess/devtools)
  - NGA: credit is requested but not required, and the Gallery can convey only the rights it holds. — [nga.gov/imagepolicy](https://nga.gov/imagepolicy)
  - Nationalmuseum: credit is requested, not required. — [FAQ](https://nationalmuseum.se/en/explore-art-and-design/images/faq)
  - Google Arts & Culture: rights stay with the partners, and there is no general download right. — [GA&C FAQ](https://support.google.com/culturalinstitute/partners/answer/6002688?hl=en)

### Inferences
- For a commercial animation project, source files explicitly labelled CC0 or PDM: Met, NGA, AIC, CMA, Smithsonian, SMK and (likely) Getty and Rijksmuseum. Commons PD-Art files rest on the Bridgeman/Art. 14 reasoning, which is solid in the US and the EU but less certain in the UK and some other places.
- Cutting up, recolouring or layering a public-domain image creates a derivative work. Your own original contribution can be copyrighted; the underlying painting stays public domain.
- Trademarks and museum names are separate from copyright. Do not imply museum endorsement.

### Gaps
- Post-Brexit UK treatment was not researched; the UK did not implement the DSM Directive. Per-country Art. 14 transpositions were not checked beyond the German example cited by COMMUNIA. This is not legal advice.
