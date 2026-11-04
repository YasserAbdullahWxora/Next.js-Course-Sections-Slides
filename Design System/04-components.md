# Components

Borders are `4px solid #121212`, corners square, shadows hard (`Xpx Ypx 0px color`). `MONO` below = `font-family:'Space Mono', 'Courier New', monospace`. Arabic text is always wrapped `&#8235;…&#8236;` (07).

## English title box (yellow, ink shadow)
```html
<p style="MONO;font-size:72px;font-weight:700;line-height:1.15;background:#FFD500;border:4px solid #121212;box-shadow:12px 12px 0px #121212;padding:6px 48px">PRODUCTION READY</p>
```

## Arabic heading (no box)
```html
<h2 style="font-size:76px;font-weight:700;line-height:1.1;text-align:center">&#8235;تجربتين… وكود واحد&#8236;</h2>
```

## Subtitle line
```html
<p style="font-size:38px;font-weight:700;text-align:center">&#8235;ثقة على قد المخاطرة… مش شهادة كمال&#8236;</p>
```

## Subtitle box (cream, orange shadow)
```html
<p style="font-size:34px;font-weight:700;text-align:center;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:12px 40px">&#8235;كود واحد، استضافة واحدة، وبيئتين&#8236;</p>
```

## Bottom bar (orange or yellow, ink shadow)
```html
<p style="font-size:34px;font-weight:700;text-align:center;background:#FF4B1F;border:4px solid #121212;box-shadow:10px 10px 0px #121212;padding:14px 48px">&#8235;مش Perfect، ومش Zero Bugs، ومش Hyperscale&#8236;</p>
```

## Card with header strip
```html
<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">
  <div style="display:flex;align-items:center;justify-content:space-between;background:#FFD500;border-bottom:4px solid #121212;padding:12px 22px">
    <p style="MONO;font-size:30px;font-weight:700">GOOD FIT</p>
    <p style="font-size:28px;font-weight:700">&#8235;مناسب لمين؟&#8236;</p>
  </div>
  <p style="font-size:30px;font-weight:600;line-height:1.45;text-align:right;padding:22px 26px">&#8235;فرونت كتير وباك إند بسيط.&#8236;</p>
</div>
```
Header variants: yellow · orange `#FF4B1F` · ink `#121212` with yellow mono + cream Arabic.

## Good vs bad panels
Bad panel: orange header + `×` in a cream bordered box. Good panel: yellow header + `<x-icon name="Check">` (yellow) on an ink square. Each ends with a chip flow row separated by `border-top:3px solid #121212`.

## Chip
```html
<p style="font-size:28px;font-weight:700;background:#FFD500;border:3px solid #121212;padding:6px 22px">&#8235;افهم&#8236;</p>
```
Mono chips (recap map): `MONO;font-size:28px;font-weight:700;border:4px solid #121212;box-shadow:6px 6px 0px #121212;padding:14px 24px`, fills rotate yellow / cream / orange.

## Step tile (process flow)
```html
<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:12px;background:#FFD500;border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:26px 16px">
  <x-icon name="Book" style="color:#121212;width:72px;height:72px"></x-icon>
  <p style="MONO;font-size:34px;font-weight:700">LEARN</p>
  <p style="font-size:26px;font-weight:600;text-align:center">&#8235;شوف الفكرة كفيتشر&#8236;</p>
</div>
<x-shape kind="arrow-right" style="background:#121212;width:56px;height:28px"></x-shape>
```
The “ship” step is orange.

## Equation chips
`[logo + Next.js]` yellow · `=` · `[logo + React]` on `#20232A` with orange shadow · `+` · `[logo + Node.js]` cream. Mono 56, logo 72.

## Icon row (inside a card)
```html
<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:18px;border-bottom:2px solid #C9C2B0;padding:14px 0px">
  <x-icon name="Search" style="color:#121212;width:44px;height:44px"></x-icon>
  <p style="flex:1;font-size:30px;font-weight:600;text-align:right">&#8235;يدوّر ويفلتر على الوظايف&#8236;</p>
</div>
```

## Dark statement box
```html
<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:32px;background:#121212;border:4px solid #121212;box-shadow:12px 12px 0px #FF4B1F;padding:30px 48px">
  <p style="font-size:32px;font-weight:700;background:#FFD500;padding:6px 22px">&#8235;مش متأكد؟&#8236;</p>
  <p style="font-size:48px;font-weight:700;color:#F4F0E6;text-align:right">&#8235;خليك على Next.js لحد ما يثبت العكس&#8236;</p>
</div>
```

## Learning-outcome box (dark dividers)
```html
<div style="width:920px;display:flex;flex-direction:column;gap:8px;background:#F4F0E6;border:4px solid #F4F0E6;box-shadow:12px 12px 0px #FF4B1F;padding:26px 36px">
  <p style="MONO;font-size:24px;font-weight:700;letter-spacing:2px;color:#C73A14;text-align:right">LEARNING OUTCOME</p>
  <p style="font-size:30px;font-weight:700;line-height:1.45;color:#121212;text-align:right">&#8235;…&#8236;</p>
</div>
```

## Next-day strip (recap)
`[✓ yellow square | DAY 0 + Arabic]` → big orange `x-shape arrow-right` (200×96, 4px ink border) → `[DAY 1 + Arabic]` yellow box, ink shadows.

## Domains
Mono 26 bold boxes with 6px ink shadow: staging = cream, production = yellow.
