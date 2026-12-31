# Blog Editorial & Publishing Playbook

**Owner:** Siddharth Khobragade  
**Site:** https://www.siddharthkhobragade.com  
**Source repository:** `siddharth09082518-hub/siddharthkhobragade.com`  
**Status:** Cumulative operating standard. This document supplements, and never weakens, `AGENTS.md`.

This is the detailed editorial, production, quality-control and publishing standard for every blog article, daily article batch, and World News Brief published on the site. Read it together with the root `AGENTS.md`, the source templates, build script and the latest explicit owner instructions in the conversation. If instructions conflict, preserve the stricter safety, accuracy, image, publishing or owner requirement; do not silently remove an existing requirement.

## 1. Owner's editorial purpose and voice

- Write for ordinary readers who want clear, practical, trustworthy help. Use simple, warm, natural English that sounds like Siddharth explaining something usefully to a reader, not a textbook or an AI.
- Prefer a relatable opening, a concrete situation, short and varied sentences, everyday examples, clear explanations and useful next steps. Use contractions where natural.
- Avoid inflated claims, generic motivational filler, repeated rhetorical patterns, formulaic three-item lists, excessive em dashes and stock AI phrases such as “delve”, “unlock”, “game-changer”, “in today's fast-paced world” and “In conclusion”.
- Do not invent a first-person experience, client story, testimonial, quotation or professional credential. Never imply a composite or illustrative story is a real client. Where a composite story is useful, include the exact disclosure required in `AGENTS.md`.
- Run the Human Prose Editor and Human Writing steps when those tools are available. Treat them as language editing, not fact-checking. Compare the edited version against the source draft and restore any changed fact, figure, date, URL, heading, image URL, image credit, safety qualification or required literal `PROMPT:` line. Never introduce deliberate spelling or grammar errors.
- The owner's professional experience may be stated only accurately and in context. Never mention his day job or employer.

## 2. Article length, structure and usefulness

- Standard evergreen article length: **1,200–1,800 words**, unless the owner explicitly sets a different length or the format is a short news brief.
- Each article must answer a clear reader question or need. Avoid padding to hit a word count.
- Use a clear H1 title, an informative opening, logically ordered H2/H3 sections, useful examples or steps, a concise conclusion/action point, a FAQ of **3–5 genuinely useful questions**, and a sources section.
- Use descriptive headings. Do not use headings as keyword dumps or repeat the same point under multiple headings.
- Add relevant internal links naturally. Use the approved book links in `AGENTS.md` only where they genuinely fit; do not force a sales box into an unrelated article.
- **Current daily publishing rule (owner decision, 17 Dec 2026; supersedes the 9 Dec six-stream daily plan):** publish at most **ONE new post per day**, and only on Mind & Calm topics. Before drafting/publishing, inspect existing `_src/` `datePublished` values and the current day's Git history; if a post has already been published that day, publish nothing else.
- Mind & Calm topics include stress, anxiety, overthinking, sleep, habits, subconscious patterns, hypnosis/NLP, mind science, manifestation and self-calm. A study or memory topic is permitted only when it has a clear mind/calm angle.
- Do not publish World News Briefs, jobs, money/finance, earn-online, generic AI tools, food, travel, movies, games, sports results or viral trends under the current owner instruction. Do not revive deleted/off-topic categories simply because they appeared in older schedules. Existing retained/hidden content is governed by `AGENTS.md` and `_src/hidden.txt`; do not delete existing posts unless the owner explicitly instructs it.
- The 9 Dec 2026 six-stream schedule and the earlier 14-category/five-post plans are historical decisions only; they are superseded for current publishing. Keep them in this revision history as context, not as active instructions.
- Do not repeat article titles or recycle substantially similar angles. Publish only when the single daily article meets the full quality standard; if no suitable, well-sourced Mind & Calm article is ready, publish nothing that day and report why.
- The current six-stream schedule and its detailed subject boundaries are also stated in AGENTS.md; that file controls if a future owner instruction changes the schedule.

## 3. Typography, readability and spacing

