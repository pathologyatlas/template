# Escape a string for use inside a JSON string literal (used in the JSON-LD block).
json_escape <- function(x) {
  x <- gsub("\\", "\\\\", x, fixed = TRUE)
  x <- gsub("\"", "\\\"", x, fixed = TRUE)
  x <- gsub("\n", " ", x, fixed = TRUE)
  x
}

html_text <- function(TemplateTR, TemplateEN, stain, dzi_info, template = "template", base_url = "https://images.patolojiatlasi.com") {
  html_string <- '<html lang="en"> <!-- do not use <!DOCTYPE html> -->

<head>
  <meta charset="utf-8" />

  <title>{{case_name}} | {{stain}} Whole-Slide Image</title>
  <meta name="description" content="Explore the {{stain}} whole-slide image for {{case_name}} in a browser-based virtual microscope.">
  <meta name="author" content="Serdar Balcı">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{{page_url}}">

  <!-- Social previews. Replace og:image with the case thumbnail once one is published
       (for example https://www.patolojiatlasi.com/screenshots/thumbnail_{{template}}-{{stain}}.png). -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pathology Atlas | Patoloji Atlası">
  <meta property="og:title" content="{{case_name}} | {{stain}} Whole-Slide Image">
  <meta property="og:description" content="Explore the {{stain}} whole-slide image for {{case_name}} in a browser-based virtual microscope.">
  <meta property="og:url" content="{{page_url}}">
  <meta property="og:image" content="https://images.patolojiatlasi.com/img/android-chrome-512x512.png">
  <meta property="og:image:alt" content="Pathology Atlas logo">
  <meta property="og:locale" content="en_US">
  <meta property="og:locale:alternate" content="tr_TR">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{{case_name}} | {{stain}} Whole-Slide Image">
  <meta name="twitter:description" content="Explore the {{stain}} whole-slide image for {{case_name}} in a browser-based virtual microscope.">
  <meta name="twitter:image" content="https://images.patolojiatlasi.com/img/android-chrome-512x512.png">

  <!-- schema.org metadata. "about" must name the diagnosis of the case; edit it if the
       English case name is not the diagnosis. -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": ["MedicalWebPage", "LearningResource"],
    "name": "{{{json_title}}}",
    "description": "{{{json_description}}}",
    "url": "{{page_url}}",
    "inLanguage": "en",
    "about": { "@type": "MedicalCondition", "name": "{{{json_case_name}}}"{{{json_alt_name}}} },
    "learningResourceType": "Virtual microscopy whole-slide image",
    "educationalUse": "Self-study",
    "audience": { "@type": "Audience", "audienceType": "Pathologists, pathology residents and medical students" },
    "isPartOf": { "@type": "WebSite", "name": "Pathology Atlas", "url": "https://www.histopathologyatlas.com/" },
    "author": {
      "@type": "Person",
      "name": "Serdar Balcı",
      "sameAs": "https://orcid.org/0000-0002-7852-3851"
    }
  }
  </script>

  
  <meta name="viewport" content="width=device-width, initial-scale=1.0">



  <link rel="apple-touch-icon" sizes="180x180" href="https://images.patolojiatlasi.com/img/apple-touch-icon.png">
  <link rel="icon" type="image/png" sizes="32x32" href="https://images.patolojiatlasi.com/img/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="https://images.patolojiatlasi.com/img/favicon-16x16.png">
  <link rel="manifest" href="https://images.patolojiatlasi.com/img/site.webmanifest">
  <link rel="icon" href="https://images.patolojiatlasi.com/img/favicon.ico" type="image/x-icon" />


  <script src="https://images.patolojiatlasi.com/openseadragon/openseadragon.min.js"></script>
  <script src="./openseadragon/openseadragon.min.js"></script>

  <!-- <script src="openseadragon/openseadragon-scalebar.js"></script> -->


</head>
<body>
  <h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;">{{case_name}} | {{stain}} whole-slide image</h1>
  <noscript>This page is an interactive virtual microscope and needs JavaScript. {{case_name}} | {{stain}} whole-slide image.</noscript>
  <div>
    <label for="rotation-slider">Rotate Image:</label>
    <input type="range" id="rotation-slider" min="0" max="360" value="0">
  </div>
  <div id="openseadragon1" style="width: 100%; height: 95%;"></div>
  <script type="text/javascript">
    var viewer = OpenSeadragon({
      id: "openseadragon1",
      prefixUrl: "https://images.patolojiatlasi.com/openseadragon/images/",
      showHomeControl: false,
      showRotationControl: true,
      showNavigator: true,
      showFlipControl: true,
      navigatorBackground: "rgb(240, 240, 240)",
      tileSources: {
        Image: {
          Url: "./{{stain}}_files/",
          TileSize: "254",
          Overlap: "1",
          Format: "jpeg",
          ServerFormat: "Default",
          xmlns: "http://schemas.microsoft.com/deepzoom/2008",
          Size: {
            Width: "{{width}}",
            Height: "{{height}}"
          }
        }
      }

      // ,
      // tileSources: "yourwsi.dzi",
      // sequenceMode: false,
      // autoHideControls: true,
      // animationTime: 1.0,
      // blendTime: 0.6,
      // constrainDuringPan: true,
      // maxZoomPixelRatio: 1,
      // visibilityRatio: 1,
      // zoomPerScrolli: 1,
      // defaultZoomLevel: 1,
      // showReferenceStrip: true,
      // showNavigator:  true,
      // showFullPageControl: false


    });

    /*     viewer.scalebar({
            minWidth: "100px",
            pixelsPerMeter: "1.98255e+06",
            fontFamily: "Arial",
            backgroundColor: "rgba(255, 255, 255, 0.5)",
            fontSize: "small",
            barThickness: "2",
            xOffset: "10",
            yOffset: "10"
        }); */






    // Add a keydown event listener to the document
    document.addEventListener("keydown", function (event) {


      switch (event.keyCode) {
        case 90: // "Z" key for zoom in
          viewer.viewport.zoomBy(1.2);
          viewer.viewport.applyConstraints();
          break;
        case 88: // "X" key for zoom out
          viewer.viewport.zoomBy(0.8);
          viewer.viewport.applyConstraints();
          break;
        case 37: // Left arrow key
        case 65: // "A" key
          viewer.viewport.panBy(new OpenSeadragon.Point(-0.05, 0));
          viewer.viewport.applyConstraints();
          break;
        case 38: // Up arrow key
        case 87: // "W" key
          viewer.viewport.panBy(new OpenSeadragon.Point(0, -0.05));
          viewer.viewport.applyConstraints();
          break;
        case 39: // Right arrow key
        case 68: // "D" key
          viewer.viewport.panBy(new OpenSeadragon.Point(0.05, 0));
          viewer.viewport.applyConstraints();
          break;
        case 40: // Down arrow key
        case 83: // "S" key
          viewer.viewport.panBy(new OpenSeadragon.Point(0, 0.05));
          viewer.viewport.applyConstraints();
          break;
      }
    });


    document.getElementById("rotation-slider").addEventListener("input", function (event) {
      var rotationAngle = event.target.value;
      viewer.viewport.setRotation(parseFloat(rotationAngle));
    });


  </script>
</body>
</html>

'

  case_name <- trimws(TemplateEN)
  if (!nzchar(case_name)) case_name <- trimws(TemplateTR)
  html_text_list <- list()
  for (s in trimws(stain)) {
    page_url <- paste0(sub("/+$", "", base_url), "/", trimws(template), "/", s, ".html")
    page_title <- paste0(case_name, " | ", s, " Whole-Slide Image")
    page_desc <- paste0("Explore the ", s, " whole-slide image for ", case_name,
                        " in a browser-based virtual microscope.")
    tr_name <- trimws(TemplateTR)
    alt_name <- if (nzchar(tr_name) && !identical(tr_name, case_name)) {
      paste0(', "alternateName": "', json_escape(tr_name), '"')
    } else ""
    data <- list(
      case_name = case_name,
      template = trimws(template),
      page_url = page_url,
      json_title = json_escape(page_title),
      json_description = json_escape(page_desc),
      json_case_name = json_escape(case_name),
      json_alt_name = alt_name,
      stain = s,
      width = dzi_info[[s]]$width,
      height = dzi_info[[s]]$height
    )
    text <- whisker::whisker.render(html_string, data)
    html_text_list[[s]] <- text
  }
  return(html_text_list)
}

