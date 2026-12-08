from itnh.extract import from_json, from_text, merge, norm_ay, parse_date


def test_parse_date_formats():
    assert parse_date("2024-03-15") == "2024-03-15"
    assert parse_date("15-03-2024") == "2024-03-15"
    assert parse_date("15/03/2024") == "2024-03-15"
    assert parse_date("15-Mar-2024") == "2024-03-15"
    assert parse_date("15 March 2024") == "2024-03-15"
    assert parse_date("Mar 15, 2024") == "2024-03-15"
    assert parse_date(1710441000000) == "2024-03-15"  # 2024-03-15 00:00 IST in ms
    assert parse_date("garbage") == "" and parse_date(None) == ""


def test_norm_ay():
    assert norm_ay("2023-24") == "2023-24"
    assert norm_ay("AY 2023-2024") == "2023-24"
    assert norm_ay(2024) == "2024-25"


def test_nested_proceeding_json_inherits_context():
    body = {"status": "SUCCESS", "data": [{
        "proceedingName": "Assessment Proceedings", "assessmentYear": "2023", "proceedingStatus": "Open",
        "notices": [
            {"noticeDin": "ITBA/AST/S/143(2)/2024-25/1051234567(1)", "noticeSection": "143(2)",
             "issuedOn": "28-Jun-2024", "responseDueDate": 1720809000000},
            {"documentIdentificationNumber": "ITBA/AST/F/142(1)/2024-25/1059999999(1)", "section": "142(1)",
             "noticeDate": "2024-07-20", "dueDate": "05/08/2024", "pdfUrl": "/iec/doc/123.pdf"},
        ]}]}
    recs = from_json(body)
    assert len(recs) == 2
    a, b = recs
    assert a["section"] == "143(2)" and a["assessment_year"] == "2023-24" and a["proceeding"] == "Assessment Proceedings"
    assert a["issue_date"] == "2024-06-28" and a["due_date"] == "2024-07-13"
    assert b["due_date"] == "2024-08-05" and b["pdf_url"] == "/iec/doc/123.pdf"


def test_ignores_non_notice_objects():
    assert from_json({"userId": "ABCDE1234F", "din": "short", "menu": [{"id": 1, "label": "e-Proceedings"}]}) == []


def test_from_text_and_merge():
    text = """Self-Assessment  A.Y. 2023-24
    DIN: ITBA/AST/S/143(2)/2024-25/1051234567(1)  Notice u/s 143(2)
    Issued on 28-Jun-2024   Response Due Date 13-Jul-2024  View Notice"""
    t = from_text(text)
    assert len(t) == 1 and t[0]["section"] == "143(2)" and t[0]["due_date"] == "2024-07-13"
    assert t[0]["assessment_year"] == "2023-24"
    api = [{"din": "ITBA/AST/S/143(2)/2024-25/1051234567(1)", "section": "143(2)", "proceeding": "Scrutiny",
            "due_date": "", "source": "api"}]
    m = merge(api + t)
    assert len(m) == 1 and m[0]["proceeding"] == "Scrutiny" and m[0]["due_date"] == "2024-07-13"
