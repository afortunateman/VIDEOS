"""Turn whatever the portal returned (JSON from its internal API, or page text) into notice records.

The e-Filing portal is an Angular app; the e-Proceedings / Worklist screens are filled from JSON calls.
Field names in that JSON are not documented and change over time, so instead of hard-coding one
schema we walk every captured JSON body and pick out objects that look like notices (they carry a
DIN plus a section / date / notice-ish field). Parent objects (a proceeding with a list of notices)
pass their assessment year and proceeding name down to their children.
"""
from __future__ import annotations

import re
from datetime import date, datetime, timezone

DIN_RE = re.compile(r"\b(?:ITBA|CPC|ITD|NFAC|DIN)[/\-:][A-Z0-9][A-Z0-9/()\-.:]{6,}", re.I)
AY_RE = re.compile(r"\b(20\d{2})\s*[-/]\s*(\d{2}|20\d{2})\b")

# normalised key -> field. Earlier entries win.
KEYS = {
    "din": ["din", "dinno", "dinnumber", "noticedin", "documentidentificationnumber", "communicationdin",
            "docidentificationno", "documentreferenceid", "noticereferenceid", "noticerefid", "noticerefno",
            "communicationreferenceid", "referenceid", "noticeid", "docid"],
    "section": ["noticesection", "section", "sectioncode", "noticeus", "undersection", "sectionname", "noticeundersection"],
    "due_date": ["responseduedate", "duedate", "lastdateofresponse", "lastdateforresponse", "responselastdate",
                 "duedateofresponse", "replyduedate", "compliancedate", "duedt"],
    "issue_date": ["issuedate", "issuedon", "noticeissuedate", "dateofissue", "noticedate", "issueddate",
                   "noticeissueddate", "communicationdate", "servicedate", "createddate"],
    "assessment_year": ["assessmentyear", "ay", "asstyear", "assmtyear", "assessyear", "assessmentyr"],
    "proceeding": ["proceedingname", "proceedingtype", "proceedingdesc", "proceeding", "proceedingtypedesc"],
    "description": ["noticedescription", "description", "noticedesc", "subject", "noticename", "noticetype",
                    "documenttype", "communicationtype", "doctype", "title"],
    "portal_status": ["noticestatus", "proceedingstatus", "responsestatus", "status", "statusdesc"],
    "pdf_url": ["pdfurl", "noticepdfurl", "docurl", "documenturl", "fileurl", "downloadurl", "attachmenturl",
                "pdflink", "noticeurl", "filepath"],
}
NOTICEISH = {"section", "due_date", "issue_date", "description", "proceeding"}
_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], start=1)}


def norm_key(k: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(k).lower())


def parse_date(v) -> str:
    """Best-effort date parse -> 'YYYY-MM-DD' or ''."""
    if v is None or v == "" or isinstance(v, bool):
        return ""
    if isinstance(v, (int, float)):
        ts = v / 1000 if v > 1e11 else v
        if 0 < ts < 4e9:
            # portal timestamps are IST midnight; add 5h30 so the calendar date is right
            return datetime.fromtimestamp(ts + 19800, tz=timezone.utc).date().isoformat()
        return ""
    s = str(v).strip()
    if s.isdigit() and len(s) >= 10:
        return parse_date(int(s))
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _mk(int(m[1]), int(m[2]), int(m[3]))
    m = re.match(r"^(\d{1,2})[-/. ](\d{1,2})[-/. ](\d{4})", s)  # Indian dd-mm-yyyy
    if m:
        return _mk(int(m[3]), int(m[2]), int(m[1]))
    m = re.match(r"^(\d{1,2})[-/ ]([A-Za-z]{3})[A-Za-z]*[-/, ]+(\d{4})", s)  # 15-Mar-2024
    if m and m[2].lower() in _MONTHS:
        return _mk(int(m[3]), _MONTHS[m[2].lower()], int(m[1]))
    m = re.match(r"^([A-Za-z]{3})[A-Za-z]* (\d{1,2}),? (\d{4})", s)  # Mar 15, 2024
    if m and m[1].lower() in _MONTHS:
        return _mk(int(m[3]), _MONTHS[m[1].lower()], int(m[2]))
    return ""


def _mk(y: int, mo: int, d: int) -> str:
    try:
        return date(y, mo, d).isoformat()
    except ValueError:
        return ""


def norm_ay(v) -> str:
    s = str(v or "").strip()
    m = AY_RE.search(s)
    if m:
        return f"{m[1]}-{m[2][-2:]}"
    if re.fullmatch(r"20\d{2}", s):  # portal often sends AY as the start year, e.g. 2024 -> 2024-25
        return f"{s}-{(int(s) + 1) % 100:02d}"
    return s