- Follow the site's current design tokens and typography in `_design/site.css`; do not introduce ad hoc styles or redesign the site while publishing content.
- Owner-approved article typography: **18.5px desktop and 18px mobile**, with a comfortable line rhythm. Match the current `_design/site.css` rather than assuming the root `--lh` variable controls article prose: the current `.x-prose` rule uses **1.72** line-height, while `--lh` is **1.65**; paragraph spacing is `.72em`. Re-check the live rendered page after CSS changes and update this note only after validating the actual current CSS and output.
- Article H1/H2/H3 hierarchy must be visibly distinct, bold/clear enough to scan, and consistent with the site's display type. Do not reduce headings to small, ordinary-looking body text.
- Use readable paragraph widths and normal paragraph spacing. Avoid both compressed walls of text and excessive blank gaps.
- **Spacing correction (owner feedback, 3 Dec 2026):** remove the conspicuously large vertical gaps that appeared between the end of a paragraph and the next subtitle/section. Keep a consistent, compact relationship between paragraph endings, the next heading and its image. Do not insert repeated blank paragraphs, multiple <br> tags, empty wrappers or arbitrary margins to create space.
- Lists, callouts, captions, FAQs and source lists must use consistent spacing and not create large unexplained gaps at the end of an article.
- Check actual rendered desktop and mobile article pages. A CSS declaration alone is not proof that the rendered typography is correct. The 18.5px desktop / 18px mobile preference and compact `.72em` paragraph gap are owner-approved; if CSS changes, reconcile the playbook with the actual current article selector and inspect the live rendering before changing the documented values. Inspect the first screen, a middle section, consecutive paragraph/heading transitions, FAQ and final sources/closing section.

## 4. Article photography — mandatory, section by section

**Every major article subtitle/section heading must have its own unique, sharp, relevant, credited photograph immediately below that heading. This is mandatory, not optional.** This is also stated in `AGENTS.md`.

- Place the image directly after the major section heading and before that section's explanatory paragraph or list. Do not place all images at the top, group them at the end, or use one generic image to represent several unrelated sections.
- Every major section must have a distinct image asset. Do not reuse the same photo within an article, across multiple major headings, or across posts in the same batch unless the owner explicitly approves a justified exception. **Count major headings and section-photo figures separately** and verify a one-to-one match; do not assume that an article is compliant because it contains a hero image plus one or two body images.
- Choose a photograph that illustrates that specific heading's subject, not merely a vaguely related stock image. Avoid generic filler, decorative imagery, irrelevant portraits and images that misrepresent the article.
- Images must be sharp, sufficiently large for the display size, correctly oriented, well-composed and free of watermarks, visible artefacts, broken crops and distracting text. Check the actual image, not just its filename or search-result thumbnail.
- **Pexels is the owner's preferred source for article section photographs.** The owner specifically corrected that every section heading must have its own still Pexels photograph, not merely a single hero image. Use Pexels for each major section image by default. Use Unsplash, Pixabay or Wikimedia Commons only when a suitable Pexels image cannot responsibly meet the section's subject/quality needs or when the owner explicitly approves another source; retain all licence and attribution checks. Do not use movie posters, film stills, logos or news-agency photographs.
- Every image needs a visible credit in its adjacent `figcaption.x-credit`, identifying the photographer/creator and source page. Where the licence requires additional wording, include it. Do not invent a photographer name or credit a platform as the photographer.
- For Wikimedia Commons, open the actual `commons.wikimedia.org/wiki/File:...` file page. Verify that the file exists, inspect its licence, author and attribution terms, and copy the actual original/usable file URL from that page. Do not guess filenames, construct direct upload URLs, rely on an unverified thumbnail, or assume a similarly named file exists.
- For Pexels, Unsplash and Pixabay, verify the actual photo page, photographer/creator, download image URL and current availability. The Pexels source-page URL and photographer name must be retained for every Pexels image. Preserve the source-page link for attribution/audit. For Pexels image delivery, apply the site's established optimisation query where appropriate: `?auto=compress&cs=tinysrgb&w=1280`.
- Give each image meaningful, concise alt text describing the actual visible content and its relevance. Do not keyword-stuff alt text or claim that a generic image depicts a named real person.
- Verify every image URL returns a real image and that the image loads in the built page. A valid HTML `<img>` element or successful build does not prove that the remote image is available.
- The article hero/social preview image (`og:image`) must also be relevant, sharp and verified. It does not replace the individual image required immediately below each major section heading.
- Use the existing source markup pattern: `<figure class="x-subfig"><img ...><figcaption class="x-credit">Photo: ...</figcaption></figure>`.
- If a section cannot be given a suitable verified image, do not quietly omit the image or substitute a repeated generic photo. Find a suitable licensed image before publishing.

