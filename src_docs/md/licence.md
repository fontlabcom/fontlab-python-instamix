---
this_file: src_docs/md/licence.md
---

# Licence and attribution

The repository Apache 2.0 licence and each retained component notice apply to their respective material. This website does not replace or broaden those grants.

- [LICENSE](assets/LICENSE) — exact retained legal bytes.

`src/fontlab_instamix/platformdirs.py` vendors a small part of [platformdirs](https://github.com/tox-dev/platformdirs) and keeps its MIT licence and copyright notice in the file header. The rest of the package is Apache 2.0.

## Current English browser payload

The site uses fly-january 0.4.0 or later (remote theme assets). The installed theme’s licence is catalogued in the [browser-component record](assets/current-frontend-notices.json). That record also lists the upstream notices, package archives and source maps for MaterialX 10.1.8.

The [English-only omission manifest](assets/english-search-omissions.json) binds all 35 unused lunr-languages 1.20.0 helpers, including Wordcut and TinySegmenter. The build rejects theme/search-language, corpus, vendor-set/hash and local HTML-reference drift before removing them. It binds seven unchanged MaterialX files and the two MaterialX stylesheets rescaled by fly-january. Historical complete outputs remain recovery evidence; omitted helpers are not represented as currently distributed or relicensed.

The main source map retains 211 preferred sources, including 128 exact NPM source matches; the worker map retains 13 sources, including Lunr 2.3.9. The exact clipboard distribution embeds its dependencies; select, good-listener and delegate retain their upstream README MIT link and Zeno Rocha attribution, without invented standalone licence text or dates. The two CSS maps describe the original MaterialX output and contain source names only. The rescaled stylesheets do not link to these maps.

Material Design icons retain the Pictogrammers notice and Apache 2.0 icon terms or specifically stated underlying terms; code is MIT. Font Awesome Free retains Fonticons attribution and CC-BY 4.0 terms. Octicons retains GitHub's MIT notice; Lucide retains ISC and inherited notices. Of 45 observed ordered SVG path tuples, 43 match installed MaterialX icon path tuples exactly, including `fontawesome/solid/caret-down.svg` used by `--md-version-icon`. Its unchanged CSS header identifies Font Awesome Free 7.1.0, Copyright 2025 Fonticons, Inc., and CC-BY-4.0 icon terms; the full Font Awesome notice remains available below. The official Font Awesome 7.1.0 NPM caret SVG has different raw path bytes from the installed icon and CSS. The two unmatched Lucide focus/download tuples retain their pinned SCSS attribution. No unchanged-primary SVG, whole-geometry or optimizer-recipe equivalence is claimed.

FontLab hosts the menu and footer script. Google Fonts and Adobe Fonts supply external font resources. jsDelivr serves the PhotoSwipe 5.4.4 stylesheet and on-demand lightbox scripts. Build dependencies and local/hosted publication have separate qualification.

| Component / retained terms    | Version                              | Exact full notice or upstream README licence section                                                                                               |
| ----------------------------- | ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| clipboard                     | 2.0.11                               | [LICENSE.txt](assets/current-frontend/clipboard/LICENSE.txt)                                                                                       |
| tiny-emitter                  | 2.1.0                                | [LICENSE.txt](assets/current-frontend/tiny-emitter/LICENSE.txt)                                                                                    |
| escape-html                   | 1.0.3                                | [LICENSE.txt](assets/current-frontend/escape-html/LICENSE.txt)                                                                                     |
| focus-visible                 | 5.2.1                                | [LICENSE.md.txt](assets/current-frontend/focus-visible/LICENSE.md.txt)                                                                             |
| rxjs                          | 7.8.2                                | [LICENSE.txt.txt](assets/current-frontend/rxjs/LICENSE.txt.txt)                                                                                    |
| tslib                         | 2.7.0                                | [LICENSE.txt.txt](assets/current-frontend/tslib/LICENSE.txt.txt); [CopyrightNotice.txt.txt](assets/current-frontend/tslib/CopyrightNotice.txt.txt) |
| lunr                          | 2.3.9                                | [LICENSE.txt](assets/current-frontend/lunr/LICENSE.txt)                                                                                            |
| material-design-color         | 2.3.2                                | [LICENSE.txt](assets/current-frontend/material-design-color/LICENSE.txt)                                                                           |
| @mdi/svg                      | 7.4.47                               | [LICENSE.txt](assets/current-frontend/@mdi-svg/LICENSE.txt)                                                                                        |
| @fortawesome/fontawesome-free | 7.1.0                                | [LICENSE.txt.txt](assets/current-frontend/@fortawesome-fontawesome-free/LICENSE.txt.txt)                                                           |
| @primer/octicons              | 19.25.0                              | [LICENSE.txt](assets/current-frontend/@primer-octicons/LICENSE.txt)                                                                                |
| lucide-static                 | 1.11.0                               | [LICENSE.txt](assets/current-frontend/lucide-static/LICENSE.txt)                                                                                   |
| select                        | 1.1.2                                | [readme.md.txt](assets/current-frontend/select/readme.md.txt)                                                                                      |
| good-listener                 | 1.2.2                                | [readme.md.txt](assets/current-frontend/good-listener/readme.md.txt)                                                                               |
| delegate                      | 3.2.0                                | [readme.md.txt](assets/current-frontend/delegate/readme.md.txt)                                                                                    |
| fly-january                   | 0.4.0 or later (remote theme assets) | [Apache 2.0 licence](assets/LICENSE)                                                                                                               |
| MaterialX10.1.8               | retained terms                       | [materialx-10.1.8-LICENSE.txt](assets/current-frontend/retained/materialx-10.1.8-LICENSE.txt)                                                      |
| Retained corresponding terms  | retained terms                       | [apache-2.0.txt.txt](assets/current-frontend/retained/apache-2.0.txt.txt)                                                                          |
| Retained corresponding terms  | retained terms                       | [cc-by-4.0.txt.txt](assets/current-frontend/retained/cc-by-4.0.txt.txt)                                                                            |
| Retained corresponding terms  | retained terms                       | [w3c-focus-visible.txt.txt](assets/current-frontend/retained/w3c-focus-visible.txt.txt)                                                            |
| Retained corresponding terms  | retained terms                       | [mit-basecoat-css.txt.txt](assets/current-frontend/retained/mit-basecoat-css.txt.txt)                                                              |
| Retained corresponding terms  | retained terms                       | [mit-daisyui.txt.txt](assets/current-frontend/retained/mit-daisyui.txt.txt)                                                                        |
| Retained corresponding terms  | retained terms                       | [mit-tailwindcss.txt.txt](assets/current-frontend/retained/mit-tailwindcss.txt.txt)                                                                |
| Retained corresponding terms  | retained terms                       | [ofl-roboto.txt.txt](assets/current-frontend/retained/ofl-roboto.txt.txt)                                                                          |
| Retained corresponding terms  | retained terms                       | [ofl-robotomono.txt.txt](assets/current-frontend/retained/ofl-robotomono.txt.txt)                                                                  |
