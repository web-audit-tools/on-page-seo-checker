# On-Page SEO Issue Library (40 entries)

Common technical and on-page SEO issues ranked by severity with direct fixes.

Machine-readable files: [`../data/02_seo_issues.csv`](../data/02_seo_issues.csv) and [`../data/02_seo_issues.json`](../data/02_seo_issues.json).

| Issue name | Severity | Quick fix |
| --- | --- | --- |
| Missing Canonical Tag | Critical | Add a self-referencing <link rel="canonical"> to prevent duplicate URLs. |
| Multiple H1 Tags | Moderate | Use one clear primary H1 per page and nest sections under H2 to H3. |
| Missing H1 Tag | Serious | Give every page a descriptive H1 matching the search intent. |
| Missing Meta Description | Moderate | Write a compelling 140 to 155 character summary to lift CTR. |
| Meta Title Too Long | Moderate | Keep titles under ~60 chars so Google doesn't truncate key terms. |
| Missing Meta Title | Critical | Every indexable page must have a unique <title> tag. |
| Duplicate Title Tags | Serious | Differentiate page titles with specific entity/modifier words. |
| Broken Outbound Links (404) | Moderate | Replace or remove dead external links hurting UX & trust. |
| Broken Internal Links (404) | Critical | Fix internal links pointing to deleted or renamed URLs. |
| Missing Image Alt Text | Moderate | Describe informative images clearly for SEO and accessibility. |
| Accidental Noindex Tag | Critical | Remove meta robots noindex from important landing pages. |
| Missing Open Graph Tags | Minor | Add og:title, og:description & og:image for clean social previews. |
| Missing Twitter Card Tags | Minor | Ensure X/Slack link previews render crisp large cards. |
| Skipped Heading Levels | Minor | Avoid jumping straight from H1 to H4: keep H1 to H2 to H3 logical. |
| Missing Viewport Meta Tag | Critical | Include responsive viewport tag for mobile-first indexing. |
| Missing HTML Lang Attribute | Moderate | Set lang="en" (or locale) on <html> for search engines. |
| Thin Content Warning | Serious | Expand pages with real answers, tables, examples & unique data. |
| Keyword Stuffing Risk | Moderate | Keep keyword density natural and prioritize topic coverage. |
| Missing Schema Markup | Moderate | Add JSON-LD (FAQPage, Article, Product, LocalBusiness). |
| Non-Descriptive Anchor Text | Minor | Replace 'click here' / 'read more' with descriptive link text. |
| Orphan Page (No Internal Links) | Serious | Link every important page from hubs, nav, or related blocks. |
| Redirect Chains (301to301) | Moderate | Point internal links straight to the final 200 OK destination. |
| HTTP Mixed Content | Serious | Upgrade all asset/image links from http:// to https://. |
| Oversized Images (Slow LCP) | Serious | Compress hero images and serve modern WebP/AVIF formats. |
| Missing Width/Height on Images | Moderate | Set dimensions to eliminate CLS layout shift. |
| Empty Link Tags | Moderate | Ensure every icon link has visible text or an aria-label. |
| Duplicate Meta Descriptions | Minor | Customize snippets per page to reflect unique value. |
| Title & H1 Mismatch | Minor | Align H1 closely with the meta title for strong intent signals. |
| Deep URL Structure | Minor | Keep key money/pSEO pages within 2 to 3 clicks of the homepage. |
| Underscores in URLs | Minor | Prefer clean hyphens over underscores in new URL slugs. |
| Uppercase URLs | Minor | Normalize slugs to lowercase to prevent duplicate paths. |
| Missing Robots.txt | Serious | Serve a valid /robots.txt referencing your XML sitemap. |
| Missing Sitemap Reference | Moderate | List your sitemap URL in robots.txt and Google Search Console. |
| Missing Hreflang Reciprocity | Serious | Ensure multi-language pages link back to each other accurately. |
| No Author / Date Signals | Moderate | Show author bio and updated date on guides and reviews. |
| Blocking Important JS/CSS | Critical | Allow search crawlers to fetch CSS/JS needed to render pages. |
| Too Many Outbound Links | Minor | Keep outbound references curated and relevant. |
| No Internal Breadcrumbs | Minor | Add breadcrumb navigation + BreadcrumbList schema. |
| Soft 404 Pages | Serious | Return proper HTTP 404 status for nonexistent pages. |
| Slow TTFB / Heavy Scripts | Serious | Defer non-critical JS and reduce bloated DOM size. |

To add or fix a row, edit `data/02_seo_issues.csv` and open a pull request.