# Accessibility

MUST communicate all status through text as well as color. Critical detail must not depend on faint styling, red/green distinction, shape alone, blinking or animation. ASCII and monochrome output must convey the same outcomes. Support narrow terminals, wide paths and redirected logs without hiding information. Interactive panels must expose a logical keyboard order and a plain/status alternative for screen-reader use.

Hearth's specified text tokens target at least 4.5:1 contrast against both specified background and surface colors in each theme, calculated using the WCAG sRGB relative-luminance formula. This is a measured palette property, not a claim of complete WCAG conformance or comfort for every user. Terminal overrides, anti-aliasing and fonts affect actual appearance. Let users keep terminal colors or choose a light theme.

Decorative borders are not text and must not encode required information. Avoid dimming secondary text below readable contrast. Honor --plain and --progress=never. No required powerline/nerd font glyphs, emoji widths, mouse operation or audio alerts.