## 5. Research, source verification and factual accuracy

- Research claims before writing, especially current events, public policy, health, finance, technology, products, statistics, dates, jobs and legal or regulatory matters.
- Use primary sources first where possible: official government/agency pages, original research, company documentation, official releases and direct datasets. Use reputable independent reporting for context and cross-checking.
- Standard evergreen posts require **at least five trustworthy, directly relevant source links** (owner instruction, 4 Dec 2026). Five weak, repetitive or unrelated links do not satisfy this requirement.
- For current or time-sensitive information, confirm the publication/update date and that the source is current for the article's stated date. Do not use an old evergreen source to support a claim about a new event.
- Open and inspect the cited pages. Ensure each link supports the nearby claim. Do not cite a search-result snippet as though it were a checked primary source.
- Never fabricate quotes, citations, URLs, studies, statistics, prices, policy details, product availability, dates, job vacancies or expert consensus. If a fact cannot be verified, qualify it clearly or omit it.
- Distinguish established evidence, expert opinion, reported claims and the author's practical suggestion. Do not present correlation as causation.
- News briefs must be neutral, factual and based on multiple reliable sources. Clearly distinguish confirmed facts from allegations, estimates and developing reports. Correctly attribute contested claims.

## 6. SEO, metadata and structured data

Every post must have:
- A unique, useful SEO title and a concise meta description that accurately represents the page.
- A clean, readable lowercase URL slug, a correct canonical URL and appropriate Open Graph/Twitter metadata.
- A relevant, verified hero image URL for social previews.
- Valid JSON-LD appropriate to the page, normally `BlogPosting` with accurate headline, description, author, publisher, datePublished, dateModified when appropriate, image and mainEntityOfPage. Add FAQPage only when the visible page contains the same FAQ content and current search-engine guidance permits it.
- A correct published date. Never invent or backdate publication dates. Use the actual current date in India (Asia/Kolkata) for each new post, and keep the visible date line, JSON-LD datePublished/dateModified where applicable, blog card and homepage card consistent. Use the site's established date format (for example, 13 Dec 2026).
- Natural use of the main topic and related terms in the title, introduction, headings and body. Avoid keyword stuffing, repetitive exact-match phrases and misleading clickbait.
- Useful internal links and descriptive anchor text. External links should point to the source itself, not a tracking or search redirect.
- A corresponding blog card in `_src/blog.html` and sitemap entry, with matching title, category, date, URL and relevant card image.

Validate JSON-LD syntax and check that metadata and structured data match the visible article. Do not put fabricated reviews, ratings, author credentials or unsupported schema properties into structured data.

## 7. Safety and sensitive topics

- Health content is educational, not diagnosis or treatment. Do not promise cures, guaranteed outcomes or substitute hypnotherapy, coaching or self-help for medical care. For serious, persistent or urgent symptoms, advise appropriate qualified medical help. Do not make unsupported medical claims.
- Finance content must include the exact disclaimer: **“This is education, not financial advice.”** Do not present risky investments as guaranteed returns or personalised financial advice.
- Jobs posts may list only vacancies confirmed on the employer's official website. Include the official application link and `Last updated: <date>` at the top. Do not invent deadlines or openings.
- Respect privacy, copyright, defamation and the dignity of people described. Do not identify private individuals, publish private details, or present unverified allegations as fact.
- For news and conflict coverage, use restrained, non-sensational language and follow platform safety rules. Avoid graphic imagery and unnecessary harmful detail.
- Disclose affiliate relationships and follow the Amazon link requirements in `AGENTS.md`. Do not make deceptive endorsements or imply that an affiliate link changes an independent recommendation.

