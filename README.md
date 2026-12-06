# Digital Pathology Case Template for OpenSeadragon

Build a digital pathology teaching case with zoomable whole-slide images (WSI), Deep Zoom (.dzi) tiles and browser-based virtual microscopy. The template includes OpenSeadragon examples for one slide, synchronized side-by-side views and a curtain comparison.

A template for pathologists, educators and computational pathology developers who want to publish teaching slides. See the production [Patoloji Atlası](https://www.patolojiatlasi.com/) or [Histopathology Atlas](https://www.histopathologyatlas.com/) for assembled cases.

**Türkçe:** Patoloji eğitim olguları için şablon. Tam kesit görüntülerini Deep Zoom karolarıyla yayımlayın ve OpenSeadragon ile aynı olgunun farklı boyamalarını karşılaştırın.

## Preparing a case

Completed RGB microscope mosaics can also be prepared with the local sibling
Pathology Atlas Pipeline checkout's `import_stitched_tiff.py`; usage and evidence
are in its `docs/slideprep-atlas-integration.md`. Copy the generated `.dzi`, matching `_files` directory (including
`vips-properties.xml`), and `.import.json` into the case. Keep the original TIFF
separately, and check colour, seams, and physical calibration in QuPath before
publishing. The import performs no stitching or inpainting.


Use the case record example below to supply the Turkish and English case titles, organ, teaching topic and published viewer URL. Give each published viewer a distinct title and description. If you add a canonical link, point it to that viewer's final public URL.

```html
<title>Case name | Stain | Histopathology Atlas</title>
<meta name="description" content="Brief description of this teaching slide and stain.">
```

```zsh

vips dzsave "HE.svs[rgb]" HE --tile-size=254 --overlap=1 --depth=onepixel --suffix=.jpeg --keep=none

# [rgb] decodes OpenSlide as 3-band RGB without an unused alpha channel.
# --keep=none strips scanner metadata and multi-MB scanner ICC profiles
# (use --keep=icc only when an embedded profile is 64 KB or smaller).
# dzsave copies scanner model, serial and software, scan and conversion dates
# and the scanner's file name into HE_files/vips-properties.xml. Reduce it to
# image size and resolution, then confirm the folder is safe to publish:
python3 sanitize_sidecar.py
python3 sanitize_sidecar.py --check

```


```
update html file to match .dzi file

```


> consider using git_push.sh script to upload files to github, since the number of generated files is huge

> after upload complete, do not forget to activate github pages for the new repository










[https://images.patolojiatlasi.com/template/](https://images.patolojiatlasi.com/template/)

[https://images.patolojiatlasi.com/template/HE1.html](https://images.patolojiatlasi.com/template/HE1.html)


**TemplateTR**

[Tam Ekran Görmek İçin Resmi Tıklayın](https://images.patolojiatlasi.com/template/HE1.html)

<a href="https://images.patolojiatlasi.com/template/HE1.html"><img alt="Tam Ekran Görmek İçin Resmi Tıklayın" src ="https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE1.png" style="width:25%;"></a>



**TemplateEN**

[Click for Full Screen WSI](https://images.patolojiatlasi.com/template/HE1.html)

<a href="https://images.patolojiatlasi.com/template/HE1.html"><img alt="Click for Full Screen WSI" src ="https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE1.png" style="width:25%;"></a>







Mikroskopik görüntüleri inceleyin:

<iframe src="https://images.patolojiatlasi.com/template/HE1.html" style="height:600px;width:100%;" data-external="1"></iframe>


See Microscopy with viewer:

<iframe src="https://images.patolojiatlasi.com/template/HE1.html" style="height:600px;width:100%;" data-external="1"></iframe>







[https://images.patolojiatlasi.com/template/](https://images.patolojiatlasi.com/template/)

[https://images.patolojiatlasi.com/template/HE2.html](https://images.patolojiatlasi.com/template/HE2.html)


**TemplateTR**

[Tam Ekran Görmek İçin Resmi Tıklayın](https://images.patolojiatlasi.com/template/HE2.html)

<a href="https://images.patolojiatlasi.com/template/HE2.html"><img alt="Tam Ekran Görmek İçin Resmi Tıklayın" src ="https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE2.png" style="width:25%;"></a>



**TemplateEN**

[Click for Full Screen WSI](https://images.patolojiatlasi.com/template/HE2.html)

<a href="https://images.patolojiatlasi.com/template/HE2.html"><img alt="Click for Full Screen WSI" src ="https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE2.png" style="width:25%;"></a>







Mikroskopik görüntüleri inceleyin:

<iframe src="https://images.patolojiatlasi.com/template/HE2.html" style="height:600px;width:100%;" data-external="1"></iframe>


See Microscopy with viewer:

<iframe src="https://images.patolojiatlasi.com/template/HE2.html" style="height:600px;width:100%;" data-external="1"></iframe>





```yaml
- stainname: template-HE1
  reponame: template
  titleTR: TemplateTR
  titleEN: TemplateEN
  organTR: ''
  organEN: ''
  speciality: ''
  type: published
  author:
  - Serdar Balci
  - Memorial Patoloji
  date: 2024-03-09
  url: https://images.patolojiatlasi.com/template/HE1.html
  note: ''
  categoriesTR:
  - ''
  - ''
  - ''
  - patoloji
  - atlas
  - histopatoloji
  - whole slide image
  - sanal mikroskop
  categoriesEN:
  - ''
  - ''
  - ''
  - pathology
  - atlas
  - histopathology
  - whole slide image
  - virtual microscopy
  - virtual microscope
  screenshot: https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE1.png
  github: https://github.com/pathologyatlas/template
  githubpage: https://pathologyatlas.github.io/template
  youtube: https://www.youtube.com/watch?v=youtube_link
```



```yaml
- stainname: template-HE2
  reponame: template
  titleTR: TemplateTR
  titleEN: TemplateEN
  organTR: ''
  organEN: ''
  speciality: ''
  type: published
  author:
  - Serdar Balci
  - Memorial Patoloji
  date: 2024-03-09
  url: https://images.patolojiatlasi.com/template/HE2.html
  note: ''
  categoriesTR:
  - ''
  - ''
  - ''
  - patoloji
  - atlas
  - histopatoloji
  - whole slide image
  - sanal mikroskop
  categoriesEN:
  - ''
  - ''
  - ''
  - pathology
  - atlas
  - histopathology
  - whole slide image
  - virtual microscopy
  - virtual microscope
  screenshot: https://www.patolojiatlasi.com/screenshots/thumbnail_template-HE2.png
  github: https://github.com/pathologyatlas/template
  githubpage: https://pathologyatlas.github.io/template
  youtube: https://www.youtube.com/watch?v=youtube_link
```




<hr>

<a href="https://www.patolojiatlasi.com/"><img src ="https://www.patolojiatlasi.com/images/coverTR.png" style="width:50%;"></a>

<a href="https://www.histopathologyatlas.com/"><img src ="https://www.patolojiatlasi.com/images/coverEN.png" style="width:50%;"></a>



- Sosyal medyadan derlenen görüntülerden oluşan patoloji notları için [tıklayın](https://www.patolojinotlari.com/).

- For social media based pathology notes [click here](https://www.patolojinotlari.com/).

<a href="https://www.patolojinotlari.com/"><img src ="https://www.patolojiatlasi.com/images/patolojinotlari.com.png" style="width:50%;"></a>



<iframe width="160" height="400" src="https://leanpub.com/patolojiatlasi/embed" frameborder="0" allowtransparency="true"></iframe>



<a href="https://play.google.com/store/books/details?id=um5jEAAAQBAJ&pcampaignid=pcampaignidMKT-Other-global-all-co-prtnr-py-PartBadge-Mar2515-1"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/tr_badge_web_generic.png" style="width: 250px;"></a>




<a href="https://books.apple.com/us/book/patoloji-atlas%C4%B1/id6456452218?itscg=30200&amp;itsct=books_box_badge&amp;ls=1" style="display: inline-block; overflow: hidden; border-radius: 13px; width: 250px; height: 83px;"><img src="https://tools.applemediaservices.com/api/badges/get-it-on-apple-books/badge/tr-tr?size=250x83&amp;releaseDate=1690848000" alt="Get it on Apple Books" style="border-radius: 13px; width: 250px; height: 83px;"></a>






| Atıf için (Citation)                                                                                                                                                                                                                                                                                     |
|------------------------------------------------------------------------|
| [![](https://zenodo.org/badge/452585667.svg)](https://zenodo.org/badge/latestdoi/452585667)                                                                                                                                                                                                              |
| [Open Science Framework DOI: 10.17605/OSF.IO/6W5K8](https://osf.io/6w5k8/)                                                                                                                                                                                                                               |
| [![](https://img.shields.io/github/issues/patolojiatlasi/patolojiatlasi.github.io)](https://github.com/patolojiatlasi/patolojiatlasi.github.io/issues)                                                                                                                                                   |
| [![](https://img.shields.io/github/license/patolojiatlasi/patolojiatlasi.github.io)](https://github.com/patolojiatlasi/patolojiatlasi.github.io/blob/main/LICENSE)                                                                                                                                       |
| <a href="https://twitter.com/intent/tweet?text=Wow:&url=https%3A%2F%2Fwww.patolojiatlasi.com%2F%20@patolojinotlari%20@serdarbalci%20"><img src="https://img.shields.io/twitter/url?label=Patoloji%20Atlas%C4%B1&amp;style=social&amp;url=https%3A%2F%2Fwww.patolojiatlasi.com%2F" alt="Twitter"/></a>    |
| <a href="https://twitter.com/intent/tweet?text=Wow:&url=https%3A%2F%2Fwww.patolojinotlari.com%2F%20@patolojinotlari%20@serdarbalci%20"><img src="https://img.shields.io/twitter/url?label=Patoloji%20Notlar%C4%B1&amp;style=social&amp;url=https%3A%2F%2Fwww.patolojinotlari.com%2F" alt="Twitter"/></a> |


