# Blog Editorial & Publishing Playbook

**Site:** https://www.siddharthkhobragade.com  
**Owner / voice:** Siddharth Khobragade — Mind Coach, clinical hypnotherapist and NLP trainer.  
**Purpose:** The single detailed operating standard for planning, writing, illustrating, editing, building, publishing and maintaining every blog post.

This document is cumulative. Whenever the owner gives a new instruction or approves a new standard, update this playbook and the short operational rules in `AGENTS.md` in the same change. Never silently discard an older instruction. If two instructions conflict, follow the latest explicit owner instruction and record the change in the revision history.

## 1. Non-negotiable principles
1. Write for a real reader first. Every post must be useful, clear, trustworthy and visually engaging.
2. Use warm, natural, simple English, varied sentence lengths and everyday examples. Avoid academic or robotic prose.
3. Never invent facts, studies, statistics, quotes, client stories, testimonials or personal experiences.
4. Preserve meaning and claims when humanising a draft. Do not alter facts, numbers, dates, links, image URLs, credits or approved headings during a prose-only edit.
5. Never publish placeholders, broken links, missing image credits, generic filler or unfinished sections.
6. Never mention the owner's government job or employer.
7. A commit, build or deployment success is not proof that a page is live. Verify the public URL and visible result.

## 2. Standard article structure
1. SEO title and concise meta description.
2. Clear, reader-focused H1.
3. Short opening with a relatable situation, question or concrete example.
4. Brief introduction explaining what the reader will learn.
5. Main sections in logical order. Use source markup `<h3 class="x-sec">` for each major section; the build converts it to the designed article heading and table-of-contents entry.
6. Useful nested subheadings where needed.
7. Practical examples, steps, checklists, tables or exercises where relevant.
8. Concise summary or next-step section when useful.
9. Three to five useful FAQs.
10. Two to four credible, relevant sources with working links.
11. Relevant internal links or a “Go deeper” book box where appropriate.

Aim for 900–1,200 words for standard evergreen articles. Shorter formats are acceptable when the subject requires them; never pad an article to hit a word count.

## 3. Mandatory images — every major subtitle
Images are editorial content, not decoration. Do not publish long text-only walls.

### Frequency and placement
- Keep one strong featured/hero image near the top of every article.
- Add **one relevant photograph for every major section/subtitle** (each source `<h3 class="x-sec">` that becomes a main article section heading).
- Place the section photograph **immediately after its heading and before the first explanatory paragraph**.
- Add additional images inside a section only when distinct steps or concepts genuinely need them.
- Do not force an image after every small nested subheading. FAQs and source lists do not need photos.
- Do not leave multiple consecutive major sections without their own image.
- Never repeat the same photograph in one article merely to meet the image count.
- Avoid generic room, plant, laptop or smiling-person photos when the section requires a specific visual.

### Quality and relevance
- Use sharp, high-resolution, professional photographs. Reject blurred, pixelated, stretched, watermarked, badly cropped or low-quality images.
- The photo must directly illustrate the section topic and audience: e.g. student actively revising for a study section; notebook and pen for planning; a realistic bedtime setting for sleep; a person speaking with a counsellor for a therapy section.
- Prefer natural light, believable settings, culturally appropriate subjects, uncluttered composition and a consistent editorial look.
- Use genuine photos from Pexels, Unsplash, Pixabay or Wikimedia Commons with permitted free licences.
- No movie posters, film stills, logos, news-agency photographs or unclear reuse rights.
- Never fabricate client photographs or imply stock subjects are the author or real clients.
- Verify each image URL loads and visually inspect the actual image before publishing. A filename or search-result thumbnail is not proof of quality.

### Image dimensions, markup and credit
- Prefer landscape images with a consistent 16:9 or 3:2 crop. Preserve aspect ratio; never stretch.
- Use the full article text-column width and existing responsive figure styles.
- Add descriptive alt text. No keyword stuffing.
- Credit photographer and platform directly below each image.
- Pexels URL convention: append `?auto=compress&cs=tinysrgb&w=1280` (or preserve valid existing parameters and set an appropriate width).
- Standard source markup:
  ```html
  <figure class="x-subfig">
    <img src="VERIFIED_IMAGE_URL" alt="Specific description of the section image" loading="lazy">
    <figcaption class="x-credit">Photo: Photographer Name / Pexels</figcaption>
  </figure>
  ```