## 8. Draft workflow and Google Docs

1. Draft the complete article and verify facts, links, SEO, safety and images before publication.
2. Run Human Prose Editor / Human Writing where available, then re-check factual integrity and required literal strings.
3. Before publishing, save each final, publication-ready draft as a **Google Doc** in the Google Drive folder **Blog Drafts**, when the Google Drive connector is available. Keep the document title identifiable by article title and date.
4. Confirm the Google Doc was actually created in the correct folder before publishing; do not report a save based on an attempted action alone.
5. If Google Drive is unavailable or the save fails, continue with the authorised publishing workflow and explicitly report that the Drive copy was skipped or failed. Never claim a Google Doc exists unless verified.

## 9. Repository source-of-truth and build workflow

- Read root `AGENTS.md` before editing. It contains the current site architecture and operational rules; this playbook is the detailed editorial companion.
- The redesigned site's generated root `blog.html`, `index.html` and root post pages must not be edited by hand. Edit `_src/blog.html`, `_src/<slug>.html` and the appropriate `_design/` source/template only when the change requires it.
- Use an existing `_src/<slug>.html` article as the source-format template. Update its head metadata, article body, image figures and credits, FAQs and sources.
- Add each post card at the top of the appropriate location in `_src/blog.html`, preserving category keys and the established card markup. Add the canonical post URL to `sitemap.xml`.
- Run the documented build command: `python3 tools/build_site.py . .`. Review the build output and generated files. Do not publish a partial batch while claiming the full batch is complete.
- Check generated pages for broken paths, missing assets, duplicate titles/slugs, wrong category/date, malformed HTML, bad image references and mismatched metadata. Keep unrelated design and legal pages untouched unless the owner asks for those changes.
- The YouTube discovery/update procedure, WhatsApp number, book URLs, Amazon tag and other site-wide invariants are maintained in `AGENTS.md`; follow them exactly.

## 10. Deployment and live-page verification

- Follow the authorised publishing route in `AGENTS.md`. The owner's 4 Dec 2026 instruction is that daily publishing work is committed and pushed directly to `main`; the owner does not review pull requests for routine daily posts.
- A successful commit, push, workflow run or generated build is **not** proof that the public page is live or visually correct.
- After pushing, inspect the exact GitHub Actions build and Pages deployment runs for the pushed commit. Confirm successful completion, not merely that a run was queued or in progress.
- Fetch the live canonical article URL and blog listing after deployment. Confirm the response is the new version, the page title/content/card are present and the canonical URL is correct.
- Visually inspect the live article on desktop and mobile. Verify typography, heading hierarchy, paragraph-to-heading spacing, every major-section image immediately below its heading, sharpness, crop, credit, alt text, FAQ, sources and page ending. Test image loading, not just HTML references.
- Check the live blog listing and sitemap. Ensure the new article appears in the correct category and recent-post position, and that no existing article or unrelated page has disappeared.
- If the live page cannot be fetched or visually checked, state exactly which checks passed and which remain unverified. Never say “live”, “published successfully” or “complete” solely because code was committed or a workflow succeeded.
- If a defect is found, fix the source, rebuild, deploy and repeat live verification. Report the exact remaining blocker honestly; do not substitute excuses or premature completion claims.

## 11. Final pre-publication checklist

- [ ] Correct article, title, category, date, slug and word count.
- [ ] Warm, plain, human voice; human-editing step completed where available.
- [ ] Claims and dates verified against opened, trustworthy sources; at least five relevant links for evergreen posts.
- [ ] Safety qualifications and required disclaimers present.
- [ ] SEO title, description, canonical, social metadata and matching JSON-LD checked.
- [ ] Every major subtitle has its own unique, sharp, relevant, licensed photograph immediately below it.
- [ ] Every photograph has verified availability, useful alt text and a correct visible photographer/source credit.
- [ ] Typography and paragraph/heading spacing checked at the beginning, middle and end on desktop and mobile.
- [ ] FAQ, sources, internal links and book/affiliate links checked.
- [ ] Google Doc saved in Blog Drafts and verified, or the skip/failure recorded.
- [ ] Source files, blog card and sitemap updated; build completed and generated output inspected.
- [ ] Deployment run for the exact commit succeeded.
- [ ] Live article, blog listing, images and mobile/desktop rendering verified; unverified items explicitly disclosed.

