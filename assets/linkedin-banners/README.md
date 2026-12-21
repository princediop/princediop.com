# LinkedIn banners

Four banners in the site's design, each 3168×792 px (2× LinkedIn's 1584×396, so they stay sharp).
Click a link to download the file.

| Banner | Download |
| --- | --- |
| 1. Dot field, light: orange dot grid bending around an orange centrepiece | [linkedin-banner-1-dot-field-light.png](https://github.com/princediop/princediop.com/raw/main/assets/linkedin-banners/linkedin-banner-1-dot-field-light.png) |
| 2. Dot field, dark: same on near-black, centrepiece on the right third | [linkedin-banner-2-dot-field-dark.png](https://github.com/princediop/princediop.com/raw/main/assets/linkedin-banners/linkedin-banner-2-dot-field-dark.png) |
| 3. Globe: dotted globe centred, Dakar to New York routes, faint ink dot grid | [linkedin-banner-3-globe.png](https://github.com/princediop/princediop.com/raw/main/assets/linkedin-banners/linkedin-banner-3-globe.png) |
| 4. Price feed: dark chart with orange oracle updates, "The data layer for on-chain finance" | [linkedin-banner-4-price-feed.png](https://github.com/princediop/princediop.com/raw/main/assets/linkedin-banners/linkedin-banner-4-price-feed.png) |

![Banner 1](linkedin-banner-1-dot-field-light.png)
![Banner 2](linkedin-banner-2-dot-field-dark.png)
![Banner 3](linkedin-banner-3-globe.png)
![Banner 4](linkedin-banner-4-price-feed.png)

## Re-exporting

`source/banner.html` draws all banners. Pick one with the hash: `#1` dot field light, `#2` dot field dark, `#5` centred globe, `#4` price feed (`#3` is an earlier globe-with-headline version). To export one at 2×:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=1584,396 --virtual-time-budget=10000 --screenshot="$PWD/out.png" "file://$PWD/source/banner.html#5"
```
