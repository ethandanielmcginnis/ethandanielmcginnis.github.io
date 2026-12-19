# Website plan: tabs update

Written Dec 18, 2026. This folder starts with an underscore, so GitHub Pages leaves it off ethanmcginnis.com.

**Deadline:** live before the LinkedIn graduation post. The link to ethanmcginnis.com goes in that post's first comment, so the site has to be finished before the post goes up.

**Rule:** the vibe stays exactly the same. Keep the beach photo, the dark frosted panel, the fonts (Fraunces + Inter) and the light-blue accent. The only new piece is a slim row of tabs at the top of the panel.

---

## The tabs

**Home · Background · Interests · Bookshelf**

Each tab is its own page, so any one of them can be linked directly:

| Tab | Address | What's on it |
|---|---|---|
| Home | ethanmcginnis.com | What's there now: headshot, name, tagline, About, Highlights, LinkedIn |
| Background | ethanmcginnis.com/background | A log of where I've been and what I'm doing, **not** a résumé (not job hunting). **No résumé PDF.** See below. |
| Interests | ethanmcginnis.com/interests | One card per interest: title, 1–2 sentences, optional photo |
| Bookshelf | ethanmcginnis.com/books | Every book I've read: a list with a small cover on each row. See below. |

## Background (decided)

Two parts, one or two lines per entry:

- **Now:** Structural Designer at McGinnis & Associates (from January 2027). Add PE progress later.
- **Mizzou (2022–2026):** B.S. Civil Engineering; Sigma Nu (Risk Reduction); Kimley-Horn intern, Surface Water team, Dallas TX; Intern, Office of a U.S. Senator (Spring & Fall 2026); Structural Engineering Intern, McGinnis & Associates (Summer 2026); senior capstone; maybe the 3D printing club.

## Bookshelf (decided)

- A list styled like Highlights: a small cover thumbnail on each row, all cropped to the same size, with title and author next to it.
- Grouped by the year I read it, newest first.
- Covers from Open Library's free cover database.
- No big cover grid.

## Interests cards (decided)

1. **Building & woodworking**: things I make with my hands, like the partner desk, the CNC router build and 3D printing. Gets photos.
2. **Local government**: following city councils, agendas and zoning. Say **"Greater St. Louis"** or "regional." Don't name Kirkwood on this card.
3. **Real estate & development**
4. **Home automation (Jarvis)**
5. **Piano**

Five cards is about right. Don't go past six.

---

## Step 1: Ethan gathers these

- [ ] **Photos for Interests.** At least one good photo for Building & woodworking (the desk or a finished piece). Photos for the other cards are optional. A card looks fine without one.
- [ ] **Book list (starter shelf).** Don't do the whole list before launch. Type 5–10 books you remember, titles only. Claude finds authors, covers and years. Add more any time, one line each.
- [ ] **Answer the open questions below.**

## Step 2: Open questions

- [x] **Bookshelf layout:** small covers in a list, grouped by year.
- [ ] **Bookshelf extras?** Add a one-line takeaway per book, or keep it to cover, title and author. (No ratings.)
- [x] **Résumé PDF?** No. Not looking for a job.
- [x] **Tab name:** Background.
- [x] **Kimley-Horn:** intern, Surface Water team, Dallas TX.
- [ ] **Kimley-Horn dates:** which summer?
- [x] **Sigma Nu:** Risk Reduction (confirm exact title, e.g. Risk Reduction Chair).
- [ ] **3D printing club:** include or not? Any role?
- [x] **Years at Mizzou:** 2022 to Dec 2026.
- [ ] **The 1–2 sentences for each Interests card.** Claude drafts them and Ethan edits, or Ethan writes them himself.

## Step 3: Claude builds (one preview, nothing live yet)

- [ ] Move the shared styles into one `style.css` so all four pages match exactly.
- [ ] Add the tab bar to the top of the panel, highlighting the current page. It must work on a phone.
- [ ] Build `background.html`, `interests.html` and `books.html`.
- [ ] Store the book list in a simple file (`books.json` or similar) so adding a book later is a one-line change.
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
