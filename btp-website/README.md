# B. Thanu Pillai & Co. — website

A static, fast-loading site with no framework and no third-party requests, cookies or trackers. Fonts and images are served from the site itself.

The pages are **generated**. Edit the files in `src/`, then run:

```bash
python3 src/build.py
```

```
src/
  build.py              generator: set SITE (the domain) at the top
  home.html             home page content (between <main> tags)
  content_groups.py     the 13 service groups and all 155 services, one line each
  content_pages_a.py    dedicated pages: audit, income tax, capital gains, NRI, GST, TDS
  content_pages_b.py    dedicated pages: project reports, certificates, company/LLP, trusts, notices, appeals
assets/
  site.css, site.js     shared by every page
  emblem*.webp          founder's engraved portrait
  og-image.jpg          preview image for WhatsApp, LinkedIn and Google
  fonts/                Cormorant Garamond, Cinzel, Inter (woff2, self-hosted)
index.html              generated: home page
services/               generated: services index, 13 group pages, 29 service pages
404.html, sitemap.xml, robots.txt   generated
```

Every service listed on the home page links to a page. Major services have their own page (e.g. `/services/tax-audit/`). Every other service links to its own paragraph on its group page (e.g. `/services/gst/#lut`).

Deploy by connecting the repository to Cloudflare Pages or Netlify, with the `btp-website` folder as the publish directory and no build command, or by uploading the folder to any static host.

## Before going live

1. **Domain.** Set `SITE` at the top of `src/build.py` (e.g. `https://bthanupillaiandco.com`) and rebuild. This updates canonical links, social tags, structured data, the sitemap and robots.txt. Redirect `www` to the main domain (or the reverse) at the host.
2. **Match ICAI records.** The Code requires the website to show nothing "at material variance" from ICAI's records (3.3.21). Check the firm name, office address and partners' names against the firm's ICAI registration.
3. **Contact details.** Confirmed by the firm: 18 (Upstairs), Malik Mahal, North Car Street, Opp. Dr. Natesan Hospital, Near Head Post Office, Nagercoil 629001; landlines 04652 231306 / 227820, mobile +91 88706 41203, email akulathooran@yahoo.co.in (primary) and bthanupillaiandco@gmail.com (secondary), hours Monday to Saturday, 10 am – 6 pm. Use exactly these on Google Business Profile and every directory. Justdial still shows an old Atchankulam address and should be corrected.
4. **Permitted particulars not yet shown** (Code 3.2.1(B) and 3.3.7). Optional: Firm Registration Number, number of partners, each partner's year of qualifying and areas of experience, passport-style photographs, peer review status. The year of establishment (1977) is shown in the header, the footer, the hero and the schema (`foundingDate`); it must match the firm's ICAI records.
5. **Founder caption.** The page names B. Thanu Pillai as the founder in the portrait. Confirm this is correct.
6. **Read every service page.** The content is general professional information written to be accurate as of December 2026, avoiding rates and thresholds that change often. A partner should read each page and strike anything the firm does not do.

## SEO: ranking for services in Nagercoil

On the site:
- One page per major service, with the service and "Nagercoil" in the title tag, a descriptive H1, a plain-language definition, FAQs and links to related services.
- Structured data on every page: the firm (`AccountingService`), the service (`Service`), breadcrumbs and FAQs.
- A sitemap listing all 44 pages, and fast load and good mobile layout. Speed and mobile usability are ranking factors.

Off the site, which matters most for local searches:
1. **Google Business Profile** (the Maps listing). Claim and verify it with exactly the same name, address and phone (NAP) as the website, and pick the category "Chartered Accountant". ICAI treats this as a permitted directory listing. This is the biggest single factor for "near me" and "in Nagercoil" searches.
2. **Google Search Console.** Add the domain and submit `sitemap.xml`.
3. **Consistent NAP everywhere.** Fix the Justdial and other listings so they match the website exactly.
4. **No promotion of the site.** The Code does not allow circulars or advertisements inviting people to visit the website (3.3.5). The address may appear on stationery and email signatures. Do not buy search ads or boost posts.

## ICAI compliance decisions in this build

Checked against the **Code of Ethics, 2026, Volume I**: Clause (6) on solicitation (2.14.1.6), the write-up guidelines (3.1, 3.2) and the website guidelines (3.3). **A partner should still review the site before launch.**

| Item | What the site does | Code reference |
|---|---|---|
| Exclusive (attest) services: audits, certification | Shown only on request. The home page service list starts fully collapsed, the scrolling band leaves out audit and certification, and the audit and certificate pages open only when a visitor clicks or searches for them. | 3.3.3, 3.3.4, 3.3.7(vii): exclusive services only on a "pull" basis |
| Solicitation | No pop-ups, chat widgets, WhatsApp bubble, banners, trackers or "call now" hooks. Rhetorical hooks such as "Received a notice?" and slogans such as "We will see it through" were removed. | 2.14.1.6, 3.3.14, 3.3.16 |
| Catch words, monogram | No slogans or monogram. The firm name is set as plain text, and the founder's portrait is shown as a portrait, not as a brand mark. | 3.1.3 G; Use of Logo, 2.14.1.7(xvii) |
| Claims | Factual only. No "best", "top", "leading" or comparisons. | 3.1.3 A–C |
| Client names, testimonials, fees, awards, media, ISO | None | 3.1.3 E, F; 3.3.7(xiii) (client names only with consent) |
| Service explanations and FAQs | Included as professional information, with a note that it is general and not advice | 3.3.10: articles and professional information permitted |
| External links | ICAI and government portals only (income tax, GST, TRACES, MCA) | 3.3.18 |
| CA India logo | In the header. Official artwork from ICAI's logo PDF (icai.org/post/2167), unaltered, on its white background as the 2023 logo guidelines require | 3.2.1(B)(x) |
| Partner photos | Initials for now; passport-style photographs are permitted | 3.3.9 |
| Disclaimer | In the footer of every page | Good practice |
| Litigation | Framed as representation before IT and GST authorities, CIT(A), ITAT and GSTAT | CAs are authorised representatives there. High Court and Supreme Court matters are conducted by advocates. |
| Advocate family member | **Not mentioned** | Bar Council rules bar advocates from partnership or fee-sharing with non-advocates. Listing an advocate on a CA firm's site could imply an arrangement neither body permits. |

**One judgement call for the partners.** The service pages can be found through Google, which is how the site ranks for "tax audit Nagercoil" and similar searches. A search is a request initiated by the reader, which is the "pull" model the Code permits, and the pages contain only information, not offers. If the partners prefer the most conservative reading for the audit and certification pages, add `<meta name="robots" content="noindex">` to those pages in `build.py`. They will then not appear in search results.