- Ensure featured image metadata (including Open Graph) points to a valid, relevant image.

### Image-by-image check
For each major section: heading exists; a unique relevant photo follows it; photo is sharp; URL loads; crop is suitable; alt text is meaningful; photographer/platform credit is accurate. Fix any failure before publishing.

## 4. Voice and humanisation
- Warm, plain, conversational English. Simple words, varied sentence length and natural contractions.
- Explain unfamiliar terms in everyday language. Use Indian and everyday-life examples where relevant without assuming every reader is Indian.
- Avoid formulaic intros/conclusions and AI clichés: “delve”, “unlock”, “game-changer”, “in today's fast-paced world”, “In conclusion”. Avoid long em-dash chains and repetitive rule-of-three lists.
- Do not add deliberate spelling or grammar errors to sound human.
- If Human Prose Editor / Human Writing tools are available, use them, then verify that factual details and claims remain unchanged.
- Never present an invented story as a real client. If a composite story is used, add:
  `<p class="x-note"><em>Note: The story in this post is a composite of common experiences. Names and details are changed.</em></p>`

## 5. SEO and structured data
- Write a specific, useful title and meta description; avoid keyword stuffing and exaggerated claims.
- Use one clear H1 and a logical heading hierarchy.
- Set canonical URL and Open Graph title, description, URL and image correctly.
- Include valid BlogPosting structured data with headline, description, URL, image, datePublished, author and publisher.
- Include FAQPage structured data only when matching FAQs are visibly present. Structured data must match the visible questions and answers in meaning.
- Never create fake review, rating, medical outcome or testimonial schema.
- Use descriptive internal links and check every destination.

## 6. Subject-specific safeguards
### Health, stress, anxiety, sleep and hypnotherapy
No diagnosis, cure promises, guaranteed results or treatment outcomes. Distinguish wellbeing information from medical advice. Encourage consultation with a qualified doctor or mental-health professional for severe, persistent or urgent symptoms. Never advise stopping medication or replacing professional care with hypnosis, coaching or self-help.

### Finance and money
Include: **“This is education, not financial advice.”** Verify current rates, rules, taxes, schemes and market claims. State assumptions and dates for numerical examples.

### Jobs and recruitment
Only list openings confirmed on the official employer/recruitment website. Link the official notice/application page. Put “Last updated: [date]” near the top. Never invent deadlines, eligibility, vacancies or salary figures.

### News and current affairs
Verify important claims against reliable, dated sources. Separate facts from analysis and uncertainty. Display publication/update dates. Never recycle old stories as new.

## 7. Sources, internal links and affiliate content
- Use two to four credible sources for standard evergreen posts. Prefer primary sources, official bodies, universities, recognised medical organisations and reputable publications.
- Open and check links. Never invent citations or cite a page that does not support the claim.
- Amazon Associates tag: `siddharthkhob-21`. Manual Amazon links must use this tag and `rel="nofollow sponsored"`.
- Keep affiliate links relevant and limited; disclose where required. No product-catalogue feel.
- Link to related articles, free tools, books or services only when useful.
- Relevant “Go deeper” book links:
  - Study / memory: https://superprofile.bio/vp/smart-study-series-·-set-of-3-books--study--memory--mind-maps-
  - Std 10 mind maps: https://superprofile.bio/vp/ssc-mind-maps-·-std-10-·-complete-set-of-6-books--all-subjects-
  - Anxiety / stress / sleep: https://superprofile.bio/vp/the-nervous-system-reset---30-day-self-hypnosis-workbook
  - Habits / subconscious / hypnosis: https://superprofile.bio/vp/21-days-to-reprogram-your-mind---hypnotherapy---nlp-ebook
  - Manifestation: https://superprofile.bio/vp/the-manifestation-code---21-day-hypnotherapy---nlp-ebook
  - Survival brain / fight-flight: https://superprofile.bio/vp/older-than-language---your-survival-brain-explained--ebook-
