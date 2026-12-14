# Mhizha brand guidelines

BRAND-001 · Official founder artwork · Placement and sizing proposals for design review

![Mhizha](branding/Mhizha-logo.svg)

## Original artwork

The first design is the founder-approved identity for all future UI/UX. Use the [original SVG](branding/Mhizha-logo.svg) for scalable placements and the [original PNG](branding/Mhizha-logo.png) for raster-only software or fallback. Preserve each intrinsic ratio and centre within its slot. The PNG is 1800 × 2040. Use the entire mark as a single image. The potter, vessel, lettering and underline travel together. Preserve the 879 × 996 viewBox, transparent areas, colours and orientation. Never crop, trace, stretch, rotate, mirror for RTL, animate the paths, outline, recolour, retouch or detach the lettering. Do not run source optimisation on masters. A replacement or derivative needs explicit founder approval.

The [asset register](branding/README.md) records provenance. Keep all product references pointed at that central directory through the eventual build's asset resolver. Screenshots are evidence only.

## Size, space and colour

Use a minimum proposed width of **96 CSS px** for the full lockup and **192 CSS px** for prominent placements. Maintain automatic height (width × 996 / 879). For print, start at 25 mm wide and proof the actual output before release. Reserve empty space on every edge of at least one eighth of the rendered width, measured outside the canvas. At 96 px this gives a 120 px minimum slot. Reflow before reducing the mark below the minimum.

| SVG ink | sRGB | Contrast against white |
|---|---|---:|
| Clay brown | #542709 | 12.57 to 1 |
| Ochre | #BB6112 | 4.35 to 1 |

Use white (#FFFFFF) behind the mark. On dark, photographic or tenant-coloured surfaces, put the complete white plate and clear space above the surface. Keep the original SVG transparent. Do not invert it. The inks describe the artwork only. Ochre on white falls below 4.5 to 1 for normal text. Use validated semantic tokens for interface text, focus, charts, phase and safety information. EVL-012's teal proposal does not recolour this identity.

## MhizhaLogo component contract

The [isolated specimen](branding/specimen.html) demonstrates the shared image pattern. Bind its source internally. Expose only size (compact or standard) and accessible context. Do not accept a tenant URL, theme fill or arbitrary artwork. Give the image its intrinsic width and height, size it responsively and use the same aspect ratio in print. Preserve the reserved space while loading.

- Standalone use has alternative text “Mhizha”. If the same name is immediately adjacent, use empty alt text.
- A home link has one accessible name, “Mhizha home”, with a visible keyboard focus indicator. Use an empty image alt when the link supplies the name. Localise the action and retain the name.
- A tenant logo occupies a separate slot with its own name. Show the active workspace in text. Switching tenants, clearing caches or failing to load a tenant asset must leave the Mhizha source and name unchanged. On narrow layouts move the institutional identifier to a separate row.

## Placement decisions for the future UI

| Surface | Required placement and behaviour |
|---|---|
| Landing | Standard mark in the identity area. Keep the page heading as real text. |
| Login and registration | Same mark above the form heading on both routes. Keep institution and sign-in provider separate. |
| Navigation and dashboards | Compact home link in the persistent shell. Use the expanded navigation panel if the bar cannot fit it. Keep tenant and role visible. |
| Mobile | Reflow at 320 px and 200% zoom. Preserve touch targets and keep the complete mark in the expanded header. |
| Loading | Static mark with a separate, accessible status message. Do not animate the logo or repeatedly announce it. |
| Certificates and reports | Keep Mhizha in the platform attribution block. Name the actual issuer separately. Check print and PDF clipping, reading order and colour. Branding implies no accreditation. |
| App icons and favicons | Reserve square canvases with proportional containment. Test 16, 32, 48, 192 and 512 px, including maskable safe areas. The full lockup is too detailed below the proposed minimum. Defer small icons until an approved variant or explicit size exception exists. |

## Release checks

DES-001.01–03 and DES-002.01–03 remain pending. Before deployment test both themes, image failure, keyboard focus, screen readers, real Android and iOS devices, zoom, tenant switching, printed output and icon masks. Record evidence and review. No interface or stage approval follows from the specimen.
