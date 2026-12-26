# Silin Wu · 伍思霖

[English](https://asfos-thu.github.io/) · [中文](https://asfos-thu.github.io/zh.html) · [Blog](https://asfos-thu.github.io/blog/)

GitHub Pages serves the root of `main` directly. Both pages work without a build step.

## Editing

- Keep [index.html](index.html) and [zh.html](zh.html) in sync. Matching section IDs let readers switch languages without losing their place.
- Edit [styles.css](styles.css) for typography and layout. [site.js](site.js) highlights the current section and keeps the language link in sync with it.
- Replace [assets/avatar.jpg](assets/avatar.jpg) to change the profile photo. Update the image dimensions and alt text on both pages.
- Open either HTML file to preview it locally. The [blog](https://github.com/asfos-thu/blog) is maintained separately.

## Chinese fonts

The name and section headings use Noto Serif SC. Body text and navigation use Microsoft YaHei UI when installed, with a bundled Noto Sans SC fallback. The two Noto files include only the Chinese characters and punctuation used on these pages.

When adding Chinese text or moving it between headings and body text, refresh the subsets with [Noto Serif SC](https://github.com/google/fonts/tree/main/ofl/notoserifsc) and [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) from Google Fonts. Keep the original TTFs outside the site.

```sh
python -m pip install "fonttools[woff]"
python tools/subset_fonts.py "../NotoSerifSC[wght].ttf" "../NotoSansSC[wght].ttf"
```

## Credits

The page structure adapts [Korbinian Moller's personal website template](https://github.com/korbinianmoller/personal_website_template) under its [MIT license](assets/template-license.txt).
The GitHub mark is from [Octicons](https://github.com/primer/octicons) ([MIT](assets/octicons-license.txt)).
The site serves [Inter](assets/fonts/inter-OFL.txt) and [Newsreader](assets/fonts/newsreader-OFL.txt) locally, distributed by [Fontsource](https://fontsource.org/) under the SIL Open Font License.
The [Noto Serif SC](assets/fonts/noto-serif-sc-OFL.txt) and [Noto Sans SC](assets/fonts/noto-sans-sc-OFL.txt) subsets are also distributed under the SIL Open Font License.