def _scalar_fields(d: dict) -> dict:
    out: dict = {}
    normed = {norm_key(k): v for k, v in d.items() if not isinstance(v, (dict, list))}
    for field, keys in KEYS.items():
        for k in keys:
            v = normed.get(k)
            if v not in (None, "", [], {}):
                out[field] = v
                break
    # any key mentioning 'din' (e.g. 'noticeDinNo') if none of the known ones matched
    if "din" not in out:
        for k, v in normed.items():
            if ((k.startswith("din") or k.endswith("din") or "dinno" in k or "dinnum" in k)
                    and "proceeding" not in k and isinstance(v, str) and len(v) >= 8):
                out["din"] = v
                break
    return out


def _clean(rec: dict, source: str) -> dict | None:
    din = str(rec.get("din") or "").strip()
    if len(din) < 6:
        return None
    return {
        "din": din,
        "section": str(rec.get("section") or "").strip()[:80],
        "proceeding": str(rec.get("proceeding") or "").strip()[:300],
        "assessment_year": norm_ay(rec.get("assessment_year")),
        "issue_date": parse_date(rec.get("issue_date")),
        "due_date": parse_date(rec.get("due_date")),
        "description": str(rec.get("description") or "").strip()[:1000],
        "portal_status": str(rec.get("portal_status") or "").strip()[:80],
        "pdf_url": str(rec.get("pdf_url") or "").strip(),
        "source": source,
    }


def from_json(body, source: str = "api") -> list[dict]:
    found: list[dict] = []

    def walk(obj, inherited: dict, depth: int):
        if depth > 12:
            return
        if isinstance(obj, list):
            for item in obj:
                walk(item, inherited, depth + 1)
            return
        if not isinstance(obj, dict):
            return
        fields = _scalar_fields(obj)
        ctx = dict(inherited)
        for f in ("assessment_year", "proceeding", "section"):
            if fields.get(f):
                ctx[f] = fields[f]
        din = fields.get("din")
        looks_like_din = isinstance(din, (str, int)) and bool(
            DIN_RE.search(str(din)) or (len(str(din)) >= 12 and re.search(r"\d{6,}", str(din))))
        if din and looks_like_din and (NOTICEISH & fields.keys()):
            rec = {**ctx, **fields}
            cleaned = _clean(rec, source)
            if cleaned:
                cleaned["raw"] = {k: v for k, v in obj.items() if not isinstance(v, (dict, list))}
                found.append(cleaned)
        for v in obj.values():
            if isinstance(v, (dict, list)):
                walk(v, ctx, depth + 1)

    walk(body, {}, 0)
    return found


def from_text(text: str) -> list[dict]:
    """Fallback: scrape DINs out of visible page text and read dates/section printed near them."""
    out = []
    for m in DIN_RE.finditer(text):
        window = text[max(0, m.start() - 300): m.end() + 500]
        rec = {"din": m.group(0)}
        sec = re.search(r"(?:u/s|section|sec\.?)\s*[:\-]?\s*(\d{2,3}[A-Z]{0,3}(?:\(\d+[A-Za-z]?\))*(?:\([a-z]+\))?)",
                        window, re.I)
        if sec:
            rec["section"] = sec.group(1)
        due = re.search(r"(?:response\s+)?due\s+date\s*[:\-]?\s*([0-9]{1,2}[-/ ][A-Za-z0-9]{2,9}[-/, ]+\d{4})", window, re.I)
        if due:
            rec["due_date"] = due.group(1)
        iss = re.search(r"(?:issued?\s+on|issue\s+date|date\s+of\s+issue)\s*[:\-]?\s*([0-9]{1,2}[-/ ][A-Za-z0-9]{2,9}[-/, ]+\d{4})",
                        window, re.I)
        if iss:
            rec["issue_date"] = iss.group(1)
        ay = re.search(r"(?:A\.?Y\.?|assessment\s+year)\s*[:\-]?\s*(20\d{2}\s*-\s*\d{2,4})", window, re.I)
        if ay:
            rec["assessment_year"] = ay.group(1)
        c = _clean(rec, "page_text")
        if c:
            c["raw"] = {"text": window[:600]}
            out.append(c)
    return out


def merge(records: list[dict]) -> list[dict]:
    """De-duplicate by DIN, keeping the first non-empty value of each field (API data comes first)."""
    by_din: dict[str, dict] = {}
    for r in records:
        key = r["din"].upper()
        if key not in by_din:
            by_din[key] = dict(r)
        else:
            cur = by_din[key]
            for k, v in r.items():
                if v and not cur.get(k):
                    cur[k] = v
    return list(by_din.values())
