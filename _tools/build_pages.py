"""Writes the four pages of ethanmcginnis.com from one shared frame."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
import hashlib
ver = lambda f: hashlib.sha1((root/f).read_bytes()).hexdigest()[:8]

TABS = [("index.html", "Home"), ("interests.html", "Interests"), ("books.html", "Books")]

def page(file, title, desc, body, scripts=""):
    tabs = "\n".join(
        f'      <a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{name}</a>'
        for f, name in TABS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css?v={ver("style.css")}">
</head>
<body>
  <div class="sheet">
    <nav class="tabs" aria-label="Pages">
{tabs}
    </nav>
    <main>
{body}
      <footer>&copy; 2026 Ethan McGinnis &middot; Kirkwood, Missouri</footer>
    </main>
  </div>
{scripts}</body>
</html>
"""

LINKEDIN = '''      <div class="links">
        <a href="https://www.linkedin.com/in/ethandmcg" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>
          LinkedIn
        </a>
      </div>
'''

def items(rows):
    out = []
    for strong, span in rows:
        out.append(f"          <li>\n            <strong>{strong}</strong>\n            <span>{span}</span>\n          </li>")
    return "\n".join(out)

home = f'''      <img class="headshot" src="headshot.jpg" alt="Photo of Ethan McGinnis" width="140" height="140">
      <h1>Ethan McGinnis</h1>
      <p class="tagline">Christian &middot; Civil Engineer</p>

      <section>
        <h2>About</h2>
        <p>I grew up in Kirkwood, Missouri, and studied civil engineering at the University of Missouri. I'm interested in structural engineering and in how good design and building make a community better.</p>
      </section>

      <section>
        <h2>Highlights</h2>
        <ul>
{items([
    ("Structural Designer, McGinnis &amp; Associates", "Starting January 2027 &middot; Intern, Summer 2026"),
    ("B.S. Civil Engineering, University of Missouri", "December 2026"),
    ("Intern, Office of a U.S. Senator", "Spring &amp; Fall 2026"),
    ("Intern, Kimley-Horn", "Summer 2025 &middot; Surface Water team, Dallas, Texas"),
    ("Counselor, Kanakuk K-7", "2026"),
])}
        </ul>
      </section>

{LINKEDIN}'''

background = f'''      <h1 class="page">Background</h1>
      <p class="lede">Where I've been and what I'm doing now.</p>

      <section>
        <h2>Now</h2>
        <ul>
{items([
    ("Structural Designer, McGinnis &amp; Associates", "Starting January 2027"),
])}
        </ul>
      </section>

      <section>
        <h2>Mizzou &middot; 2022&ndash;2026</h2>
        <ul>
{items([
    ("B.S. Civil Engineering, University of Missouri", "December 2026"),
    ("Intern, Office of a U.S. Senator", "Spring &amp; Fall 2026"),
    ("Structural Engineering Intern, McGinnis &amp; Associates", "Summer 2026 &middot; The family firm: mezzanines, sheds, and access floors"),
    ("Counselor, Kanakuk K-7", "2026"),
    ("Intern, Kimley-Horn", "Summer 2025 &middot; Surface Water team, Dallas, Texas"),
    ("Sigma Nu", "Risk Reduction Chairman"),
    ("Senior Capstone", "Structural design, including wind load calculations"),
])}
        </ul>
      </section>
'''

CARDS = [
    ("Building &amp; making", "Woodworking, 3D printing, and wiring up my own smart home. Right now: a desk for my office.", False),
    ("Local government", "I follow city councils and zoning across Greater St. Louis. Those decisions shape the places we live.", False),
    ("Real estate &amp; development", "How land, buildings, and neighborhoods change, and what makes a project worth doing.", False),
    ("Music", "I was raised a violist, I am currently looking for a new piano instructor.", False),
]
cards = "\n".join(
    f'''        <div class="card">
{'          <div class="photo">Photo coming soon</div>' + chr(10) if photo else ''}          <h3>{t}</h3>
          <p>{d}</p>
        </div>''' for t, d, photo in CARDS)
interests = f'''      <h1 class="page">Interests</h1>
      <p class="lede">What I spend my time on outside of work.</p>

      <div class="cards">
{cards}
      </div>
'''

books = '''      <h1 class="page">Books</h1>
      <p class="lede">All Time Favorites</p>

      <div id="shelf"></div>
'''
BOOKS_SCRIPT = '''  <script src="books.js?v=BOOKSVER"></script>
  <script>
  {
    const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const books = window.BOOKS || [];
    const groups = {};
    for (const b of books) (groups[b.year || 'Earlier'] ||= []).push(b);
    const keys = Object.keys(groups).sort((a, b) => a === 'Earlier' ? 1 : b === 'Earlier' ? -1 : b - a);
    const showHeads = !(keys.length === 1 && keys[0] === 'Earlier');
    const row = b => `<li>${b.isbn
        ? `<img src="https://covers.openlibrary.org/b/isbn/${esc(b.isbn)}-M.jpg" alt="" loading="lazy" onerror="this.outerHTML='<span class=nocover></span>'">`
        : '<span class="nocover"></span>'}
      <div><strong>${esc(b.title)}</strong><span>${esc(b.author)}</span></div></li>`;
    document.getElementById('shelf').innerHTML = keys.map(k =>
      (showHeads ? `<h2>${esc(k)}</h2>` : '') + `<ul class="books">${groups[k].map(row).join('')}</ul>`).join('');
  }
  </script>
'''

D = "Ethan McGinnis, civil engineering graduate of the University of Missouri, from Kirkwood, Missouri."
(root/"index.html").write_text(page("index.html", "Ethan McGinnis", "Ethan McGinnis — Christian and civil engineer from Kirkwood, Missouri; University of Missouri graduate.", home))
(root/"interests.html").write_text(page("interests.html", "Interests · Ethan McGinnis", D, interests))
(root/"books.html").write_text(page("books.html", "Books · Ethan McGinnis", D, books, BOOKS_SCRIPT.replace("BOOKSVER", ver("books.js"))))
print("ok")
