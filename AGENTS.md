# Instructions for AI agents (ChatGPT Codex etc.) working on this site

Site: https://www.siddharthkhobragade.com, static HTML on GitHub Pages (branch `main`, pushes go live in ~2 min).
Owner: Siddharth Khobragade, Mind Coach, clinical hypnotherapist and NLP trainer (24 years), author.

## How a blog post is made
1. Copy an existing post page as the template, e.g. `how-to-study-smart-not-long.html`. Keep the whole <head>, nav, footer, scripts, CSS and the WhatsApp button (site-nav.js); only change the content.
2. File name: short lowercase slug, e.g. `exam-stress-tips-for-parents.html`.
3. In <head>, update: <title>, meta description, og:title/og:description/twitter tags, canonical/og:url, keywords meta, og:image, and the two JSON-LD blocks (BlogPosting + FAQPage).
4. In <main>: eyebrow (section name linking to blog.html#cat-KEY), h2 title, date, read time, lede, body (<p>, <h3>, <ul>), photos as `<figure class="x-subfig"><img ...><figcaption class="x-credit">Photo: ...</figcaption></figure>`, the "Go deeper" book box (`.x-bookbox`), FAQ (`.x-faq` details), Sources list, free-session CTA, prev/next links.
5. Add a card to `blog.html` inside `<div class="x-explore" id="x-posts">` at the TOP, with `data-cat` set to the right category keys (see below). Copy an existing card's markup.
6. Add the URL to `sitemap.xml`.

## Category keys (blog.html filter, data-cat)
ai, sports, news, entertainment, games, trends, money-online, finance, health, travel, food, education, study, manifestation, jobs, prompts (Free AI Prompts).
Health sub-keys: stress, nervous, sleep, students, parents, subconscious, hypnosis, mind-science.
Use several keys separated by spaces, e.g. `data-cat="education study students"`.
When a section gets its first post, change that tile's `<em>Coming soon</em>` in blog.html to the post count.

## Writing rules
- HUMAN VOICE (Siddharth's rule, every post from every AI): before publishing, edit the wording so it reads like a real person talking to a friend. Warm, plain, simple English; short and varied sentences; contractions; small personal touches. Remove AI habits: no 'delve', 'unlock', 'game-changer', 'in today's fast-paced world', 'In conclusion', long em-dash chains, or rule-of-three lists everywhere. If Human Prose Editor / Human Writing tools are available, run the draft through them. Do NOT add deliberate spelling or grammar mistakes. Never change facts, numbers, dates, links, image URLs, credits, headings or PROMPT: lines.
- SAVE DRAFTS: save every collected draft (humanized text) as a Google Doc in the Drive folder 'Blog Drafts' before publishing.
- Simple, warm, human English. Short sentences. Open with a story or real example. No academic tone.
- 900–1200 words, FAQ of 3–5 questions, 2–4 real source links. Never invent facts, numbers, dates or quotes.
- If a story is made up, add at the end: `<p class="x-note"><em>Note: the story in this post is a composite of common experiences. Names and details are changed.</em></p>`. Never present an invented person as a real client.
- Health posts: no medical claims; tell readers to see a doctor for serious problems.
- Finance posts: add "This is education, not financial advice."
- Jobs posts: only openings confirmed on the OFFICIAL website, with the official link, and "Last updated: <date>" at the top.
- Never mention the owner's day job or employer.
- Images: only Pexels / Unsplash / Pixabay / Wikimedia (free licences) hotlinked, with photographer credit. Pexels URLs: add `?auto=compress&cs=tinysrgb&w=1280`. No movie posters, film stills, logos or news-agency photos.

## Book links (use in the "Go deeper" box where they fit)
- Study / memory: https://superprofile.bio/vp/smart-study-series-·-set-of-3-books--study--memory--mind-maps-
- Std 10 mind maps: https://superprofile.bio/vp/ssc-mind-maps-·-std-10-·-complete-set-of-6-books--all-subjects-
- Anxiety / stress / sleep: https://superprofile.bio/vp/the-nervous-system-reset---30-day-self-hypnosis-workbook
- Habits / subconscious / hypnosis: https://superprofile.bio/vp/21-days-to-reprogram-your-mind---hypnotherapy---nlp-ebook
- Manifestation: https://superprofile.bio/vp/the-manifestation-code---21-day-hypnotherapy---nlp-ebook
- Survival brain / fight-flight: https://superprofile.bio/vp/older-than-language---your-survival-brain-explained--ebook-
No Kindle links. Amazon paperback links are fine.

## Do not
- Do not change site design, nav, index.html, books.html or legal pages unless asked.
- Do not delete existing posts. Do not add phone numbers (the WhatsApp button already handles contact).
- Open a pull request; the owner reviews and merges.
