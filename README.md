**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# backlink-types-seo-geo

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml)

Guide to the **types of backlinks** for SEO and Generative Engine Optimization (GEO). It goes beyond dofollow, nofollow, sponsored and ugc and classifies 29 types, from the editorial link to the paid guest post, by a question the attribute does not answer. **Who is speaking, the brand itself or someone independent?** Each type has the rule, the right `rel`, its role in SEO, its role in GEO and the source.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## Quick answer

- The `rel` attribute states the **commercial or editorial** relationship of the link. It does not state whether the claim about the brand is independent.
- Guest posts, advertorials, press releases, profiles and directories are mostly **self-declaration published at another address**. They help repeat a fact consistently and reach readers. They do not prove the fact.
- In SEO, a paid link is allowed when it carries `sponsored` or `nofollow`. Without the attribute, it violates Google's spam policy.
- In GEO, a mention counts even without a link, and the independent source is the one that corroborates. No `rel` attribute turns paid text into a third-party opinion.
- No type of link guarantees a Google position or a citation by AI.

## Contents

- [The two axes](#the-two-axes)
- [Rel attributes](#rel-attributes)
- [Table of types](#table-of-types)
- [Types in detail](#types-in-detail)
- [What self-declaration is](#what-self-declaration-is)
- [What helps in SEO and what helps in GEO](#what-helps-in-seo-and-what-helps-in-geo)
- [What the studies show](#what-the-studies-show)
- [Checklist before accepting or publishing a link](#checklist-before-accepting-or-publishing-a-link)
- [FAQ](#faq)
- [Method and limitations](#method-and-limitations)
- [Sources](#sources)

## The two axes

Most lists of backlink types use only the first axis. This guide uses both.

1. **Link attribute:** what the code tells the search engine (no attribute, `nofollow`, `sponsored`, `ugc`).
2. **Voice of the claim:** who controls the text around the link.

| Voice | Who controls the text | Example | What it supports |
|---|---|---|---|
| Independent | A third party, with no agreement with the brand | Press coverage, citation of a study | The claim that others recognize the brand |
| Arranged | There is payment, exchange, partnership or acceptance by the publisher | Guest post, sponsorship, affiliate | What the brand says, with the publisher's reach |
| Self-declared | The brand itself | Profile, directory, press release | Basic, consistent facts about the brand |
| Fabricated | Someone who simulates the other three | PBN, bought link without an attribute | Nothing, and it creates risk |

## Rel attributes

| Value | When to use it | How Google treats it |
|---|---|---|
| No attribute (the "dofollow") | A link the site recommends by choice | Fetches and parses the link with no qualification |
| `rel="sponsored"` | Ad, advertorial, sponsorship, affiliate | Hint that the link is paid. The preferred value in this case |
| `rel="ugc"` | Comments, forums and other user content | Hint that the link came from a user |
| `rel="nofollow"` | When the other values do not apply and the site does not want to be associated with the page | Hint not to associate the sites. Still accepted on paid links |

- **`dofollow` does not exist as a `rel` value:** it is the informal name of a link with no attribute.
- **Values can be combined:** `rel="ugc nofollow"` and `rel="ugc sponsored"` are valid.
- **Since 2019, all three are hints:** Google may consider or exclude the link, instead of always ignoring it.
- **None of them blocks indexing:** the linked page can be found through other paths.
- **Linked images:** Google uses the image `alt` as anchor text.

```html
<!-- Editorial -->
<a href="https://example.com/study">study on delivery times</a>

<!-- Advertorial, sponsorship, affiliate -->
<a rel="sponsored" href="https://example.com/">Example Company</a>

<!-- User comment -->
<a rel="ugc nofollow" href="https://example.com/">my site</a>
```

Based on [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) and [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

## Table of types

The SEO column sums up Google's rule when the type is used as described. The GEO column is the author's reading, explained in [What self-declaration is](#what-self-declaration-is).

<!-- BEGIN:matrix -->
| Type | Whose voice | `rel` | In SEO | In GEO |
|---|---|---|---|---|
| [Editorial link](#editorial-link) | Independent | no attribute | Can count as a signal | Corroborates |
| [Press coverage (digital PR)](#press-coverage) | Independent | no attribute | Can count as a signal | Corroborates |
| [Independent review or comparison](#independent-review) | Independent | no attribute | Can count as a signal | Corroborates |
| [Citation of original data](#data-citation) | Independent | no attribute | Can count as a signal | Corroborates |
| [Curated resource page](#resource-page) | Independent | no attribute | Can count as a signal | Corroborates |
| [Unlinked mention](#unlinked-mention) | Independent | not applicable | No link, no link signal | Depends on who wrote it |
| [Wikipedia reference](#wikipedia-reference) | Independent | `nofollow` | Traffic and discovery; the attribute is a hint | Corroborates |
| [Recommendation by a real user](#community-recommendation) | Independent | `ugc`, `nofollow` | Traffic and discovery; the attribute is a hint | Corroborates |
| [Guest post, unpaid](#unpaid-guest-post) | Arranged | `nofollow` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Paid guest post or advertorial](#paid-guest-post) | Arranged | `sponsored` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Paid link insertion (niche edit)](#link-insertion) | Arranged | `sponsored` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Sponsorship link](#sponsorship) | Arranged | `sponsored` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Affiliate link](#affiliate) | Arranged | `sponsored` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Influencer or free product for review](#influencer-gift) | Arranged | `sponsored` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Partner, supplier or client link](#partner-link) | Arranged | depends on the agreement | Can count as a signal | Depends on who wrote it |
| [Testimonial link](#testimonial-link) | Arranged | depends on the agreement | Can count as a signal | Depends on who wrote it |
| [Social or professional profile](#social-profile) | Self-declared | `nofollow`, `ugc` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Business directory or listing](#business-directory) | Self-declared | depends on the agreement | Can count as a signal | Repeats what the brand says |
| [Distributed press release](#press-release) | Self-declared | `nofollow` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Republished content (Medium, LinkedIn)](#republished-content) | Self-declared | depends on the agreement | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Repository, dataset or documentation](#repository-documentation) | Self-declared | `nofollow` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Link between your own sites](#own-sites) | Self-declared | no attribute | Can count as a signal | Repeats what the brand says |
| [Footer credit, theme or widget](#footer-credit-widget) | Self-declared | `nofollow` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Comment or forum post by the brand](#own-comment-forum) | Self-declared | `ugc`, `nofollow` | Traffic and discovery; the attribute is a hint | Repeats what the brand says |
| [Excessive link exchange](#excessive-exchange) | Fabricated | not applicable | Spam policy violation | Risk, no evidence value |
| [Bought link without an attribute](#unmarked-paid-link) | Fabricated | not applicable | Spam policy violation | Risk, no evidence value |
| [Private blog network (PBN)](#pbn) | Fabricated | not applicable | Spam policy violation | Risk, no evidence value |
| [Automated links and mentions](#automated-links) | Fabricated | not applicable | Spam policy violation | Risk, no evidence value |
| [Injected or hidden link](#hacked-link) | Fabricated | not applicable | Spam policy violation | Risk, no evidence value |
<!-- END:matrix -->

## Types in detail

### Independent voice

<!-- BEGIN:voice-independent -->
<a id="editorial-link"></a>

#### Editorial link

- **What it is:** Someone links to the page by choice, with no payment, exchange or request that conditions the link.
- **Rule:** Needs no attribute. Do not ask the author to change the anchor text to a keyword.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Corroborates.
- **Sources:** [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="press-coverage"></a>

#### Press coverage (digital PR)

- **What it is:** A newsroom decides to cover the company, the data or the spokesperson and writes the text.
- **Rule:** Sending a pitch is fine; paying for the story turns it into an advertorial. Coverage without a link still has value as a mention.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Corroborates.
- **Sources:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [EARNED](https://arxiv.org/abs/2509.08919).

<a id="independent-review"></a>

#### Independent review or comparison

- **What it is:** A third party tests or compares options and includes the brand by its own criteria.
- **Rule:** A free product, commission or fee removes the independence and calls for disclosure. A ranking on your own site is self-declaration.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Corroborates.
- **Sources:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [AHREFS-SELF](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/).

<a id="data-citation"></a>

#### Citation of original data

- **What it is:** Another site uses a number, study or dataset you published and names the source.
- **Rule:** Publish method, date and sample on a stable URL, so the person citing can check it.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Corroborates.
- **Sources:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="resource-page"></a>

#### Curated resource page

- **What it is:** A university, association or specialist keeps a list of useful links and chooses what goes in.
- **Rule:** Suggesting a page is fine. A list that accepts anyone who pays or links back is a low-quality directory or a link exchange.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Corroborates.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="unlinked-mention"></a>

#### Unlinked mention

- **What it is:** The brand is named in text, with no link. It is not a backlink, and is listed here because it matters in GEO.
- **Rule:** Asking for a link on a true mention is fine. Google says that seeking inauthentic mentions is not as helpful as it might seem.
- **`rel`:** not applicable.
- **SEO:** No link, no link signal. **GEO:** Depends on who wrote it.
- **Sources:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [AHREFS-75K](https://ahrefs.com/blog/ai-overview-brand-correlation/), [AHREFS-AI](https://ahrefs.com/blog/ai-brand-visibility-correlations/).

<a id="wikipedia-reference"></a>

#### Wikipedia reference

- **What it is:** An editor uses the page as the source of a statement in an article.
- **Rule:** External links in articles carry `nofollow`. Adding your own site is a conflict of interest and turns the reference into self-declaration.
- **`rel`:** `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Corroborates.
- **Sources:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="community-recommendation"></a>

#### Recommendation by a real user

- **What it is:** A customer or community member recommends the brand in a forum, group or Q&A site.
- **Rule:** Reply with the brand's identified account. A fake user is fabricated, not community.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Corroborates.
- **Sources:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-independent -->

### Arranged voice

<!-- BEGIN:voice-arranged -->
<a id="unpaid-guest-post"></a>

#### Guest post, unpaid

- **What it is:** You write for another site, with your name on it, and the publisher accepts the text without payment.
- **Rule:** Google accepts guest posts that inform the reader, and strongly recommends the appropriate `rel` on their links. Large scale, repeated text or keyword anchors make it link spam. The publisher decides on the attribute.
- **`rel`:** `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="paid-guest-post"></a>

#### Paid guest post or advertorial

- **What it is:** The company pays for an article to be published, whoever writes it.
- **Rule:** Link with `sponsored` (`nofollow` is also accepted) and a label the reader can see. Without the attribute, it is a bought link. For the host site, the site reputation policy may also apply.
- **`rel`:** `sponsored`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies), [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="link-insertion"></a>

#### Paid link insertion (niche edit)

- **What it is:** Payment to add a link to an article that already exists.
- **Rule:** The same rule as any paid link, `sponsored` and disclosure. It is usually sold precisely without the attribute, and then it violates the policy.
- **`rel`:** `sponsored`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="sponsorship"></a>

#### Sponsorship link

- **What it is:** An event, podcast, team or project links to whoever sponsors it.
- **Rule:** Legitimate with `sponsored`. The gain is audience and a verifiable fact, that the company supported the project.
- **`rel`:** `sponsored`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="affiliate"></a>

#### Affiliate link

- **What it is:** Whoever links earns a commission on the sale.
- **Rule:** Google asks for `sponsored` on affiliate links, whether created by hand or automatically, and may take manual action when they are not marked.
- **`rel`:** `sponsored`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="influencer-gift"></a>

#### Influencer or free product for review

- **What it is:** Money, a free product or another benefit in exchange for content with a link.
- **Rule:** A product in exchange for a link is listed as link spam when the link is not marked. Use `sponsored` and disclose the relationship in the content.
- **`rel`:** `sponsored`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm).

<a id="partner-link"></a>

#### Partner, supplier or client link

- **What it is:** Companies with a real relationship name each other, such as a list of resellers or a published case.
- **Rule:** Fine when the link informs the reader. A contract that requires the link, without letting the other side qualify it, is listed as link spam.
- **`rel`:** depends on the agreement.
- **SEO:** Can count as a signal. **GEO:** Depends on who wrote it.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="testimonial-link"></a>

#### Testimonial link

- **What it is:** Your company gives a testimonial about a supplier, who publishes it with a link to your site.
- **Rule:** Only about something you used. A discount or service in exchange makes it a paid link, with `sponsored`.
- **`rel`:** depends on the agreement.
- **SEO:** Can count as a signal. **GEO:** Depends on who wrote it.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).
<!-- END:voice-arranged -->

### Self-declared voice

<!-- BEGIN:voice-self -->
<a id="social-profile"></a>

#### Social or professional profile

- **What it is:** The link to the site in the brand's own account on LinkedIn, YouTube, Instagram and others.
- **Rule:** Keep name, description and address the same everywhere. The rater guidelines say accounts maintained by the company are not an independent source about it.
- **`rel`:** `nofollow`, `ugc`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify).

<a id="business-directory"></a>

#### Business directory or listing

- **What it is:** A listing with name, address, phone and link, usually filled in by the company.
- **Rule:** Choose directories customers use. Low-quality directories are on the link spam list, and a paid listing calls for `sponsored`.
- **`rel`:** depends on the agreement.
- **SEO:** Can count as a signal. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="press-release"></a>

#### Distributed press release

- **What it is:** The company's own text, sent to many sites by a distribution service.
- **Rule:** Optimized anchors in distributed releases are on the link spam list. A hundred copies are still one source, the company. If distribution is paid, use `sponsored`.
- **`rel`:** `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies).

<a id="republished-content"></a>

#### Republished content (Medium, LinkedIn)

- **What it is:** Your article published again on an open platform, with a link to the original.
- **Rule:** Publish on your site first, and use `rel=canonical` to the original where the platform allows it. It widens reach, it is not a second opinion.
- **`rel`:** depends on the agreement.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [FUDAN](https://arxiv.org/abs/2610.11932).

<a id="repository-documentation"></a>

#### Repository, dataset or documentation

- **What it is:** Link in a project you publish yourself, such as this one on GitHub.
- **Rule:** GitHub applies `nofollow` to README links. The independent value comes later, when someone else uses and cites the project.
- **`rel`:** `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="own-sites"></a>

#### Link between your own sites

- **What it is:** Company, founder, product and group sites linking to each other.
- **Rule:** Fine when ownership is visible and the link helps the reader. Many sites created only to link is a private network.
- **`rel`:** no attribute.
- **SEO:** Can count as a signal. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="footer-credit-widget"></a>

#### Footer credit, theme or widget

- **What it is:** "Site by" in a client's footer, or a link embedded in a theme, badge or widget.
- **Rule:** Links widely distributed in footers and keyword-rich links in widgets are on the link spam list. Use the brand name, `nofollow` and the client's consent.
- **`rel`:** `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="own-comment-forum"></a>

#### Comment or forum post by the brand

- **What it is:** The company answers a question and links to its own page.
- **Rule:** Identify yourself and answer in the post itself. Optimized anchors in comments and signatures are on the link spam list.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Traffic and discovery; the attribute is a hint. **GEO:** Repeats what the brand says.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-self -->

### Fabricated voice

<!-- BEGIN:voice-manipulated -->
<a id="excessive-exchange"></a>

#### Excessive link exchange

- **What it is:** "Link to me and I will link to you" at scale, including three-way schemes and partner pages made only for cross-linking.
- **Rule:** The policy speaks of excess. Two companies that cite each other for a real reason are not the target.
- **`rel`:** not applicable.
- **SEO:** Spam policy violation. **GEO:** Risk, no evidence value.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="unmarked-paid-link"></a>

#### Bought link without an attribute

- **What it is:** "Dofollow" sold by the unit or in a package, with domain metrics as the argument.
- **Rule:** Ask the seller if they accept `sponsored`. A refusal shows that what is for sale is the ranking signal.
- **`rel`:** not applicable.
- **SEO:** Spam policy violation. **GEO:** Risk, no evidence value.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-MANUAL](https://support.google.com/webmasters/answer/9044175), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="pbn"></a>

#### Private blog network (PBN)

- **What it is:** Sites kept only to link to others, often on expired domains with hidden ownership.
- **Rule:** Bing names private networks as a violation. At Google it falls under link spam and, with a repurposed domain, expired domain abuse.
- **`rel`:** not applicable.
- **SEO:** Spam policy violation. **GEO:** Risk, no evidence value.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="automated-links"></a>

#### Automated links and mentions

- **What it is:** Programs or services that create links, comments, profiles or mentions in bulk.
- **Rule:** Google's definition of spam also covers attempts to manipulate generative AI responses in Search, so the "GEO package" of mentions does not escape the rule.
- **`rel`:** not applicable.
- **SEO:** Spam policy violation. **GEO:** Risk, no evidence value.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

<a id="hacked-link"></a>

#### Injected or hidden link

- **What it is:** A link placed on a site without the owner's permission, or that the reader cannot see.
- **Rule:** It is hacked content, besides link spam. If it is on your site, treat it as a security incident.
- **`rel`:** not applicable.
- **SEO:** Spam policy violation. **GEO:** Risk, no evidence value.
- **Sources:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).
<!-- END:voice-manipulated -->

## What self-declaration is

Self-declaration is any claim about the brand whose text the brand wrote, paid for or approved, whichever site publishes it. "Company X is a specialist in Y" on its own site, on LinkedIn, in a guest post and in a hundred copies of a press release is still one source, company X.

[Google's Search Quality Rater Guidelines](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) follow this separation. Raters are told to be skeptical of what a site says about itself when there is a conflict of interest, to look for sources the company did not create and, when versions disagree, to side with reputable independent sources (sections 2.5 and 3.3). A review by a paid influencer is also treated as less trustworthy (section 3.4). Raters do not set the position of a page. The document shows what Google wants its systems to recognize.

### What self-declaration is good for

- **Making the fact readable:** name, category, city, service, founder and date the same everywhere.
- **Opening the association:** a little-known brand starts to have text that ties it to a category.
- **Taking the fact to a site AI already consults:** placement weighed more than quantity in the Fudan University experiment.
- **Reaching the publisher's reader:** the most solid reason for a guest post or advertorial.

### What self-declaration is not good for

- **Proving quality:** "the best", "leader" and "reference" call for a source other than the brand.
- **Simulating consensus:** the same text on many sites has a single origin.
- **Replacing proof on your own page:** cases, data, method and a named author.

### How a guest post can be worth more than self-declaration

- Bring a fact the reader can check, such as data, a published method or an official record, with a link to the source.
- Write about the subject, and mention the brand once, at the point where it informs something.
- Accept the publisher's editing. The more the editor decides, the less the text is only the brand's voice.
- Identify the author, their tie to the company and the payment, if any.

## What helps in SEO and what helps in GEO

| Question | SEO | GEO |
|---|---|---|
| Does the link need to exist? | Yes, to count as a link | No. A mention in text is also read |
| Does `rel` matter? | Yes. It defines whether a paid link complies with the policy | Little direct evidence. In one study, follow and nofollow had almost equal correlation |
| What weighs most? | Editorial links from relevant pages, among many other signals | Independent sources that agree, on sites the AI retrieves |
| Does quantity help? | At artificial scale, it becomes spam | Placement and independence count more than volume |
| Is a guest post useful? | For audience and discovery, with the right `rel` | For repeating a fact clearly. It is not independent proof |
| What is risky? | Buying a ranking signal | Buying mentions to manipulate the answer |

**At Google there is a single rule.** The [spam policy](https://developers.google.com/search/docs/essentials/spam-policies) includes attempts to manipulate generative AI responses in Search, and the [generative AI guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says that seeking inauthentic mentions is not as helpful as it might seem. [Bing](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) lists link buying, private networks and artificial social promotion among the practices that reduce ranking and visibility in Copilot answers.

**Links still count.** Google keeps link analysis systems and PageRank among its [core ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide), and AI answers in Search use pages retrieved by those systems.

### By goal

| Goal | Types that serve it |
|---|---|
| Introduce a new brand consistently | Profile, relevant directory, repository, guest post with a verifiable fact |
| Earn link authority | Editorial link, press, citation of original data, resource page |
| Be recommended in AI answers | Independent review, press, recommendation by a real user, unlinked mention |
| Reach a specific audience | Advertorial, sponsorship, affiliate, influencer, always disclosed |

## What the studies show

<!-- BEGIN:evidence -->
| Study | What it found | Limit |
|---|---|---|
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Across 75,000 brands, brand mentions on the web had a 0.664 correlation with presence in AI Overviews, against 0.218 for number of backlinks. | Correlation, not cause. Domains with DR above 40. The publisher sells SEO software. |
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | In ChatGPT, AI Mode and AI Overviews, brand mentions on the web had correlations of 0.66 to 0.71, and mentions on YouTube about 0.737. | Correlation, not cause. Does not separate paid, self-published and independent mentions. |
| [Semrush, 2025](https://www.semrush.com/blog/backlinks-ai-search-study/) | Across 1,000 domains, follow and nofollow links had almost the same correlation with AI mentions (Spearman 0.504 and 0.509). | Correlation. Large sites collect both kinds, so it does not show that a nofollow link causes a mention. The publisher sells SEO software. |
| [Ahrefs, 2026](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | With 34 self-promotional pages and 9,886 answers, 82% of the new mentions of a little-known conference came in answers that cited those pages. For the already known product, 6%. In 43% of the answers that cited a page about the conference, the conference was not mentioned. | One company testing its own brands, on strong domains, from February to May 2026. |
| [arXiv 2610.11932, 2026](https://arxiv.org/abs/2610.11932) | 8 of 10 AI search platforms cited a made-up concept within seven days of ordinary posts. One article on a site the platform already cited had more impact than over 20 matched posts on rarely cited sites. | Preprint. Made-up topics with no competing source. It shows a fragility of AI search, not a method to copy. |
| [arXiv 2509.08919, 2025](https://arxiv.org/abs/2509.08919) | AI search showed a strong preference for earned media (third-party, authoritative sources) over brand-owned and social content, compared with Google's more balanced mix. | 2025 preprint, read here by the abstract. "Earned" does not check whether a given article was paid. |
<!-- END:evidence -->

None of these studies isolates the effect of a paid guest post on recommendation by AI. Anyone who promises that number needs to show the measurement.

## Checklist before accepting or publishing a link

1. Who wrote the text? If it was the brand, count it as self-declaration.
2. Was there money, product, discount, commission or exchange? Use `sponsored` and disclose it to the reader.
3. Does the publisher accept `sponsored`? If the answer is no, what is for sale is the ranking signal.
4. Would the link still be useful if search engines did not exist? If not, the only reason is manipulation.
5. Is the anchor the brand name or a natural description? A repeated exact keyword is a sign of a scheme.
6. Is the same text on other sites? Copies do not add up to sources.
7. Does the claim about the brand have proof the reader can open?
8. Does any source the brand does not control say the same? That is the one that corroborates.

**Disclosure is also a legal matter.** In Brazil, the [Consumer Protection Code](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) requires advertising to be easily and immediately identifiable as such (art. 36). In the United States, [16 CFR 255.5](https://www.law.cornell.edu/cfr/text/16/255.5) deals with disclosing connections between whoever endorses and whoever sells. The `rel` attribute speaks to the search engine and does not replace the visible label. This guide is not legal advice.

## FAQ

**Is a guest post a dofollow or a nofollow backlink?**
A guest post is a content format, and the attribute depends on the publisher. Google strongly recommends the appropriate `rel` on links in guest and sponsored posts. If there was payment, the value is `sponsored`. If there was not, `nofollow` is the conservative choice, and the decision belongs to whoever publishes.

**Is buying backlinks forbidden?**
Buying links for advertising is not forbidden by Google, as long as the link carries `sponsored` or `nofollow`. The violation is buying or selling links to improve ranking. The consequence can be that the link is disregarded or that the site gets a manual action, shown in Search Console.

**Is a nofollow link worth anything?**
A nofollow link brings visitors, helps the page be discovered and has been treated as a hint by Google since 2019. In GEO, the text around the link is also read. A nofollow link in a publication your audience reads is usually worth more than a link with no attribute on a site without readers.

**Does a paid guest post help a brand be recommended by AI?**
A paid guest post can place the brand on a page that AI consults, and the content is still what the brand says about itself. The studies gathered here do not measure paid guest posts on their own. In a self-promotion experiment, 43% of the answers that cited a page about a conference did not mention the conference.

**Should I disavow bad links?**
Most sites do not need the tool. [Google](https://support.google.com/webmasters/answer/2648487) indicates disavow only when there is a considerable number of artificial links and they have caused, or are likely to cause, a manual action. Used incorrectly, the tool can harm the site's performance.

**How many backlinks are needed?**
Google has published no number. Counting links also hides the difference that matters, because ten independent sources and ten copies of the same press release both add up to ten links and do not have the same value as proof.

## Method and limitations

- The rules were read in the official documentation on 2026-12-18, and each type cites its source. The date of a source is its last published update, or `n/d` when the page does not say.
- The division by voice and the GEO column are a **classification by the author**, supported by the rater guidelines and the studies cited. No search engine or AI company publishes this table.
- Correlation studies do not prove cause, and part of them come from companies that sell SEO software.
- The `nofollow` on Wikipedia and GitHub was checked in the HTML of one page of each site on 2026-12-18. Platforms can change.
- The author runs an SEO agency and has a commercial interest in the subject. There is no sponsorship and no affiliate link.
- Left out were the CONAR advertising code (Brazil), because the official site did not open during the check, and guest post prices, because there is no reliable public source.

## Sources

<!-- BEGIN:sources -->
| Id | Source | Publisher | Date |
|---|---|---|---|
| G-SPAM | [Spam policies for Google web search (link spam)](https://developers.google.com/search/docs/essentials/spam-policies#link-spam) | Google | 2026-11-23 |
| G-REP | [Spam policies for Google web search (site reputation policy)](https://developers.google.com/search/docs/essentials/spam-policies) | Google | 2026-11-23 |
| G-REL | [Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) | Google | 2025-12-10 |
| G-LINKS | [SEO Link Best Practices for Google](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | Google | 2025-12-10 |
| G-2019 | [Evolving "nofollow", new ways to identify the nature of links](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) | Google | 2019-09 |
| G-2021 | [A reminder on qualifying links and our link spam update](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update) | Google | 2021-07 |
| G-2017 | [A reminder about links in large-scale article campaigns](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale) | Google | 2017-05-25 |
| G-RANK | [A Guide to Google Search Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Google | 2026-12-01 |
| G-AI | [Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | Google | 2026-12-02 |
| G-MANUAL | [Manual actions report](https://support.google.com/webmasters/answer/9044175) | Google | n/d |
| G-DISAVOW | [Disavow links to your site](https://support.google.com/webmasters/answer/2648487) | Google | n/d |
| QRG | [Search Quality Rater Guidelines, sections 2.5, 3.3 and 3.4](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) | Google | 2026-12-10 |
| BING | [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) | Microsoft | n/d |
| CDC | [Lei 8.078/1990 (Código de Defesa do Consumidor), arts. 36 a 38](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Planalto | 1990 |
| FTC | [16 CFR 255.5, Disclosure of material connections](https://www.law.cornell.edu/cfr/text/16/255.5) | FTC, via Cornell LII | n/d |
| AHREFS-75K | [An Analysis of AI Overview Brand Visibility Factors (75K Brands Studied)](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Ahrefs | 2025-05-26 |
| AHREFS-AI | [Top Brand Visibility Factors in ChatGPT, AI Mode, and AI Overviews (75k Brands Studied)](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | Ahrefs | 2025-12-12 |
| AHREFS-SELF | [Self-Promotional Content Works, Until It Backfires (AI SEO Experiment)](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | Ahrefs | 2026 |
| SEMRUSH | [Do Backlinks Still Matter in AI Search? Insights from 1,000 Domains](https://www.semrush.com/blog/backlinks-ai-search-study/) | Semrush | 2025-10-16 |
| FUDAN | [From Public Posts to AI-Search Citations: Measuring the Fragility of AI Search](https://arxiv.org/abs/2610.11932) | arXiv 2610.11932 | 2026-10-08 |
| EARNED | [Generative Engine Optimization: How to Dominate AI Search](https://arxiv.org/abs/2509.08919) | arXiv 2509.08919 | 2025-09-10 |
| OBS | [HTML of a Wikipedia article and of a GitHub README, read by the author](https://en.wikipedia.org/wiki/Backlink) | Lucas Ferraz | 2026-12-18 |
<!-- END:sources -->

The data is in [`data/backlinks.json`](data/backlinks.json) and [`data/backlinks.csv`](data/backlinks.csv). To change it, edit the JSON and run `python scripts/build.py`.

## Learn more (Brazilian Portuguese)

- [What a backlink is](https://lucasferrazseo.com/glossario/backlink/) (Lucas Ferraz SEO glossary)
- [How to get backlinks](https://lucasferrazseo.com/blog/seo-estrategico/como-conseguir-backlinks/) (Lucas Ferraz SEO blog)
- [Is buying backlinks worth it?](https://lucasferrazseo.com/blog/seo-estrategico/comprar-backlinks/) (Lucas Ferraz SEO blog)
- [Google ranking factors](https://lucasferraz.com/blog/fatores-de-ranqueamento-do-google/) (lucasferraz.com)

## Related repositories

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Brazilian directories for local SEO.
- [politicas-de-avaliacoes-online](https://github.com/LucasFerrazSEO/politicas-de-avaliacoes-online): rules on paid and incentivized reviews by platform.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocol for measuring citation by AI.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): primary sources on GEO.

## Author and license

[Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). Content under [CC BY 4.0](LICENSE) and code under [MIT](LICENSE-CODE). Corrections are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).
