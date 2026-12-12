# mather.host style guide

How the site's pages are built, so that a new page looks like the others, and works in the two kinds of browser the
site is written for:

- **Current browsers** (Chrome, Edge, Firefox, Safari), light and dark, phone to desktop.
- **The Colour Maximite 2's web browser** (`browser.app`, NetSurf, in the CMM2 firmware's `apps/browser`). The site is
  where CMM2 owners will see the browser first, so every page has to look right in it too. It is always light, its
  screen is usually 1024x600, and it runs no JavaScript.

The site is plain HTML and CSS served by GitHub Pages from `main`: no build step, no framework. A push to `main` is live
within a minute, so work on a branch and check both browsers (see [Checking a page](#checking-a-page)) before merging.

## Files

| Path | What it is |
|---|---|
| `index.html`, `<section>/index.html` | One folder per page, so that its URL ends in `/`. |
| `assets/css/site.css` | Every page's styles: tokens, header, hero, cards, footer. |
| `assets/css/article.css` | Long-form pages: tables, contents lists, findings, code listings, picture panels. Load it after `site.css`. |
| `assets/js/site.js` | Live GitHub figures (stars, the recently updated list). A page must work without it. |
| `assets/img/` | Pictures, the favicon, `traces.svg` and `hero-cmm2.svg` (the hero's background for the CMM2). |
| `pico-computer-3/book/` | The book's web edition, made by pandoc in UKTailwind/micropython (branch `pico-computer-3`, `make web` in the book's folder) and copied here unchanged. Change it there, not here. |
| `tools/compare_pages.py` | The before-and-after check in Edge (see below). |

## A page's skeleton

Copy an existing page of the same kind and change its words: a section page (`cmm2/index.html`), a long article
(`blog/pc3-or-cmm2-g3/index.html`) or a list (`blog/index.html`). Every page has:

1. **The head.** `<title>` is the page's name, an em dash, `mather.host`: `Colour Maximite 2 — mather.host`. Then a
   `<meta name="description">`, `theme-color` `#1f7a5c`, the favicon, `site.css` (and `article.css` for a long page),
   and the `og:` tags.
2. **The skip link and the header**, as on every page. In the header's nav, the link to the page's section has
   `aria-current="page"`.
3. **The hero.** `<section class="hero compact">` on every page but the home page (which has `hero` and the terminal):
   ```html
   <section class="hero compact">
     <div class="wrap">
       <p class="eyebrow">// cd /blog/pc3-or-cmm2-g3</p>
       <h1>Pico Computer&nbsp;3 or Colour Maximite&nbsp;2&nbsp;G3?</h1>
       <p class="lede">One or two sentences on what the page is for.</p>
       <p class="post-meta"><time datetime="2026-11-18">18 November 2026</time><span>PicoMite V7.00.00</span></p>
     </div>
   </section>
   ```
   The eyebrow is the page's path as a shell command (`// cd /path`). `post-meta` is for dated articles only.
4. **Sections.** `<section class="section" id="…">` with a `<div class="wrap">` in it. Give each an `id`, so that a
   contents list can link to it. A section with a heading and a "more" link uses `section-head`.
5. **The footer**, as on every page, then `<script src="/assets/js/site.js" defer></script>`.

## Design tokens

Everything takes its colours, fonts and sizes from the custom properties at the top of `site.css`, never from literal
values in a component (the exceptions are the CMM2's solid colours, below). The dark theme redefines the same names
inside `@media (prefers-color-scheme: dark)`.

| Token | Light | Use |
|---|---|---|
| `--bg` | `#f5f4ef` | The page. |
| `--bg-raised` | `#ffffff` | Cards, tables, lists in boxes. |
| `--bg-sunk` | `#ebe9e1` | Inline code, table heads, picture backgrounds. |
| `--fg` | `#1b1c1a` | Text and headings. |
| `--fg-muted` | `#5d5f58` | Ledes, descriptions, nav links. |
| `--fg-faint` | `#8a8c84` | Dates, credits, the footer. |
| `--line` | `#d9d7cd` | Every border and rule. |
| `--accent`, `--accent-strong`, `--accent-soft` | `#1f7a5c`, `#145c44`, `#dcefe6` | Solder-mask green: links, the main button, green tags. |
| `--copper`, `--copper-soft` | `#b8732e`, `#f4e4d2` | Copper trace: eyebrows, small labels, notes, tags. |
| `--code-bg`, `--code-fg` | `#10231c`, `#b8f0c8` | The terminal and code listings (dark in both themes). |
| `--radius` | `12px` | Cards and boxes (buttons 10px, tags fully round). |
| `--maxw` | `72rem` | The width of `.wrap`. |
| `--font-sans`, `--font-mono` | system UI fonts | Text; and the brand, eyebrows, labels, dates and code. |

Type: the body is `1.0625rem` at line height 1.6. Hero headings and section headings use `clamp()` so that they scale
with the window. Small labels (`h4` in cards, `dt` in specs, table heads) are mono, uppercase, `0.72` to `0.78rem`,
in copper or muted text.

Spacing: sections are `56px` apart with a rule between them. Cards have `22px` padding. Grids have `16px` gaps
(`20px` for projects, `12px` for the gallery). The header and hero sit on `--bg`; the hero has the glow and the traces.

## Components

Use these rather than new ones. Each is in `site.css` unless marked (article).

| Class | What it is | Used on |
|---|---|---|
| `btn`, `btn primary` | Buttons in the hero (`hero-actions`). One primary per page. | Home, CMM2 |
| `terminal` | A dark MMBasic prompt with a title bar (`bar`, three `i`) and a `pre`. | Home, CMM2 |
| `topics` > `a.topic` | Link cards: `icon`, `h3`, `p`, `go` (`cd /path →`). | Home |
| `cards` > `card` | Cards that are not links. `cards four`: 1, 2 or 4 a row. `cards two`: a full-width `span` card over two halves; `cols` for two lists side by side in a card. | CMM2 |
| `projects` > `project` | Project cards: `shot` (a picture), `body`, `h3`, `p`, `tags`, `links`, `meta`. `project feature`: picture beside text. `projects wide`: one a row. | Projects, PicoMite, PCB, AI |
| `tags` | Small labels; `li.green` for the main one. | Blog, projects |
| `gallery` | Pictures with captions, in a grid. | CMM2 |
| `split` | Two columns, text and a picture or spec. | Most section pages |
| `spec` | A `dl` of names (`dt`, with `<b>`) and values (`dd`). | CMM2, G3, Wi-Fi, PC3 |
| `doclist` | Links with a line of description (`span`), in two columns. | AI, PicoMite, CMM2 |
| `photo` | A `figure` with a picture and a caption. | Articles |
| `note` | A copper callout. `strong` inside is copper. | Articles |
| `stats` > `stat` | Big mono figures with a label. | CMM2, PicoMite |
| `about`, `facts` | The home page's about block. | Home |
| `activity` | The recently updated list (filled again by `site.js`). | Home |
| `posts` > `post` | Blog list entries: `time`, then `h2`, `p`, `tags`. | Blog |
| `article` (article) | A long page's column, `54rem` wide. | Articles |
| `toc` (article) | A numbered contents list in two columns. | Articles |
| `table-wrap` > `table.data` (article) | A table in a scrolling box; `num`, `hl`, `wrap-first`, and a `table-note` after it. | Articles |
| `findings` (article) | Short boxed conclusions, two a row. | Articles |
| `listing` (article) | Code with a file-name bar and Copy and Download (`figcaption`: `file`, `copy`, `dl`). | Articles |
| `panels` (article) | Small `photo` figures in a grid, with a `panels-note`. | Articles |

## Writing

- British English, plain and specific. Say what a thing does and give the figure: `480&nbsp;MHz`, `32&nbsp;MB`,
  `1024x600`.
- Keep product names whole with a no-break space: `Colour Maximite&nbsp;2`, `Pico Computer&nbsp;3`,
  `CMM2&nbsp;G3`.
- Headings in sentence case. Dates in articles as `18 November 2026`, in lists as `25 Nov 2026`, with
  `<time datetime="2026-11-25">`.
- Pictures: JPEG or PNG (SVG for drawings, GIF for an animation), with `width`, `height`, `alt` and `loading="lazy"`. Keep them under about
  1200 pixels wide: the CMM2 decodes them on the board, and while it scales a big JPEG down as it decodes it, a big PNG
  is decoded whole (the book's 2800x3960 cover came up as an empty box). Photographs as JPEG.

## Working in the CMM2's browser

NetSurf on the CMM2 (as of browser.app from 28 Nov 2026) draws:

- CSS custom properties, but only the values set on `:root`, `html`, `body` or `*` (not those set for one component);
- `calc()`, and `clamp()`, `min()` and `max()` made of pixels, `rem` and viewport units;
- flexbox with `gap`, `justify-content`, wrapping and `flex-grow`; floats; tables; media queries on width;
- JPEG (progressive too), PNG, GIF (animated too: it plays them, as the PC's browsers do) and SVG pictures; DejaVu
  fonts (sans, serif, mono), normal and bold, sans italic.

It does **not** draw:

- grid, CSS columns, `@supports` (it skips the whole block), `:has()`;
- text added by CSS (`::before` and `::after` with `content`), so no content may come from CSS;
- SVG written into the page (`<svg>` inline), so icons in the HTML are not seen;
- see-through colours (`rgb(… / 0.1)`, `transparent` in mixes), `color-mix()`, gradients, shadows, rounded corners,
  `opacity`, transforms, transitions, `aspect-ratio` and `object-fit`, `position: sticky`, `backdrop-filter`,
  `letter-spacing`, serif italic;
- JavaScript.

The rules that follow from that, each already used in `site.css`:

1. **Tokens on `:root` only.** A component that needs its own colour uses a token, and never sets a custom property
   of its own: the CMM2 sees only `:root`'s.
2. **Grid goes inside `@supports (display: grid)`.** Before it, give the same component a block or flex layout that
   the CMM2 can draw, then the grid in the `@supports` block, which resets anything the fallback set (`width: auto`):
   ```css
   .topics { display: flex; flex-wrap: wrap; gap: 16px; }
   .topics > * { width: 100%; }
   @media (min-width: 640px) { .topics > * { width: calc((100% - 17px) / 2); } }
   @media (min-width: 960px) { .topics > * { width: calc((100% - 33px) / 3); } }
   @supports (display: grid) {
     .topics { display: grid; grid-template-columns: repeat(auto-fill, minmax(16.5rem, 1fr)); }
     .topics > * { width: auto; }
   }
   ```
   Make each width a pixel short of the exact share (`- 17px` for one 16px gap), or rounding can push the last item
   onto the next row. Give two-column rows explicit widths (`calc(60% - 29px)`), not flex ratios. Pick the media
   queries so that the rows break where `auto-fill` breaks them. CSS columns (`doclist`, `toc`) work the same way: a
   flex row of halves first, `columns` in the `@supports` block.
3. **Solid colours first.** A see-through colour gets a solid colour worked out against what is behind it in the light
   theme, and the see-through one inside `@supports (color: rgb(0 0 0 / 0.5))`. The CMM2 would draw it opaque.
4. **A plain value before a newer one** where the newer one is a separate line that the CMM2 cannot read:
   `background: var(--bg);` before `background: color-mix(…);`, a solid border before a `color-mix()` border, a
   picture before a gradient. (The hero's glow and traces are drawn into `assets/img/hero-cmm2.svg` for this.)
5. **No content from CSS.** Separators drawn by `::before` (the dots in `post-meta`) get a spacing fallback;
   anything a reader needs is in the HTML.
6. **Icons are decoration.** An icon tile whose `<svg>` the CMM2 cannot draw is hidden there (`display: none`), and
   shown inside `@supports (display: grid)`.
7. **Big headings are a size smaller on the CMM2.** DejaVu Sans is about a fifth wider than the system fonts: the hero
   headings have a smaller `font-size` first and their real one inside `@supports`, so that they break where they do
   elsewhere.
8. **Nothing depends on JavaScript.** A list `site.js` fills in has its content in the HTML already.

The other browsers read every line, so none of this changes how the site looks in them; `tools/compare_pages.py`
checks that.

## Checking a page

Before a branch is merged:

1. **Nothing moved in current browsers.** Serve `main` and the branch side by side and compare them in Edge, every page
   at 390, 1024 and 1440 pixels wide, light and dark:
   ```
   git worktree add ../mather.host-main main
   python -m http.server 8091 --directory ../mather.host-main    (in one window)
   python -m http.server 8090                                     (in another, in this folder)
   python tools/compare_pages.py http://localhost:8091/ before
   python tools/compare_pages.py http://localhost:8090/ after --compare before
   ```
   Every picture should be the same, pixel for pixel, except on pages you meant to change. Pictures still loading can
   differ by a few pixels; take those again before believing them.
2. **It looks right on the CMM2.** On the board, at 1024x600 (`MODE 18,16` on a G3): `RUN "browser.app"` and the page's
   address (the PC's address and port for the branch). Page Down through the whole page. Check that the colours and
   fonts are there, that rows of cards are side by side, that nothing runs off the right edge, and that the headings
   break sensibly.