- No Kindle links.

## 8. Draft-to-publish workflow
1. Define reader, search intent, article promise and category.
2. Research and record credible sources; flag date-sensitive facts for final recheck.
3. Draft the complete article in the established source format.
4. Humanise without changing claims or factual details.
5. Select and verify featured image and one unique image for every major section. Add accurate credits and alt text.
6. Add FAQs, sources, useful internal links and book box where appropriate.
7. Check metadata and structured data against visible content.
8. Save each collected, humanised draft as a Google Doc in Drive folder **Blog Drafts** before publishing. If Drive access is unavailable, do not claim it was saved; retain a draft in the approved repository location and report the limitation.
9. Edit only source files in `_src/` and templates in `_design/`. Never hand-edit generated root article pages, root `blog.html`, root `index.html` or generated `site.css`.
10. Add new post card at the top of `<div class="x-explore" id="x-posts">` in `_src/blog.html`, with correct category keys and verified image.
11. Add canonical post URL to `sitemap.xml`.
12. Run `python3 tools/build_site.py . .` after source changes. Commit generated output with the source.
13. Run validation workflows and fix errors, especially metadata, links, images and build output.
14. Open a pull request with a clear summary and checklist; follow the owner's latest publishing authorisation.
15. After merge, wait for build and Pages deployment. Verify the actual public URL and inspect images, mobile layout, headings, FAQ accordions, links and metadata. A successful workflow is not visual verification.
16. Report exactly what changed, what was tested, what is live and what remains blocked.

## 9. Article visual and typography standard
- Article body text: desktop 18.5px; mobile 18px.
- Line height: 1.65.
- Paragraph bottom margin: 0.72em.
- Section headings must be clear, editorial and proportionate; avoid excessive blank space.
- Use shared article CSS and responsive figure styles.
- Maintain readable content width, comfortable margins and consistent spacing.
- Avoid giant images, tiny text, cramped captions, decorative clutter and empty gaps.
- Images must fit mobile viewport without horizontal scrolling.
- Inspect the full article top to bottom, not only the first screen.

## 10. Pre-publish quality checklist
- [ ] Article serves reader intent and contains no filler.
- [ ] Voice is warm, simple, natural and factually faithful.
- [ ] Title, meta description, canonical and Open Graph metadata are correct.
- [ ] Featured image is sharp and loads.
- [ ] Every major section heading has its own relevant, sharp, unique image immediately below it.
- [ ] All images have accurate alt text, photographer credits and suitable crops.
- [ ] No broken images, links, FAQ accordions or internal links.
- [ ] FAQs match visible content and structured data.
- [ ] Sources are credible, relevant and support claims.
- [ ] Health/finance/jobs safeguards applied where relevant.
- [ ] Blog card and sitemap entry are present.
- [ ] Build and validation pass.
- [ ] Public URL and mobile layout checked after deployment.

## 11. Site architecture
- Source of truth: `_src/blog.html` and `_src/<slug>.html`.
- Templates: `_design/`, including `post-template.html` and `site.css`.
- Build command: `python3 tools/build_site.py . .`.
- Never edit generated root pages manually.
- Category keys: `ai`, `sports`, `news`, `entertainment`, `games`, `trends`, `money-online`, `finance`, `health`, `travel`, `food`, `education`, `study`, `manifestation`, `jobs`, `prompts`.
- Health sub-keys: `stress`, `nervous`, `sleep`, `students`, `parents`, `subconscious`, `hypnosis`, `mind-science`.
- See `AGENTS.md` for hub mapping and remaining repository-specific rules.

## 12. Maintenance and revision history
Update this file whenever the owner provides a new instruction, correction, visual preference, or workflow decision. Add a dated entry below. Keep `AGENTS.md` aligned with concise actionable rules and link back here. Review this playbook before every blog batch and before changing the shared post template.

### Revision history
- **2026-12-03 — v1.0:** Created the detailed editorial and publishing playbook. Added mandatory unique, high-quality, credited photography immediately below every major article subtitle; documented voice, SEO, safeguards, metadata, affiliate, build, deployment and verification rules. Recorded article typography standard.