## 12. Revision history

- **2026-12-27 — First-person coaching-note workflow and daily update boundary.** Reviewed the 27 Dec 2026 commits that added short “From my sessions” coaching notes to existing Mind & Calm articles. Documented this as a separate maintenance workflow, not as a new article and not as an exception to the 17 Dec limit of at most one new post per day. A coaching note must be genuinely grounded in the owner's established coaching perspective and practical experience, written in first person, modest in scope, and directly relevant to the surrounding section. Do not invent a client, session, testimonial, outcome, clinical observation, or personal event; do not imply a guaranteed result or add a medical/therapeutic claim. Avoid repeating the same note across articles. Place the note where it naturally helps the reader, preserve the existing article's facts, links, headings, photo credits and structure, and confirm it does not disrupt image placement, readability, SEO or safety. For batch edits, verify each targeted article independently, inspect the diff, rebuild generated pages, and confirm the deployment for the final commit. This workflow is evidenced by the 27 Dec 2026 source commits adding notes to existing articles; it does not authorize publishing an additional new post. No earlier requirements were removed or relaxed.


- **2026-12-20 — Current Mind & Calm-only cadence, AdSense focus and section-image count audit.** Reconciled this playbook with the current `main`-branch `AGENTS.md` owner decision dated 17 Dec 2026: at most one new post per day, restricted to Mind & Calm topics; the 9 Dec six-stream schedule is now historical and must not be treated as active. Recorded the 19 Dec 2026 AdSense-preparation change that removed 33 off-topic pages and their links; do not reintroduce those subject areas as new posts or undo the removal. Added a measurable image QA check: count each major section heading and its immediately following unique credited image, rather than counting images globally. The 19 Dec articles `unfinished-tasks-mind-bedtime-to-do-list` and `negativity-bias-why-bad-sticks-more-than-good` each contain seven major section headings but only two section-photo figures, so they do not meet the one-image-per-major-heading rule; this review records the gap but does not silently alter article content. Reconciled typography with the current CSS: 18.5px desktop / 18px mobile owner preference, `.x-prose` line-height 1.72 and paragraph margin .72em. Added the 19 Dec owner rule to preserve `avatar.jpg` as the original site logo; the logo must not be changed without explicit owner approval. No existing editorial, safety, sourcing, credit, draft, build or verification requirement was relaxed.
- **2026-12-13 — Six-stream schedule, date consistency and image-source preference.** Updated the daily batch standard to the owner's 9 Dec decision: six streams (World News Brief, Mind & Psychology, Study & Memory, Money & Career, AI & Technology, Life & Growth), superseding the former five-post/14-category rotation as the daily schedule while retaining the old categories as topic/taxonomy references. Recorded the requirement to use the current India-local date consistently on each new article, structured data, blog card and homepage card. Clarified Pexels as the preferred source for the still, unique photograph immediately below every major section heading. Corrected the typography baseline to match checked CSS line-height (1.65). Reaffirmed Google Docs saving and verification before publication where Drive is available. No safety, sourcing, image, human-voice, SEO or deployment requirement was relaxed.
- **2026-12-06 — Initial cumulative playbook and audit alignment.** Created this detailed editorial companion because the repository did not contain the referenced `docs/BLOG_PLAYBOOK.md`. Consolidated existing owner rules from `AGENTS.md` (including the 1,200–1,800 word standard, FAQ of 3–5 questions, five trusted source links added 4 Dec 2026, human-editing workflow, Google Docs draft-saving, safety rules, image-source restrictions, YouTube update procedure and direct-to-main daily publishing instruction). Added explicit, non-optional section-by-section image placement and uniqueness checks; documented the owner's 3 Dec 2026 correction about excessive paragraph-to-subtitle spacing; and strengthened the distinction between a successful build/deployment and verified live visual output. No existing requirement is removed or relaxed.
