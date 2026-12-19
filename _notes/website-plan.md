# Website plan: tabs update

> **LIVE Dec 18, 2026 (commit 47efbd3).** Still to do: add the Building & making photo when Ethan sends it (no placeholder meanwhile); after Jan 4, 2027 drop "Starting" from the McGinnis line.
>
> **Update (Dec 18, late):** the Background tab was dropped to avoid repeating Home. Final tabs: **Home · Interests · Books**. Home keeps its Highlights list: Structural Designer at McGinnis & Associates (starting Jan 2027 · intern Summer 2026), B.S. Civil Engineering (Dec 2026), Office of a U.S. Senator (Spring & Fall 2026), Kimley-Horn (Summer 2025, Surface Water, Dallas), Kanakuk K-7 counselor (2026). Left off on purpose: capstone, Sigma Nu, 3D printing club. **Purpose of the site:** what people find when they look me up; shows I take myself seriously in a lighthearted way. Sections below about Background are kept for history.

Written Dec 18, 2026. This folder starts with an underscore, so GitHub Pages leaves it off ethanmcginnis.com.

**Deadline:** live before the LinkedIn graduation post. The link to ethanmcginnis.com goes in that post's first comment, so the site has to be finished before the post goes up.

**Rule:** the vibe stays exactly the same. Keep the beach photo, the dark frosted panel, the fonts (Fraunces + Inter) and the light-blue accent. The only new piece is the tabs.

**Tab style (decided): angled tabs** (slanted sides, like classic browser tabs). The tabs sit on the top edge of the panel. The current tab is the same frosted color as the panel, so it looks like one piece of glass; the others are a bit more see-through. Short names so all four fit on a phone. Edges must line up exactly; check on a computer and a phone.

---

## The tabs

**Home · Background · Interests · Books**

Each tab is its own page, so any one of them can be linked directly:

| Tab | Address | What's on it |
|---|---|---|
| Home | ethanmcginnis.com | What's there now: headshot, name, tagline, About, Highlights, LinkedIn |
| Background | ethanmcginnis.com/background | A log of where I've been and what I'm doing, **not** a résumé (not job hunting). **No résumé PDF.** See below. |
| Interests | ethanmcginnis.com/interests | One card per interest: title, 1–2 sentences, optional photo |
| Books | ethanmcginnis.com/books | Every book I've read: a list with a small cover on each row. See below. |

## Background (decided)

Two parts, one or two lines per entry:

- **Now:** Structural Designer at McGinnis & Associates (from January 2027). Add PE progress later.
- **Mizzou (2022–2026):**
  - B.S. Civil Engineering, University of Missouri (December 2026)
  - Sigma Nu, Risk Reduction Chairman
  - Intern, Kimley-Horn, Surface Water team, Dallas TX (Summer 2025)
  - Intern, Office of a U.S. Senator (Spring & Fall 2026)
  - Structural Engineering Intern, McGinnis & Associates, the family firm (Summer 2026)
  - Counselor, Kanakuk K-7 (2026)
  - Senior capstone
  - (No 3D printing club: keep it uncluttered.)

## Books tab (decided)

- A list styled like Highlights: a small cover thumbnail on each row, all cropped to the same size, with title and author next to it.
- Grouped by the year I read it, newest first.
- Covers from Open Library's free cover database.
- **Where the list lives:** one running log of every book in the Jarvis vault: `S:\vault\human\books.md` (private, never trimmed). Columns: Title, Author, Finished, Status (reading / finished / put down), Show on site (yes / no), Notes (private).
- **Only rows with Show on site = yes go on the website.** When the site is updated, Claude copies just the title, author and year of those rows into the site's `books.json`. Notes and "no" rows never leave the vault.
- Starter shelf: Deep Work, The Ruthless Elimination of Hurry, Middlemarch.
- No big cover grid.

## Interests cards (decided)

1. **Building & woodworking**: things I make with my hands, like the partner desk, the CNC router build and 3D printing. Gets photos.
2. **Local government**: following city councils, agendas and zoning. Say **"Greater St. Louis"** or "regional." Don't name Kirkwood on this card.
3. **Real estate & development**
4. **Piano**

Home automation folded into Building & making. Minimal is the goal: four short cards, one photo. (Sports card dropped.)

---

## Step 1: Ethan gathers these

- [ ] **Photos for Interests.** At least one good photo for Building & woodworking (the desk or a finished piece). Photos for the other cards are optional. A card looks fine without one.
- [x] **Book list (starter shelf):** 3 books in `S:\vault\human\books.md`. Add more any time; finish years are optional.
- [ ] **Answer the open questions below.**

## Step 2: Open questions

- [x] **Bookshelf layout:** small covers in a list, grouped by year.
- [ ] **Bookshelf extras?** Add a one-line takeaway per book, or keep it to cover, title and author. (No ratings.)
- [x] **Résumé PDF?** No. Not looking for a job.
- [x] **Tab name:** Background.
- [x] **Kimley-Horn:** intern, Surface Water team, Dallas TX.
- [x] **Kimley-Horn dates:** Summer 2025.
- [x] **Sigma Nu:** Risk Reduction Chairman.
- [x] **Kanakuk K-7 counselor:** 2026.
- [x] **Firm name on the site:** McGinnis & Associates.
- [x] **3D printing club:** no.
- [x] **Years at Mizzou:** 2022 to Dec 2026.
- [ ] **The 1–2 sentences for each Interests card.** Claude drafts them and Ethan edits, or Ethan writes them himself.

## Step 3: Claude builds (one preview, nothing live yet)

- [ ] Move the shared styles into one `style.css` so all four pages match exactly.
- [ ] Add the tab bar to the top of the panel, highlighting the current page. It must work on a phone.
- [ ] Build `background.html`, `interests.html` and `books.html`.
- [ ] Make `books.json` from the "yes" rows of `S:\vault\human\books.md`; `books.html` reads it.
- [ ] Shrink and save photos into an `images/` folder so pages load fast.
- [ ] Show Ethan a preview of every page, on a computer and a phone.

## Step 4: Graduation updates (do these in the same pass)

- [ ] Tagline: change "Civil Engineering Student" (e.g., to "Structural Designer" or "Civil Engineer"). Ethan picks the wording.
- [ ] Highlights: change "Expected December 2026" to "December 2026".
- [ ] About: update "I'm a civil engineering student…" to after graduation, mentioning the new role at McGinnis & Associates starting January 2027 (if Ethan wants it named).
- [ ] Page description in the `<head>`: update "student" there too.

## Step 5: Launch

- [ ] Ethan says **"publish it."**
- [ ] Claude pushes, waits about a minute, and checks every tab on the live site.
- [ ] Ethan posts the graduation photos on LinkedIn, then comments with the link: "More about me and what I'm working on: ethanmcginnis.com"

## Later (not needed for launch)

- Each Interests card can grow into its own page (e.g., a desk build log with photos).
- An "Updates" section, so new posts go on the site instead of LinkedIn.

## How the pages are made

`_tools/build_pages.py` writes index.html, interests.html and books.html from one shared frame (tabs, footer). Edit text there, then run `python3 _tools/build_pages.py .` from the repo root. It also version-stamps style.css and books.js so browsers load updates. Folders starting with `_` are not published on the site.
