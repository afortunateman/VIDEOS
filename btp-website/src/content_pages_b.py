# Dedicated service pages, part B: project reports, certification, company/LLP, trusts, representation.
# Same conventions as content_pages_a.py.

PAGES_B = {

"project-report": dict(
    group="project-reports-and-cma-data", name="Project Report",
    title="Project Report for Bank Loan in Nagercoil: DPR, PMEGP & MUDRA",
    desc="Detailed project reports and projected financial statements for bank loans, new ventures, expansion and government schemes such as PMEGP, MUDRA, Stand-Up India and CGTMSE, by B. Thanu Pillai & Co., Nagercoil.",
    h1="Project reports",
    lead="A project report sets out a proposed project, its cost and means of finance, and its projected profitability and repayment capacity, so that a bank or financial institution can assess the loan. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares project reports and projections for new ventures, expansions and government-sponsored schemes.",
    sections=[
        ("What a project report contains", [
            ["the promoters, the business and the proposed project;",
             "cost of the project: land, building, plant and machinery, pre-operative expenses and margin for working capital;",
             "means of finance: promoters' contribution, term loan, subsidy and other sources;",
             "projected profit and loss accounts, balance sheets and cash flows for the loan period;",
             "debt service coverage ratio, break-even point and other ratios;",
             "the assumptions underlying the projections, and sensitivity to changes in them."],
        ]),
        ("Government schemes", [
            "Loans under schemes such as the Prime Minister's Employment Generation Programme (PMEGP), MUDRA, Stand-Up India and loans covered by the Credit Guarantee Fund Trust for Micro and Small Enterprises (CGTMSE) require a project report in the form expected by the bank or the implementing agency. We prepare reports for these schemes in the required format.",
        ]),
        ("Our approach", [
            "Projections are prepared from information and assumptions provided by the promoters and examined with them for reasonableness. Projections are, by their nature, estimates of future results, and we do not certify that they will be achieved. Where an examination report on prospective financial information is required, it is issued in accordance with the applicable standards of the Institute of Chartered Accountants of India.",
        ]),
    ],
    faqs=[
        ("What is a DPR?",
         "A detailed project report: a comprehensive report on a proposed project covering its technical aspects, cost, financing, projected financial statements and viability."),
        ("How many years of projections are needed?",
         "Usually for the period of the loan, often five to seven years for term loans, but the period depends on the lender's requirement."),
        ("Do you prepare project reports for PMEGP and MUDRA loans?",
         "Yes, in the format required by the bank or the implementing agency for each scheme."),
    ],
    related=["cma-data", "net-worth-certificate", "company-registration", "accounting-and-bookkeeping"],
),

"cma-data": dict(
    group="project-reports-and-cma-data", name="CMA Data",
    title="CMA Data Preparation in Nagercoil for Working Capital & Term Loans",
    desc="CMA data for cash credit, overdraft, term loans, renewal and enhancement of bank limits, with working capital assessment, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="CMA data",
    lead="CMA data (Credit Monitoring Arrangement data) is the set of financial statements and projections in a standard format that banks use to assess working capital and term loan proposals. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares CMA data for new proposals and for the renewal and enhancement of existing limits.",
    sections=[
        ("What CMA data contains", [
            "CMA data typically comprises:",
            ["particulars of existing and proposed credit limits;",
             "operating statement: past, current and projected sales, costs and profits;",
             "analysis of balance sheet: past, current and projected assets and liabilities;",
             "comparative statement of current assets and current liabilities, with holding levels;",
             "computation of the maximum permissible bank finance or the working capital requirement;",
             "fund flow statement and key ratios."],
            "The figures for past years are drawn from the audited accounts, the current year from provisional figures, and the following years from projections.",
        ]),
        ("When CMA data is required", [
            ["sanction of new cash credit, overdraft or term loan facilities;",
             "annual renewal of working capital limits;",
             "enhancement of limits as the business grows;",
             "takeover of loans by another bank."],
        ]),
        ("How we prepare it", [
            "We prepare CMA data from the audited and provisional financial statements, discuss the projected turnover and holding levels with the client, and check that the projections are consistent with the past performance of the business and the requirements of the bank. We also prepare the stock statements and certificates that the bank may require during the year.",
        ]),
    ],
    faqs=[
        ("What is the difference between a project report and CMA data?",
         "A project report describes a new project and its viability. CMA data is a standard set of financial statements used mainly to assess working capital and term loan limits for an existing or proposed business. Larger proposals often need both."),
        ("Is CMA data needed for loan renewal?",
         "Most banks require updated CMA data with the audited accounts for the annual renewal of working capital limits."),
        ("How long does it take?",
         "Once the audited or provisional accounts and the client's projections are available, CMA data can usually be prepared within a short period."),
    ],
    related=["project-report", "net-worth-certificate", "accounting-and-bookkeeping", "company-audit"],
),

"net-worth-certificate": dict(
    group="certification", name="Net Worth Certificate",
    title="Net Worth Certificate in Nagercoil for Visa, Education Loan & Tenders",
    desc="Net worth certificates by a Chartered Accountant for visas, education loans, tenders, bank guarantees and other purposes, issued with UDIN, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Net worth certificate",
    lead="A net worth certificate is a statement, certified by a Chartered Accountant, of the assets and liabilities of an individual, family or business and the resulting net worth on a particular date. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, issues net worth certificates for visa applications, education loans, tenders and other purposes.",
    sections=[
        ("Purposes for which it is required", [
            ["student, visitor and other visa applications, to show the financial capacity of the applicant or sponsor;",
             "education loans and other bank loans;",
             "tenders, contracts and registrations with government departments;",
             "bank guarantees, licences and dealership applications."],
        ]),
        ("Documents required", [
            ["bank statements and deposit certificates;",
             "statements of shares, mutual funds and other investments;",
             "title documents of immovable property, and a valuation report where market value is to be stated;",
             "details of vehicles, jewellery and other assets, with supporting evidence;",
             "loan statements and other liabilities;",
             "income-tax returns, where income is also to be certified."],
        ]),
        ("How the certificate is issued", [
            "We examine the documents produced, verify the assets and liabilities against them, and state the basis of valuation used for each asset. Certificates are issued in accordance with the Guidance Note on Reports or Certificates for Special Purposes issued by the Institute of Chartered Accountants of India, and every certificate carries a Unique Document Identification Number (UDIN), which the recipient can verify online.",
        ]),
    ],
    faqs=[
        ("What is a UDIN?",
         "A Unique Document Identification Number generated by the Chartered Accountant on the ICAI portal for every certificate and report signed. Embassies, banks and departments can use it to verify that the certificate is genuine."),
        ("How is property valued in a net worth certificate?",
         "At cost, at the guideline value, or at market value based on a registered valuer's report, depending on the purpose. The basis used is stated in the certificate."),
        ("Can a net worth certificate be issued for a sponsor abroad or in India?",
         "Yes, for an individual or business whose documents we can examine. The certificate is issued as at a specified date."),
    ],
    related=["project-report", "form-15ca-15cb", "income-tax-return-filing", "cma-data"],
),

"company-registration": dict(
    group="company-and-llp", name="Company Registration",
    title="Company Registration in Nagercoil: Private Limited & One Person Company",
    desc="Incorporation of private limited companies and one-person companies through SPICe+, with PAN, TAN, DIN and post-incorporation compliance, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Company registration",
    lead="A company is incorporated by registering it with the Registrar of Companies under the Companies Act, 2013, through the Ministry of Corporate Affairs portal. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, incorporates private limited companies and one-person companies and advises on the compliance that follows.",
    sections=[
        ("Basic requirements", [
            ["a private limited company requires at least two directors and two shareholders; a one-person company has a single member;",
             "at least one director must be resident in India;",
             "there is no minimum paid-up capital requirement;",
             "a registered office in India, with proof of address;",
             "a name that is not identical or too similar to an existing company or trade mark."],
        ]),
        ("The incorporation process", [
            ["digital signature certificates for the proposed directors and subscribers;",
             "reservation of the name and filing of the incorporation application in the integrated SPICe+ form;",
             "electronic memorandum and articles of association;",
             "allotment of Director Identification Numbers, and PAN and TAN of the company, along with the certificate of incorporation;",
             "linked applications for GST registration, EPFO, ESIC and a bank account, where opted for."],
        ]),
        ("After incorporation", [
            ["appointment of the first auditor by the Board within thirty days;",
             "declaration of commencement of business in Form INC-20A within the time allowed;",
             "issue of share certificates and maintenance of statutory registers;",
             "annual compliance: audit, AGM, financial statements and annual return."],
        ]),
    ],
    faqs=[
        ("Private limited company or LLP: which is better?",
         "It depends on the plans for the business. A company is generally preferred where outside investment is expected; an LLP has lighter compliance and no audit requirement below the prescribed limits. We compare the two for the client's circumstances."),
        ("Is a company audit compulsory even if there is no business?",
         "Yes. Every company must have its accounts audited and file its financial statements and annual return each year, even if it has not commenced business."),
        ("Can one person form a company?",
         "Yes, as a one-person company, which has a single member and at least one director."),
    ],
    related=["llp-registration", "roc-annual-filing", "company-audit", "gst-registration"],
),

"llp-registration": dict(
    group="company-and-llp", name="LLP Registration",
    title="LLP Registration in Nagercoil: Limited Liability Partnership & LLP Agreement",
    desc="Incorporation of limited liability partnerships through FiLLiP, LLP agreements, conversion of firms to LLPs and annual LLP filings, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="LLP registration",
    lead="A limited liability partnership (LLP) combines the flexibility of a partnership with the limited liability of a company. It is registered with the Registrar under the Limited Liability Partnership Act, 2008. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, incorporates LLPs, drafts LLP agreements and handles their annual compliance.",
    sections=[
        ("Basic requirements", [
            ["at least two partners, of whom at least two are designated partners;",
             "at least one designated partner must be resident in India;",
             "a registered office in India;",
             "a name that is not identical or too similar to an existing company, LLP or trade mark."],
        ]),
        ("The process", [
            ["digital signature certificates for the designated partners;",
             "reservation of name, and filing of the incorporation form (FiLLiP), which also allots identification numbers to the designated partners;",
             "certificate of incorporation, with PAN and TAN;",
             "filing of the LLP agreement with the Registrar in Form 3 within thirty days of incorporation."],
        ]),
        ("Annual compliance of an LLP", [
            ["Form 11 (annual return): by 30 May;",
             "Form 8 (statement of account and solvency): by 30 October;",
             "audit of accounts where turnover or contribution exceeds the limits in the LLP rules;",
             "income-tax return, and tax audit where applicable."],
        ]),
        ("Conversion of a firm to an LLP", [
            "An existing partnership firm can be converted into an LLP. The conversion can be tax-neutral if the conditions in the income-tax law are satisfied, which we examine before the conversion.",
        ]),
    ],
    faqs=[
        ("Does an LLP need an audit?",
         "Only where its turnover or contribution exceeds the limits prescribed in the LLP rules, or where the LLP agreement requires it. A tax audit may separately apply under the Income-tax Act."),
        ("What is the LLP agreement?",
         "The agreement among the partners setting out their contribution, profit sharing, rights and duties. It must be filed with the Registrar within thirty days of incorporation."),
        ("What happens if LLP forms are filed late?",
         "An additional fee is payable for each day of delay, which can become substantial. Annual filings should therefore be made within the due dates."),
    ],
    related=["company-registration", "roc-annual-filing", "tax-audit", "gst-registration"],
),

"roc-annual-filing": dict(
    group="company-and-llp", name="ROC Annual Filing",
    title="ROC Annual Filing in Nagercoil: AOC-4, MGT-7, LLP Form 8 & 11",
    desc="Annual ROC / MCA filings for companies and LLPs: AOC-4, MGT-7 / MGT-7A, ADT-1, director KYC, DPT-3, MSME-1, LLP Form 8 and Form 11, by B. Thanu Pillai & Co., Nagercoil.",
    h1="ROC annual filing",
    lead="Every company and LLP must file its financial statements and annual return with the Registrar of Companies each year, whether or not it has carried on business. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and files the annual ROC returns of companies and LLPs.",
    sections=[
        ("Annual filings of a company", [
            ["Annual general meeting: within six months of the end of the financial year, and not later than 30 September (the first AGM within nine months of the end of the first financial year);",
             "Form AOC-4: financial statements, within thirty days of the AGM;",
             "Form MGT-7 or MGT-7A (for small companies and one-person companies): annual return, within sixty days of the AGM;",
             "Form ADT-1: intimation of appointment of auditor, within fifteen days of the meeting;",
             "Form DPT-3: return of deposits and outstanding receipts not treated as deposits, by 30 June;",
             "Form MSME-1: half-yearly return of amounts due to micro and small enterprises, where applicable;",
             "Director KYC: now required once every three financial years, with changes in details reported within the time allowed."],
        ]),
        ("Annual filings of an LLP", [
            ["Form 11: annual return, by 30 May;",
             "Form 8: statement of account and solvency, by 30 October."],
        ]),
        ("Consequences of non-filing", [
            "Late filing attracts additional fees for each day of delay. Continued failure to file can lead to penalties, disqualification of directors and, ultimately, the company or LLP being struck off the register. We maintain a calendar of each client's due dates and prepare the filings with the audited accounts.",
        ]),
    ],
    faqs=[
        ("Is ROC filing required if the company had no business during the year?",
         "Yes. The financial statements and annual return must be filed every year, whether or not the company carried on business."),
        ("What is the difference between AOC-4 and MGT-7?",
         "AOC-4 is the filing of the financial statements with the auditor's report. MGT-7 (or MGT-7A for small companies and OPCs) is the annual return giving details of shareholding, directors and meetings."),
        ("How often is director KYC filed now?",
         "From 31 March 2026, director KYC is required once every three financial years, instead of every year, with changes in details reported separately."),
    ],
    related=["company-audit", "company-registration", "llp-registration", "accounting-and-bookkeeping"],
),

"trust-registration": dict(
    group="trusts-and-ngos", name="Trust & NGO Registration (12A / 80G)",
    title="Trust Registration, 12A / 12AB & 80G Approval in Nagercoil | NGO Compliance",
    desc="Formation of trusts and societies, income-tax registration (12A / 12AB) and donor deduction approval (80G), audit, ITR-7, FCRA and CSR compliance, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Trust and NGO registration",
    lead="A charitable or religious trust, society or not-for-profit company is exempt from income tax only if it is registered with the income-tax department and complies with the conditions of the law. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, assists trusts, societies and Section 8 companies with their formation, registration, audit and returns.",
    sections=[
        ("Forming the organisation", [
            ["a public charitable trust, formed by a registered trust deed;",
             "a society registered under the Tamil Nadu Societies Registration Act or the law of the relevant state;",
             "a Section 8 company registered under the Companies Act, 2013."],
            "The choice depends on the objects, the management structure and the funding expected.",
        ]),
        ("Income-tax registration and donor approval", [
            ["registration of the institution for exemption of its income, commonly known as 12A / 12AB registration: a new institution is first granted provisional registration, and applies for regular registration within the time allowed;",
             "approval that allows donors to claim a deduction for their donations, commonly known as 80G approval;",
             "renewal of registration and approval before they expire."],
            "Under the Income-tax Act, 2025 these provisions carry new section numbers, but they are still widely referred to by the earlier ones.",
        ]),
        ("Annual compliance", [
            ["maintenance of accounts and application of income for the objects within the time allowed;",
             "audit of accounts and the audit report in the prescribed form;",
             "the return of income in ITR-7;",
             "the statement of donations received, so that donors receive credit for their deduction;",
             "FCRA accounts and returns for organisations receiving foreign contribution, and CSR reporting where applicable."],
        ]),
    ],
    faqs=[
        ("Is registration of a trust under the Trusts Act enough for tax exemption?",
         "No. Registration of the trust deed creates the trust, but exemption from income tax requires separate registration with the income-tax department and continued compliance with its conditions."),
        ("Can donors claim a deduction for donations to any trust?",
         "Only for donations to institutions that hold a valid approval for donor deduction, and subject to the conditions and limits in the law."),
        ("Does a trust need to get its accounts audited?",
         "A trust claiming exemption must get its accounts audited where its income exceeds the limit prescribed, and furnish the audit report before the return is filed."),
    ],
    related=["income-tax-return-filing", "company-registration", "net-worth-certificate", "income-tax-notice"],
),

"income-tax-notice": dict(
    group="tax-representation", name="Income Tax Notice Reply",
    title="Income Tax Notice Reply in Nagercoil: 143(1), 139(9), 148 & Demand Notices",
    desc="Replies to income-tax notices and intimations: mismatch, defective return, demand, non-filing, scrutiny and reopening notices, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Income tax notice reply",
    lead="An income-tax notice is a communication from the department seeking information, proposing an adjustment or initiating proceedings, and most require a response within a fixed time. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, examines notices, prepares replies and represents clients in the proceedings that follow.",
    sections=[
        ("Common notices", [
            "Proceedings for years up to 2025-26 continue under the Income-tax Act, 1961, and the notices are still commonly known by its section numbers:",
            ["intimation after processing of the return (section 143(1)), which may show a demand or an adjustment;",
             "defective return notice (section 139(9)), requiring the return to be corrected;",
             "notices proposing adjustments for mismatch between the return and the AIS or TDS statements;",
             "notices for non-filing of returns and information campaigns on the compliance portal;",
             "scrutiny notices (section 143(2)) and inquiry notices (section 142(1));",
             "show cause notices before reopening an assessment (section 148A) and reassessment notices (section 148);",
             "demand notices, and notices proposing adjustment of refunds against demands."],
            "Notices issued under the Income-tax Act, 2025 carry new section numbers, but serve the same purposes.",
        ]),
        ("What to do on receiving a notice", [
            ["note the date by which the response is required;",
             "view the complete notice on the e-filing portal, under pending actions;",
             "verify its authenticity using the document identification number;",
             "keep the relevant return, computation, AIS, books of account and bank statements ready;",
             "respond on time, or seek an adjournment with reasons where more time is genuinely needed."],
        ]),
        ("How we assist", [
            ["examination of the notice, the issues raised and the time limits;",
             "reconciliation of the client's records with the information held by the department;",
             "preparation and filing of a documented reply on the portal;",
             "rectification applications, revised or updated returns where appropriate, and representation if the matter proceeds to assessment or appeal."],
        ]),
    ],
    faqs=[
        ("I received an income-tax notice by email. Is it genuine?",
         "Genuine notices are available on the e-filing portal and carry a document identification number that can be verified there. Do not respond to links in emails or messages that ask for passwords or payments."),
        ("What happens if I do not respond to a notice?",
         "The department may complete the proceedings on the basis of the information available to it, raise a demand, and levy penalties. A timely, documented reply is the best way to resolve most notices."),
        ("Can a demand shown in an intimation be corrected?",
         "Where the demand arises from a mistake apparent from the record, such as a TDS credit not given, a rectification application can be filed. Otherwise, an appeal may lie."),
    ],
    related=["scrutiny-assessment", "income-tax-penalty", "income-tax-appeal", "income-tax-return-filing"],
),

"scrutiny-assessment": dict(
    group="tax-representation", name="Scrutiny Assessment & Reassessment",
    title="Income Tax Scrutiny Assessment & Reassessment in Nagercoil | Faceless Assessment",
    desc="Representation in income-tax scrutiny assessments (faceless and jurisdictional) and reassessment / reopening proceedings, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Scrutiny assessment and reassessment",
    lead="A scrutiny assessment is a detailed examination of a return by the income-tax department to verify the income, deductions and losses claimed. Reassessment is the reopening of an earlier year where the department believes that income has escaped assessment. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, represents clients in both.",
    sections=[
        ("Scrutiny assessment", [
            "Returns are selected for scrutiny on the basis of risk parameters or specified criteria. Most scrutiny assessments are conducted in the faceless manner through the National Faceless Assessment Centre, with all communication on the e-filing portal; certain cases remain with the jurisdictional Assessing Officer. Scrutiny may be limited to specific issues or may extend to the whole return.",
        ]),
        ("Reassessment", [
            "Before reopening an assessment, the Assessing Officer is generally required to give the taxpayer an opportunity to show cause why the assessment should not be reopened. The taxpayer's reply, and objections to the grounds of reopening, are an important stage of the proceedings. Time limits for reopening depend on the year and the amount of income alleged to have escaped assessment.",
        ]),
        ("How we represent clients", [
            ["examination of the notice and the issues raised;",
             "compilation of evidence: books of account, bank statements, confirmations and documents supporting each claim;",
             "written submissions on the facts and the law, uploaded within the time allowed;",
             "replies to show cause notices proposing additions, and requests for personal hearing through video conference where needed;",
             "review of the assessment order, and appeal or rectification where it is not in accordance with the law."],
        ]),
    ],
    faqs=[
        ("Does selection for scrutiny mean that I have done something wrong?",
         "No. Selection means the department wishes to verify the return. A complete and well-documented response usually resolves the issues raised."),
        ("Can I meet the officer in a faceless assessment?",
         "Communication is through the portal, but a personal hearing through video conference can be requested where a show cause notice proposes a variation."),
        ("What can be done if the assessment order is wrong?",
         "An appeal can be filed before the CIT(A) / JCIT(A) within the prescribed time, and a stay of demand can be sought pending the appeal."),
    ],
    related=["income-tax-notice", "income-tax-appeal", "income-tax-penalty", "search-and-seizure"],
),

"search-and-seizure": dict(
    group="tax-representation", name="Search, Seizure & Survey",
    title="Income Tax Search, Seizure & Survey Cases in Nagercoil | Block Assessment",
    desc="Assistance in income-tax search, seizure and survey proceedings, and representation in the block assessments and appeals that follow, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Search, seizure and survey cases",
    lead="A search (commonly called a raid) and a survey are among the most serious powers of the income-tax department, used to discover undisclosed income and assets. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, assists clients after search and survey operations and represents them in the assessments and appeals that follow.",
    sections=[
        ("Search and survey", [
            ["A search permits the authorised officers to enter premises, search persons and places, record statements on oath, and seize books, documents, cash, jewellery and other assets.",
             "A survey is carried out at the place of business, to inspect books, verify cash and stock and record statements. Books may be impounded, but assets are not seized."],
            "Statements recorded on oath during these operations are important evidence, and their effect must be considered carefully in the proceedings that follow.",
        ]),
        ("Assessment after a search", [
            "For searches initiated on or after 1 September 2024, the undisclosed income of the block period is assessed in a block assessment. Earlier searches are assessed under the provisions in force when they were initiated. Seized material, statements and the explanation of the taxpayer form the basis of the assessment.",
        ]),
        ("How we assist", [
            ["review of the panchnama, inventories of seized material and statements recorded;",
             "reconciliation of seized documents, cash and assets with the books of account and returns;",
             "returns for the block period and replies to notices;",
             "submissions on the nature of the material and the explanations for it;",
             "penalty proceedings and appeals before the CIT(A) and the Tribunal."],
            "Where the matter involves prosecution or questions requiring counsel, we work with the client's advocate.",
        ]),
    ],
    faqs=[
        ("What is the difference between a search and a survey?",
         "A search permits seizure of assets and documents and can extend to residences. A survey is conducted at the place of business, and while books may be impounded, assets are not seized."),
        ("What is a block assessment?",
         "For searches initiated on or after 1 September 2024, the undisclosed income of the years covered by the search is assessed together for the block period, instead of year by year."),
        ("Can a statement made during a search be retracted?",
         "A retraction may be made, but its effect depends on the circumstances and the evidence. It should be considered carefully with professional advice."),
    ],
    related=["scrutiny-assessment", "income-tax-penalty", "itat-appeal", "income-tax-appeal"],
),

"income-tax-penalty": dict(
    group="tax-representation", name="Income Tax Penalty Proceedings",
    title="Income Tax Penalty in Nagercoil: Under-reporting, Misreporting & Immunity",
    desc="Representation in income-tax penalty proceedings for under-reporting and misreporting of income and other defaults, immunity applications and penalty appeals, by B. Thanu Pillai & Co., Nagercoil.",
    h1="Income tax penalty proceedings",
    lead="Penalty proceedings may follow an assessment in which income has been added, or a default such as failure to get accounts audited or to deduct tax. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, replies to penalty notices and represents clients in penalty proceedings and appeals.",
    sections=[
        ("Common penalties", [
            ["penalty for under-reporting and misreporting of income, commonly known under the earlier Act as section 270A, where the rate depends on whether the case is one of under-reporting or of misreporting;",
             "penalty for failure to get accounts audited or to furnish the tax audit report;",
             "penalties for defaults in TDS and TCS, and for failure to furnish statements and information;",
             "penalties for contravention of the provisions on cash loans, deposits and receipts."],
        ]),
        ("Defending penalty proceedings", [
            "Penalty proceedings are distinct from the assessment, and a penalty does not follow automatically from an addition to income. Whether a penalty is attracted depends on the nature of the addition, the explanation offered and whether it was bona fide, and the specific provisions of the law. In some cases, immunity from penalty may be sought on the conditions prescribed, such as payment of the tax and interest without filing an appeal.",
        ]),
        ("How we assist", [
            ["review of the assessment order and the penalty notice;",
             "advice on whether to seek immunity or contest the penalty;",
             "written submissions on the facts and the law;",
             "appeals against penalty orders before the CIT(A) and the Tribunal."],
        ]),
    ],
    faqs=[
        ("Is a penalty automatic when income is added in assessment?",
         "No. Penalty proceedings are separate, and the taxpayer can show why a penalty is not leviable in the circumstances of the case."),
        ("What is immunity from penalty?",
         "In certain cases of under-reporting, the taxpayer can apply for immunity from penalty and prosecution by paying the tax and interest within the time allowed and not filing an appeal against the assessment. The conditions must be examined in each case."),
        ("Can a penalty order be appealed?",
         "Yes, before the CIT(A) / JCIT(A), and further before the Income Tax Appellate Tribunal."),
    ],
    related=["scrutiny-assessment", "income-tax-appeal", "itat-appeal", "income-tax-notice"],
),

"income-tax-appeal": dict(
    group="tax-representation", name="Income Tax Appeal (CIT(A))",
    title="Income Tax Appeal before CIT(A) in Nagercoil: Form 99 (formerly Form 35)",
    desc="First appeals before the Commissioner (Appeals) / Joint Commissioner (Appeals) in Form 99 (formerly Form 35), stay of demand and appeal hearings, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Income tax appeals before the CIT(A)",
    lead="A taxpayer who disagrees with an assessment order, penalty order or certain other orders can file a first appeal before the Commissioner of Income-tax (Appeals) or the Joint Commissioner (Appeals). B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, drafts and files appeals and represents clients through to the appellate order.",
    sections=[
        ("Filing the appeal", [
            ["the appeal is filed electronically in Form 99 under the Income-tax Rules, 2026 (formerly Form 35), with the statement of facts and grounds of appeal;",
             "strict time limits apply from the date the order is received, and an application for condonation of delay must be made where the appeal is late;",
             "the prescribed fee must be paid, and the tax on the returned income must have been paid before filing."],
        ]),
        ("Stay of demand", [
            "Filing an appeal does not by itself stop recovery of the disputed demand. An application for stay can be made to the Assessing Officer and to higher authorities; under the CBDT's instructions, stay is ordinarily granted on payment of a portion of the disputed demand, subject to the facts of the case.",
        ]),
        ("Hearing of the appeal", [
            "Appeals are largely handled in the faceless manner through the portal. Written submissions, with the supporting evidence and case law, are filed on each ground. Additional evidence can be admitted only in the circumstances permitted by the rules.",
        ]),
        ("How we assist", [
            ["review of the order and advice on the grounds that merit appeal;",
             "drafting of the statement of facts and grounds of appeal;",
             "application for stay of demand;",
             "written submissions and hearings, and advice on further appeal to the Tribunal."],
        ]),
    ],
    faqs=[
        ("What is Form 99?",
         "Form 99 is the form for filing an appeal before the CIT(A) / JCIT(A) under the Income-tax Rules, 2026. It replaces Form 35."),
        ("Is there a time limit to file an appeal?",
         "Yes. The appeal must be filed within the time prescribed from the date of receipt of the order. A delayed appeal can be admitted only if sufficient cause is shown."),
        ("Do I have to pay the disputed demand before the appeal?",
         "Not as a condition for filing, other than the tax on the returned income. To stay recovery during the appeal, the department ordinarily requires payment of a portion of the disputed demand."),
    ],
    related=["itat-appeal", "scrutiny-assessment", "income-tax-penalty", "income-tax-notice"],
),

"itat-appeal": dict(
    group="tax-representation", name="ITAT Appeal",
    title="ITAT Appeal in Nagercoil: Income Tax Appellate Tribunal, Form 115 (formerly 36)",
    desc="Appeals and cross objections before the Income Tax Appellate Tribunal (ITAT) in Form 115 (formerly Form 36), stay petitions and hearings, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Appeals before the Income Tax Appellate Tribunal",
    lead="The Income Tax Appellate Tribunal (ITAT) hears second appeals against orders of the CIT(A) / JCIT(A) and certain other authorities. It is the final fact-finding authority under the Income-tax law; further appeals to the High Court lie only on substantial questions of law. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and argues appeals before the Tribunal.",
    sections=[
        ("Filing an appeal before the Tribunal", [
            ["the appeal is filed in Form 115 under the Income-tax Rules, 2026 (formerly Form 36), with the grounds of appeal, the orders appealed against and the prescribed fee;",
             "it must be filed within the time prescribed from the receipt of the order, with an application for condonation where it is late;",
             "the respondent may file cross objections against the parts of the order that are against it."],
            "Both the taxpayer and the department may appeal to the Tribunal.",
        ]),
        ("Stay of demand", [
            "Where recovery of the disputed demand is not stayed by the department, a stay application can be made to the Tribunal, which may grant stay on conditions for a limited period.",
        ]),
        ("Hearing", [
            "Appeals are heard by a bench of the Tribunal. The authorised representative files a paper book with the documents relied on, and argues the appeal on the facts and the law, including the decisions of the High Courts and the Supreme Court. Hearings may also be conducted by video conference.",
        ]),
        ("How we assist", [
            ["review of the CIT(A) order and advice on the merits of a further appeal;",
             "drafting of grounds, paper books and written submissions;",
             "representation at the hearing;",
             "where a question of law is to be taken to the High Court, assistance to the client's advocate."],
        ]),
    ],
    faqs=[
        ("Can a Chartered Accountant appear before the ITAT?",
         "Yes. Chartered Accountants are recognised as authorised representatives before the Income Tax Appellate Tribunal. Appeals before the High Courts and the Supreme Court are conducted by advocates."),
        ("Which form is used for an ITAT appeal?",
         "Form 115 under the Income-tax Rules, 2026, which replaces Form 36."),
        ("Can new evidence be filed before the Tribunal?",
         "Additional evidence may be admitted by the Tribunal where it is necessary to decide the appeal, on an application showing why it was not filed earlier."),
    ],
    related=["income-tax-appeal", "search-and-seizure", "income-tax-penalty", "scrutiny-assessment"],
),

"gst-notice": dict(
    group="tax-representation", name="GST Notice Reply",
    title="GST Notice Reply in Nagercoil: ASMT-10, DRC-01, Show Cause Notices",
    desc="Replies to GST notices: scrutiny (ASMT-10), show cause notices (DRC-01), intimations (DRC-01A), cancellation notices and adjudication hearings, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST notice reply",
    lead="GST notices range from requests to explain discrepancies in returns to show cause notices demanding tax, interest and penalty. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, examines GST notices, prepares replies and represents clients in the proceedings that follow.",
    sections=[
        ("Common GST notices", [
            ["Form GST ASMT-10: discrepancies found on scrutiny of returns, to which an explanation is filed in Form ASMT-11;",
             "Form GST DRC-01A: intimation of tax ascertained before a show cause notice, allowing payment or objection at that stage;",
             "Form GST DRC-01: show cause notice under section 73 or 74 of the CGST Act (and section 74A for demands relating to financial year 2024-25 onwards), replied to in Form DRC-06;",
             "Form GST REG-17 and REG-31: notices and intimations proposing cancellation or suspension of registration;",
             "notices relating to mismatch of input tax credit, e-way bills, and differences between GSTR-1 and GSTR-3B."],
        ]),
        ("What to do on receiving a notice", [
            ["check the notice on the GST portal, under the notices and orders section;",
             "note the date by which the reply is due and the date of personal hearing;",
             "reconcile the figures in the notice with the returns and the books of account;",
             "file a reply with supporting documents, and attend the hearing."],
            "Where the tax is in fact payable, paying it with interest at an early stage can reduce or avoid penalty, depending on the provision under which the notice is issued.",
        ]),
        ("How we assist", [
            ["examination of the notice and the provision under which it is issued, including the time limits for the demand;",
             "reconciliation and preparation of a documented reply;",
             "representation at personal hearings;",
             "review of the adjudication order, and appeal where appropriate."],
        ]),
    ],
    faqs=[
        ("What is a DRC-01 notice?",
         "Form GST DRC-01 is the summary of a show cause notice proposing a demand of tax, with interest and penalty. The reply is filed in Form DRC-06, usually with a detailed written submission."),
        ("What is ASMT-10?",
         "A notice issued on scrutiny of returns, pointing out discrepancies. The taxpayer can explain the discrepancy or accept it and pay the tax in Form ASMT-11."),
        ("Can I ignore a GST notice if my registration is cancelled?",
         "No. Liability for the period of registration continues, and an order may be passed without hearing the taxpayer if the notice is not answered."),
    ],
    related=["gst-appeal", "gst-audit", "gst-return-filing", "gst-registration"],
),

"gst-appeal": dict(
    group="tax-representation", name="GST Appeal",
    title="GST Appeal in Nagercoil: Appellate Authority & GST Appellate Tribunal (GSTAT)",
    desc="GST appeals before the Appellate Authority (APL-01) and the GST Appellate Tribunal (GSTAT), with pre-deposit and stay of recovery, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST appeals",
    lead="A person aggrieved by a GST order, such as a demand order, a refund rejection or the cancellation of registration, can appeal first to the Appellate Authority and then to the GST Appellate Tribunal (GSTAT). B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, drafts and files GST appeals and represents clients at the hearings.",
    sections=[
        ("First appeal before the Appellate Authority", [
            ["the appeal is filed in Form GST APL-01 on the GST portal, within three months from the date the order is communicated, extendable by one further month for sufficient cause;",
             "a mandatory pre-deposit of the admitted tax and a prescribed percentage of the disputed tax must be paid;",
             "on payment of the pre-deposit, recovery of the balance of the demand is stayed while the appeal is pending."],
        ]),
        ("Appeal before the GST Appellate Tribunal", [
            "Orders of the Appellate Authority can be appealed before the GST Appellate Tribunal (GSTAT), which has a Principal Bench and State Benches. The appeal requires a further pre-deposit of a prescribed percentage of the tax in dispute. The time limits for appeals against older orders were set by special notification, and should be checked for each case.",
        ]),
        ("How we assist", [
            ["review of the order and advice on the grounds of appeal and the pre-deposit;",
             "drafting of the statement of facts and grounds;",
             "filing of the appeal and the pre-deposit on the portal;",
             "written submissions and hearings before the Appellate Authority and the Tribunal."],
            "Writ petitions before the High Court are conducted by advocates; in such matters we assist the client's counsel.",
        ]),
    ],
    faqs=[
        ("What is the time limit for a GST appeal?",
         "Three months from the date the order is communicated for a first appeal, extendable by one month where there is sufficient cause for the delay."),
        ("Is a pre-deposit compulsory?",
         "Yes. A pre-deposit of the admitted tax and a percentage of the disputed tax is a condition for filing a GST appeal, both before the Appellate Authority and before the Tribunal."),
        ("Is the GST Appellate Tribunal functioning?",
         "Yes. The GSTAT has been constituted with a Principal Bench and State Benches, and appeals are filed through its e-filing portal."),
    ],
    related=["gst-notice", "gst-refund", "gst-audit", "itat-appeal"],
),

}
