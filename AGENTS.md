# Instructions for AI agents (ChatGPT Codex etc.) working on this site

Site: https://www.siddharthkhobragade.com, static HTML on GitHub Pages (branch `main`, pushes go live in ~2 min).
Owner: Siddharth Khobragade, Mind Coach, hypnotherapist and NLP trainer (24 years), author.

## IMPORTANT — new design since 29 Nov 2026 (read first)
The live site uses a NerdWallet-style design built by a script. The live `blog.html`, `index.html` and every post page in the root are GENERATED — never edit them by hand, and never look for `id="x-posts"` in the root `blog.html` (it no longer exists).
- Source of truth: `_src/blog.html` (the list of post cards, old format) and `_src/<slug>.html` (each post, old format).
- Design templates: `_design/` (site.css, index.html, blog.html, post-template.html).
- Build: `python3 tools/build_site.py . .` — regenerates the root `blog.html`, `index.html`, all posts and `site.css`. Always run it after any change in `_src/`, then commit everything.
- Deleting a post (e.g. world-news-brief older than 7 days): delete `_src/<slug>.html`, its card in `_src/blog.html`, the root `<slug>.html` and its sitemap entry, then rebuild.
- Other root pages (who-i-help, how-i-help, books, music, contact, free-session, privacy, jobs pages not in `_src`, etc.) are still hand-edited as before.

## Blog editorial playbook (mandatory)

Read `docs/BLOG_PLAYBOOK.md` together with this file before writing, editing, reviewing or publishing any blog post. The playbook is the detailed cumulative editorial, photography, SEO, research, safety, draft-saving, build and live-verification standard; this file remains the operational site guide. Neither document overrides or weakens the other.

**Mandatory section photography rule:** every major article subtitle/section heading must have its own unique, sharp, relevant, credited photograph immediately below that heading. Do not reuse one image for multiple major sections or omit a section image. Verify the actual image, source page, licence, photographer credit and live loading. For Wikimedia Commons, open the actual Commons file page and verify the file and licence before using it. The article hero image does not replace these section images.

## How a blog post is made
1. Work inside `_src/`. Copy an existing post there as the template, e.g. `_src/how-to-study-smart-not-long.html`, and change only the content (old format is fine — the build script converts it).
2. File name: short lowercase slug, e.g. `exam-stress-tips-for-parents.html`.
3. In <head>, update: <title>, meta description, og:image (real Pexels photo), canonical, and the JSON-LD blocks (BlogPosting with datePublished + FAQPage).
4. Body inside `<div class="x-article__body">`: section headings as `<h3 class="x-sec">` (they become H2 + table of contents), sub-headings `<h3>`, `<p>`, `<ul>`, photos as `<figure class="x-subfig"><img ...><figcaption class="x-credit">Photo: ...</figcaption></figure>`, optional "Go deeper" book box (`.x-bookbox`), then `<h3>Questions people ask</h3><div class="x-faq">…details…</div>`, then `<h3>Sources</h3><ul class="x-sources">…</ul>`.
5. Add a card to `_src/blog.html` inside `<div class="x-explore" id="x-posts">` at the TOP (copy an existing card: data-cat keys, Pexels img, kicker, h3 title, one-line summary, href).
6. Add the URL to `sitemap.xml`, run `python3 tools/build_site.py . .`, commit and push.
Hubs on the new blog (from data-cat): Mind & Calm (health, manifestation, mind-science, hypnosis, sleep, stress), Students & Study (education, study, students), Money & Career (finance, money-online, jobs), AI & Free Prompts (ai, prompts), Life & Leisure (entertainment, food, games, sports, travel, trends), News Briefs (news).

## Category keys (blog.html filter, data-cat)
ai, sports, news, entertainment, games, trends, money-online, finance, health, travel, food, education, study, manifestation, jobs, prompts (Free AI Prompts).
Health sub-keys: stress, nervous, sleep, students, parents, subconscious, hypnosis, mind-science.
Use several keys separated by spaces, e.g. `data-cat="education study students"`.


## Amazon Associates
Tracking tag: `siddharthkhob-21` (account: Sangha Global Dynamics). The build script adds a "Helpful picks on Amazon" box with tagged search links to every post automatically. Any manual Amazon link must end with `tag=siddharthkhob-21` and use rel="nofollow sponsored". Text links only, a few per post (AdSense-safe).

## Writing rules
- HUMAN VOICE (Siddharth's rule, every post from every AI): before publishing, edit the wording so it reads like a real person talking to a friend. Warm, plain, simple English; short and varied sentences; contractions; small personal touches. Remove AI habits: no 'delve', 'unlock', 'game-changer', 'in today's fast-paced world', 'In conclusion', long em-dash chains, or rule-of-three lists everywhere. If Human Prose Editor / Human Writing tools are available, run the draft through them. Do NOT add deliberate spelling or grammar mistakes. Never change facts, numbers, dates, links, image URLs, credits, headings or PROMPT: lines.
- SAVE DRAFTS: if a Google Drive connector is available, also save each final draft as a Google Doc in the Drive folder 'Blog Drafts'. If Drive is not available, publish anyway and say in the run summary that the Drive copy was skipped.
- Simple, warm, human English. Short sentences. Open with a story or real example. No academic tone.
- 1,200–1,800 words, FAQ of 3–5 questions, at least 5 trusted source links (owner's rule, 4 Dec 2026). Never invent facts, numbers, dates or quotes.
- If a story is made up, add at the end: `<p class="x-note"><em>Note: the story in this post is a composite of common experiences. Names and details are changed.</em></p>`. Never present an invented person as a real client.
- Health posts: no medical claims; tell readers to see a doctor for serious problems.
- Finance posts: add "This is education, not financial advice."
- Jobs posts: only openings confirmed on the OFFICIAL website, with the official link, and "Last updated: <date>" at the top.
- Never mention the owner's day job or employer.
- Images: only Pexels / Unsplash / Pixabay / Wikimedia (free licences) hotlinked, with photographer credit. Pexels URLs: add `?auto=compress&cs=tinysrgb&w=1280`. No movie posters, film stills, logos or news-agency photos.

## WhatsApp number (owner's rule, 6 Dec 2026, confirmed)
- The ONLY WhatsApp number for the site is 91 9152335588 (wa.me/919152335588). It works. Never change it to 9371335588 or any other number unless the owner asks in chat. Booking buttons go to book.html.

## YouTube (owner's rule, every daily run)
- Channel: https://www.youtube.com/channel/UCk6VOlOoOu8FLUIPvDp2cVA
- Every day, check the channel (its Videos and Shorts tabs, or https://www.youtube.com/feeds/videos.xml?channel_id=UCk6VOlOoOu8FLUIPvDp2cVA) for videos not yet in `_src/videos.json`. Add each new one at the TOP of the "videos" list as ["VIDEO_ID", "exact title", "long" or "short"], then rebuild. The build puts them on videos.html, the homepage and a "Watch on my YouTube channel" box in every post automatically.
- Inside a new post, where one of the channel's videos truly fits the topic, also add one natural in-text link to it (https://www.youtube.com/watch?v=VIDEO_ID, target="_blank" rel="noopener"). Never invent video IDs.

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
- Owner's decision (4 Dec 2026, in chat: "I will not do it... do it by yourself"): the owner does not review pull requests. Daily publishing tasks (posts, news briefs, jobs refresh) commit and push directly to main. Claude audits the live site afterwards.
