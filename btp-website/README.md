# B. Thanu Pillai & Co. — website

A single, static, fast-loading page. There's no framework and no build step. Fonts and images are served from the site itself, so there are no third-party requests, cookies or trackers.

```
index.html        page, CSS and JS (all inline, about 75 KB)
favicon.svg       abstract oval mark (not a monogram)
robots.txt        search-engine rules
sitemap.xml       sitemap
assets/
  emblem*.webp    founder's engraved portrait (from the logo), light and dark versions
  og-image.jpg    preview image for WhatsApp, LinkedIn and Google
  fonts/          Cormorant Garamond, Cinzel, Inter (woff2, self-hosted)
```

Deploy by uploading the folder to any static host, such as Cloudflare Pages, Netlify, GitHub Pages or ordinary shared hosting.

## Before going live

1. **Domain.** Replace `https://www.example.in` in `index.html` (canonical, og tags, schema), `robots.txt` and `sitemap.xml`. ICAI expects the domain to reflect the firm's name, e.g. `bthanupillai.in`.
2. **Contact details.** Confirmed by the firm: 18 (Upstairs), Malik Mahal, North Car Street, Opp. Dr. Natesan Hospital, Near Head Post Office, Nagercoil 629001; landlines 04652 231306 / 227820, mobile +91 88706 41203, email akulathooran@yahoo.co.in (primary) and bthanupillaiandco@gmail.com (secondary), hours Monday to Saturday, 10 am – 6 pm. Use exactly these on Google Business Profile and every directory. Justdial still shows an old Atchankulam address and should be corrected.
3. **Founder caption.** The page names B. Thanu Pillai as the founder in the portrait. Confirm this is correct.
4. **Partner bios.** Both partners currently share a generic line. Add each partner's own areas of work and year of qualifying (factual only). Passport-size photographs are permitted and can replace the initials.
5. **Firm Registration Number (FRN).** Good practice to show in the footer.
6. **Strike anything the firm does not do** from the Services list. It is written as the full scope of a full-service CA practice.

## SEO: ranking for "CA in Nagercoil"

The page already has:
- A title tag and H1 with "Chartered Accountants in Nagercoil".
- Local business schema (`AccountingService`) with address, area served and partners.
- FAQ schema, which can show as rich results in Google.
- Names of district towns in the copy.
- Fast load and good mobile layout. Speed and mobile usability are ranking factors.

Most local ranking happens off the page:
1. **Google Business Profile** (the Maps listing). Claim and verify it with exactly the same name, address and phone (NAP) as the website, and pick the category "Chartered Accountant". ICAI treats this as a permitted directory listing. This is the single biggest factor for "near me" and "in Nagercoil" searches.
2. **Google Search Console.** Add the domain and submit `sitemap.xml`.
3. **Consistent NAP everywhere.** Fix the Justdial, Frontline, Deldure and other listings so they match the website exactly, including the Atchankulam mismatch.
4. **Do not use "best", "top" or "No. 1"** on the site or listings. ICAI prohibits laudatory and comparative claims, and Google does not rank on those words anyway.
5. Later, if you want more search traffic: separate pages per service (e.g. `/gst-consultant-nagercoil`, `/itat-appeals`). Factual articles on tax changes are permitted and help long-tail search.

## ICAI compliance decisions in this build

Based on the ICAI Code of Ethics (revised edition effective 1 April 2026), the 2020 Website Guidelines advisory, and the ICAI Council's position on logos. **Have a partner check these against the current Code before launch.**

| Item | What the site does | Why |
|---|---|---|
| Firm logo / monogram | Firm name set as **plain text**. The founder's portrait appears as a portrait, not as a brand mark. The full logo lockup is not used. | ICAI's long-standing Council decision prohibits logos and monograms of any kind for firms, including on the internet. Only the ICAI "CA India" logo is permitted, under its own guidelines. |
| Client names / logos | None | Prohibited in the 2020 advisory. The 2026 Code reportedly allows names only with client consent and without logos. Safer to omit. |
| "Biggest clients in the district", "best", "top", "why choose us" | None | Laudatory and comparative claims and "why choose us" features are prohibited. |
| Testimonials, fees, media coverage, ISO, government logos | None | Prohibited. |
| Partner photos | Initials placeholder | Passport-size photographs are permitted. |
| Pop-ups, chat widgets, WhatsApp bubble, trackers | None | Keeps the site "pull" (information) rather than "push" (solicitation). |
| Due-date calendar and FAQs | Included | Updates on laws and general information are permitted content. |
| Disclaimer | In the footer | States the site is not solicitation or advice. |
| Litigation | Framed as representation before IT and GST authorities, CIT(A), ITAT and GSTAT | CAs are authorised representatives there. High Court and Supreme Court matters are argued by advocates. |
| Advocate family member | **Not mentioned** | Bar Council rules bar advocates from partnership or fee-sharing with non-advocates, and restrict advocate advertising. ICAI has said CAs cannot currently partner with advocates. Listing an advocate on a CA firm's site could imply an arrangement neither body permits. An advocate may have their own site within Bar Council limits. |

To use the full logo anyway (the partners' call), replace the header `.brand` text with an `<img>` of the logo.
