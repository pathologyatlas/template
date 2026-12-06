# Digital Pathology Case Template for OpenSeadragon

Build a digital pathology teaching case with zoomable whole-slide images (WSI), Deep Zoom (`.dzi`) tiles and browser-based virtual microscopy. The template contains OpenSeadragon viewers for a single slide (`HE.html`), an annotated slide (`HE_annotated.html`), all stains in sequence (`all.html`), synchronized side-by-side views (`sidebyside.html`) and a curtain comparison (`curtain.html`), plus the R tools that generate the case pages.

For pathologists, educators and computational pathology developers who want to publish teaching slides. See the production [Patoloji Atlası](https://www.patolojiatlasi.com/) and [Histopathology Atlas](https://www.histopathologyatlas.com/) for assembled cases. Live demo: <https://images.patolojiatlasi.com/template/HE.html>.

**Türkçe:** Patoloji eğitim olguları için şablon. Tam kesit görüntülerini Deep Zoom karolarıyla yayımlayın ve OpenSeadragon ile aynı olgunun farklı boyamalarını karşılaştırın.

## Steps for a new case

1. Create a new repository from this template. Its name becomes the case slug, for example `lymphocytic-gastritis`.
2. Convert each slide to Deep Zoom tiles with [libvips](https://www.libvips.org/) (version 8.15 or newer, because `--keep` replaced `--strip`):

   ```zsh
   vips dzsave "HE.svs[rgb]" HE --tile-size=254 --overlap=1 --depth=onepixel --suffix=.jpeg --keep=none
   ```

   `[rgb]` decodes OpenSlide as 3-band RGB without an unused alpha channel. `--keep=none` strips scanner metadata and scanner ICC profiles, which can be several MB (use `--keep=icc` only when the embedded profile is 64 KB or smaller).
3. Remove scanner details from the sidecar. `vips dzsave` copies the scanner model, serial number, software, scan and conversion dates and the scanner's file name into `HE_files/vips-properties.xml`. Reduce it to image size and resolution, then confirm that the folder is safe to publish:

   ```zsh
   python3 sanitize_sidecar.py
   python3 sanitize_sidecar.py --check
   ```
4. Create the viewer pages. Either use the R generators (`app.R` or `app2.R`, a Shiny form that calls `generate_html.R` and `generate_qmd.R`), or copy the example pages and edit them by hand. The generator fills in the title, description, canonical link, social preview tags and schema.org data of each page; with a hand-edited page, replace every `TEMPLATE_*` placeholder (`grep -n TEMPLATE_ *.html` must return nothing):

   | Placeholder | Meaning |
   |---|---|
   | `TEMPLATE_CASE_SLUG` | repository name, for example `lymphocytic-gastritis` |
   | `TEMPLATE_DIAGNOSIS_EN`, `TEMPLATE_DIAGNOSIS_TR` | diagnosis of the case in English and Turkish (used as the `about` value in the schema.org data) |
   | `TEMPLATE_TITLE`, `TEMPLATE_DESCRIPTION` | a title and a one-sentence description that are different on every page |
5. In `_config.yml` set `title`, `description` and `baseurl: /<repository-name>`.
6. Upload with `git_push.sh`, which commits in batches because a case has thousands of tile files. It refuses to push while `vips-properties.xml` still holds scanner metadata.
7. Activate GitHub Pages for the new repository.

Completed RGB microscope mosaics can also be prepared with `import_stitched_tiff.py` from the separate, local Pathology Atlas Pipeline tool (not part of this repository; see its `docs/slideprep-atlas-integration.md`). Copy the generated `.dzi`, the matching `_files` directory (including `vips-properties.xml`) and `.import.json` into the case. Keep the original TIFF elsewhere, and check colour, seams and physical calibration in QuPath before publishing. The import performs no stitching or inpainting.

## Search engine and sharing metadata

Every viewer page should have its own `<title>` and `<meta name="description">`, a canonical link to its final public URL, Open Graph and Twitter tags, and schema.org JSON-LD (`MedicalWebPage` and `LearningResource`, with the diagnosis as `about` and the author's ORCID). Because the viewers are canvas-only, each page also carries a visually hidden `<h1>` so that crawlers and screen readers get a heading. `_config.yml` enables `jekyll-seo-tag` and `jekyll-sitemap` for the Jekyll index page and the sitemap.

The Open Graph image is the Pathology Atlas logo until the case has its own thumbnail (for example `https://www.patolojiatlasi.com/screenshots/thumbnail_<case>-<stain>.png`). When it exists, replace `og:image` and `twitter:image`.

## Related repositories

- [pathologyatlas/make-html-WSI](https://github.com/pathologyatlas/make-html-WSI): more information on building the viewers.
- [pathologyatlas/template](https://github.com/pathologyatlas/template): this repository.

## Citation

Balcı S. Pathology Atlas (Patoloji Atlası). Zenodo. <https://doi.org/10.5281/zenodo.6382734>. ORCID: [0000-0002-7852-3851](https://orcid.org/0000-0002-7852-3851).
