```{.yaml code-line-numbers="{{lines}}"}
---
title: "Polling Places Report"
author: "Isabella Velásquez"
date: today
format:
  {{format}}:
    embed-resources: true{{#theme}}
    theme: {{theme}}{{/theme}}{{#custom}}
    theme: [default, custom.scss]{{/custom}}{{#pdf}}
  pdf: default{{/pdf}}{{#banner}}
title-block-banner: {{{banner}}}{{/banner}}
execute:
  echo: false
  message: false
  warning: false
---
```
