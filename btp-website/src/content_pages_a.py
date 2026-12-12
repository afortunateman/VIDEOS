# Dedicated service pages, part A: audit, income tax, capital gains, NRI, GST, TDS.
# A section body is a list of blocks: a string is a paragraph, a list is a bulleted list.
# Plain text only. Keep to facts that are settled; see the wording rules in content_groups.py.

PAGES_A = {

"tax-audit": dict(
    group="audit", name="Tax Audit",
    title="Tax Audit in Nagercoil: Section 63 (formerly 44AB), Form 26",
    desc="Tax audit under section 63 of the Income-tax Act, 2025 (formerly section 44AB) and the tax audit report in Form 26 (formerly Forms 3CA / 3CB / 3CD), by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Tax audit",
    lead="A tax audit is an audit of the accounts of a business or profession, carried out by a Chartered Accountant under the Income-tax Act, where turnover or gross receipts exceed the limits prescribed by law. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, conducts tax audits for traders, manufacturers, contractors, professionals, firms, LLPs and companies.",
    sections=[
        ("What a tax audit is", [
            "The tax audit is provided for in section 63 of the Income-tax Act, 2025, which corresponds to section 44AB of the Income-tax Act, 1961. Its purpose is to have the books of account examined by an independent Chartered Accountant, and to report the particulars the income-tax department needs to compute the taxpayer's income correctly.",
            "The auditor's report is furnished in Form 26 under the Income-tax Rules, 2026, which replaces Forms 3CA, 3CB and 3CD for the years governed by the new Act. Audits relating to financial year 2025-26 and earlier years continue in the earlier forms.",
        ]),
        ("Who requires a tax audit", [
            "A tax audit is generally required where:",
            ["the turnover of a business exceeds the limit prescribed in the Act, with a higher limit where cash receipts and payments are within the prescribed proportion;",
             "the gross receipts of a profession exceed the limit prescribed for professionals;",
             "a person eligible for presumptive taxation declares profits lower than the presumptive rate and the total income exceeds the amount not chargeable to tax."],
            "Whether an audit is required depends on the facts of each case, including the nature of the receipts and how income was declared in earlier years. We examine this before the accounts are finalised.",
        ]),
        ("What the tax audit report covers", [
            ["particulars of the business, the books of account maintained and the method of accounting;",
             "reconciliation of turnover with GST returns and other records;",
             "payments that are disallowable, such as payments without deduction of tax at source or delayed payments to employees' funds;",
             "depreciation, loans and deposits accepted and repaid, and payments made in cash;",
             "the tax deduction and collection position, and the quantitative details of goods traded or manufactured where applicable;",
             "losses brought forward and other particulars needed to compute income."],
        ]),
        ("Due date and consequences of delay", [
            "For businesses and professions whose accounts are subject to tax audit, the report is generally due one month before the due date of the return. For assessment year 2026-27 the report is due by 30 September and the return by 31 October, unless extended by the CBDT.",
            "Failure to get the accounts audited, or to furnish the report in time, can attract a penalty. The report must therefore be planned for well before the due date.",
        ]),
        ("How B. Thanu Pillai & Co. conducts the audit", [
            ["review of the books of account and supporting vouchers, in line with the Standards on Auditing and the ICAI Guidance Note on Tax Audit;",
             "reconciliation of turnover, tax credits and AIS information with the books;",
             "discussion of adjustments and disallowances with the client before the report is finalised;",
             "uploading of the report on the income-tax portal for the client's acceptance, followed by the return of income."],
        ]),
    ],
    faqs=[
        ("Which form is used for the tax audit report now?",
         "Form 26 under the Income-tax Rules, 2026, for years governed by the Income-tax Act, 2025. It replaces Forms 3CA, 3CB and 3CD. Audits for financial year 2025-26 and earlier years continue in the earlier forms."),
        ("Is a tax audit the same as a company audit?",
         "No. A company audit is the statutory audit under the Companies Act, 2013, which every company requires. A tax audit is under the Income-tax Act and depends on turnover or receipts. A company may require both, and the tax audit report is then based on the audited financial statements."),
        ("Can a tax audit be done after the return is filed?",
         "The tax audit report has to be furnished before the return of income, because the return is prepared on the basis of the audited accounts and the particulars reported."),
    ],
    related=["company-audit", "gst-audit", "income-tax-return-filing", "fo-trading-tax"],
),

"gst-audit": dict(
    group="audit", name="GST Audit & GSTR-9C",
    title="GST Audit & GSTR-9C Reconciliation in Nagercoil | Chartered Accountants",
    desc="GSTR-9 and GSTR-9C reconciliation, GST compliance reviews, and assistance in GST departmental and special audits, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST audit and annual reconciliation",
    lead="A GST audit is an examination of a registered person's records, returns and tax payments to check that GST has been correctly paid and input tax credit correctly claimed. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares annual returns and reconciliation statements, carries out GST compliance reviews, and assists clients in audits conducted by the GST department.",
    sections=[
        ("Annual return and reconciliation statement (GSTR-9 and GSTR-9C)", [
            "Every regular taxpayer files an annual return in Form GSTR-9, summarising the outward supplies, input tax credit and tax paid for the financial year. Filing GSTR-9 is optional for taxpayers below the turnover limit notified by the Government.",
            "Taxpayers whose aggregate turnover exceeds the notified limit (currently ₹5 crore) must also file a reconciliation statement in Form GSTR-9C, which reconciles the figures in the annual return with the audited financial statements. Since the 2020-21 financial year, GSTR-9C is self-certified by the taxpayer; it was earlier required to be certified by a Chartered Accountant or Cost Accountant. Both forms are due by 31 December following the end of the financial year.",
            "Although certification is no longer required, the reconciliation remains the point at which differences between the books and the returns come to light. We prepare GSTR-9 and GSTR-9C from the books and the returns and advise on the treatment of any differences before filing.",
        ]),
        ("Audits by the GST department", [
            "GST officers may audit the records of a registered person under section 65 of the CGST Act. The audit is preceded by a notice in Form GST ADT-01, and its findings are communicated in Form GST ADT-02. Where tax is found short paid, proceedings for recovery may follow.",
            "In certain cases the department may also direct a special audit under section 66 by a Chartered Accountant or Cost Accountant nominated by the Commissioner.",
            "We assist clients through departmental audits: preparing the records requested, explaining the transactions to the officers, and replying to the observations raised.",
        ]),
        ("GST compliance review", [
            "A voluntary review of GST compliance, which we carry out for clients at intervals agreed with them, covers:",
            ["matching of invoices and returns with the books of account;",
             "eligibility of input tax credit and its matching with GSTR-2B;",
             "reverse charge, e-invoicing and e-way bill compliance;",
             "rates, classification and place of supply of the principal supplies."],
            "Errors identified in such a review can often be corrected in later returns before they become the subject of a notice.",
        ]),
    ],
    faqs=[
        ("Is a GST audit by a Chartered Accountant still compulsory?",
         "The requirement for GST accounts to be audited by a Chartered Accountant or Cost Accountant was removed with effect from the 2020-21 financial year. Taxpayers above the notified turnover now file a self-certified reconciliation statement in GSTR-9C. Departmental audits and special audits continue under the GST law."),
        ("What is the due date for GSTR-9 and GSTR-9C?",
         "31 December following the end of the financial year, unless extended by the Government."),
        ("What happens after a departmental audit?",
         "The findings are communicated in Form GST ADT-02. Where tax is found to be short paid, the taxpayer may pay it voluntarily or the department may issue a show cause notice."),
    ],
    related=["gst-return-filing", "gst-notice", "tax-audit", "company-audit"],
),

"company-audit": dict(
    group="audit", name="Company Audit",
    title="Company Audit & Statutory Audit in Nagercoil | Companies Act, 2013",
    desc="Statutory audit of companies under the Companies Act, 2013, including CARO reporting, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Company audit",
    lead="Every company registered in India, whatever its size or turnover, must have its financial statements audited each year by a Chartered Accountant in practice under the Companies Act, 2013. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, conducts statutory audits of private and public companies, one-person companies and Section 8 companies.",
    sections=[
        ("What a statutory audit is", [
            "The statutory auditor examines the company's books of account and financial statements and reports to the members whether, in the auditor's opinion, the financial statements give a true and fair view of the company's state of affairs and its profit or loss, in accordance with the accounting standards.",
            "The audit is conducted in accordance with the Standards on Auditing issued by the Institute of Chartered Accountants of India. The auditor's report is placed before the members at the annual general meeting and filed with the Registrar of Companies along with the financial statements.",
        ]),
        ("Appointment of the auditor", [
            ["The first auditor of a company is appointed by the Board of Directors within thirty days of incorporation.",
             "Subsequent auditors are appointed by the members at the annual general meeting, ordinarily for a term of five years, and the company informs the Registrar in Form ADT-1.",
             "Rotation of auditors applies to listed companies and certain other classes of companies."],
        ]),
        ("What the auditor reports on", [
            ["the true and fair view of the balance sheet, statement of profit and loss and cash flow statement;",
             "whether proper books of account have been kept, including the audit trail feature of the accounting software;",
             "internal financial controls over financial reporting, where applicable;",
             "the matters specified in the Companies (Auditor's Report) Order, 2020 (CARO), for companies to which it applies;",
             "other matters required by the Companies Act and the rules."],
            "CARO does not apply to one-person companies, small companies and certain private companies that satisfy the conditions in the Order, but the main audit report is required for every company.",
        ]),
        ("How we conduct a company audit", [
            ["planning based on an understanding of the company's business and the risks of material misstatement;",
             "verification of transactions, balances and disclosures, with confirmations where needed;",
             "discussion of observations and adjustments with the management before the accounts are approved;",
             "issue of the audit report with UDIN, and coordination with the tax audit and the ROC filings."],
        ]),
    ],
    faqs=[
        ("Does a small private company need an audit?",
         "Yes. Every company must have its financial statements audited, regardless of turnover or profit. Smaller companies are exempt from some reporting requirements, such as CARO, but not from the audit itself."),
        ("Is the company audit different from the tax audit?",
         "Yes. The company audit is under the Companies Act, 2013 and is required for every company. The tax audit is under the Income-tax Act and depends on turnover. A company that exceeds the tax audit limit requires both."),
        ("When must the audited accounts be filed?",
         "The audited financial statements are adopted at the annual general meeting and filed with the Registrar in Form AOC-4 within thirty days of the meeting."),
    ],
    related=["roc-annual-filing", "tax-audit", "company-registration", "gst-audit"],
),

"income-tax-return-filing": dict(
    group="income-tax", name="Income Tax Return Filing",
    title="Income Tax Return (ITR) Filing in Nagercoil | Chartered Accountants",
    desc="Income-tax return filing for salaried individuals, pensioners, professionals, businesses, firms, LLPs, companies, trusts and NRIs: ITR-1 to ITR-7, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Income tax return filing",
    lead="An income-tax return is the statement of a person's income, deductions and tax for a financial year, filed electronically with the income-tax department. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and files returns for salaried individuals, pensioners, professionals, businesses, firms, LLPs, companies, trusts and non-resident Indians.",
    sections=[
        ("Who must file a return", [
            "A return must be filed where total income exceeds the amount not chargeable to tax, and in certain other cases specified in the law, for example where the person holds assets or signing authority outside India, or where specified high-value transactions have taken place. Companies and firms must file a return every year, whether or not they have income.",
            "Filing a return is also necessary to claim a refund of tax deducted in excess, and to carry forward losses to later years.",
        ]),
        ("ITR forms", [
            ["ITR-1 (Sahaj): resident individuals with income from salary, one house property and other sources, within the prescribed limit;",
             "ITR-2: individuals and HUFs without business or professional income, including those with capital gains or foreign assets;",
             "ITR-3: individuals and HUFs with business or professional income, including F&O traders;",
             "ITR-4 (Sugam): resident individuals, HUFs and firms opting for presumptive taxation;",
             "ITR-5: firms, LLPs, associations of persons and bodies of individuals;",
             "ITR-6: companies;",
             "ITR-7: trusts, institutions and other persons required to file under the exemption provisions."],
        ]),
        ("Due dates for assessment year 2026-27", [
            ["31 July 2026: individuals and HUFs without business or professional income;",
             "31 August 2026: business or professional income not subject to tax audit;",
             "31 October 2026: cases subject to audit;",
             "31 December 2026: belated and revised returns."],
            "These dates may be extended by the CBDT. A return filed after the due date attracts a late fee and interest, and certain losses cannot then be carried forward.",
        ]),
        ("How we prepare the return", [
            ["collection of documents: salary certificates, bank statements, capital gains statements and proof of deductions;",
             "reconciliation with the Annual Information Statement (AIS) and the tax credit statement, so that every item reported to the department is accounted for;",
             "computation of income under both the new and the old tax regime where the choice is available;",
             "filing on the e-filing portal, e-verification, and follow-up of the processing and any refund."],
        ]),
    ],
    faqs=[
        ("What documents are needed to file a return?",
         "Typically PAN and Aadhaar, the salary TDS certificate from the employer, bank statements and interest certificates, capital gains statements from brokers and mutual funds, and proof of deductions claimed. Business and professional clients will also need their books of account."),
        ("Does a return have to be verified after filing?",
         "Yes. A return is treated as filed only when it is verified, electronically or by sending the signed acknowledgement, within thirty days of uploading."),
        ("What if I find a mistake after filing?",
         "A revised return can be filed within the time allowed, and an updated return can be filed later to report income that was omitted, on payment of additional tax."),
    ],
    related=["tax-planning", "capital-gains-tax", "nri-taxation", "income-tax-notice"],
),

"tax-planning": dict(
    group="income-tax", name="Tax Planning",
    title="Tax Planning in Nagercoil for Individuals & Businesses | Chartered Accountants",
    desc="Tax planning for salaried individuals, professionals, HUFs, businesses and companies within the provisions of the Income-tax Act, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Tax planning",
    lead="Tax planning is the arrangement of a person's income, investments and business affairs, within the provisions of the law, so that tax is paid correctly and no more than is due. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, advises individuals, HUFs, professionals, businesses and companies on tax planning as part of their annual compliance.",
    sections=[
        ("What tax planning involves", [
            "Tax planning uses the choices and reliefs the law itself provides: the choice of tax regime, deductions and exemptions, the timing of transactions, and the form in which a business is carried on. It is distinct from tax evasion, and arrangements that lack commercial substance can be disregarded under the anti-avoidance provisions of the Act. Our advice is confined to what the law permits.",
        ]),
        ("For individuals and families", [
            ["choice between the new and the old tax regime based on actual income and deductions;",
             "structuring of salary within the rules for allowances and perquisites;",
             "planning the timing and manner of sale of shares, mutual funds and property, and reinvestment to claim capital gains exemptions;",
             "use of the Hindu Undivided Family as a separate taxpayer where appropriate, and awareness of the clubbing provisions;",
             "tax aspects of gifts, inheritance and family arrangements."],
        ]),
        ("For businesses and professionals", [
            ["choice of structure: proprietorship, partnership, LLP or company;",
             "presumptive taxation compared with regular books, where the taxpayer is eligible;",
             "remuneration and interest to partners and directors within the limits allowed;",
             "depreciation, timing of capital expenditure, and avoidance of disallowances for TDS defaults and cash payments;",
             "advance tax planning to avoid interest."],
        ]),
        ("When to plan", [
            "Tax planning is most effective at the beginning of the financial year or before a major transaction, not at the time of filing the return. We review our clients' positions during the year, alongside the advance tax instalments.",
        ]),
    ],
    faqs=[
        ("Is tax planning legal?",
         "Yes, when it uses the choices, exemptions and deductions that the law provides. Arrangements designed only to avoid tax, without commercial substance, are not tax planning and can be disregarded by the department."),
        ("Which tax regime should I choose?",
         "It depends on your income and the deductions available to you. We compute the tax under both regimes before advising, and the choice can be reviewed each year for salaried taxpayers without business income."),
        ("When is the best time to plan?",
         "At the start of the financial year, or before a significant transaction such as the sale of property or a change in business structure."),
    ],
    related=["income-tax-return-filing", "capital-gains-tax", "company-registration", "nri-taxation"],
),

"capital-gains-tax": dict(
    group="capital-gains-and-investments", name="Capital Gains Tax",
    title="Capital Gains Tax in Nagercoil: Shares, Mutual Funds & Property",
    desc="Computation and filing of capital gains on shares, mutual funds and property, exemptions on reinvestment and capital gains planning, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Capital gains tax",
    lead="Capital gains are the profits or gains arising from the transfer of a capital asset, such as shares, mutual fund units, land, buildings or gold. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, computes capital gains, advises on exemptions and reports the gains correctly in the return of income.",
    sections=[
        ("Short-term and long-term gains", [
            "Gains are classified as short-term or long-term according to the period for which the asset was held before transfer. The holding period differs between listed securities and other assets, and the rate of tax depends on the classification and the type of asset. The law in this area was amended significantly with effect from 23 July 2024, and the date of transfer therefore matters in computing the tax.",
        ]),
        ("Computing the gain", [
            ["full value of consideration, and for land and buildings, the stamp duty value where it is higher than the sale price;",
             "cost of acquisition and improvement, with special rules for grandfathered listed shares and for property acquired long ago or inherited;",
             "expenses of transfer, such as brokerage and legal fees;",
             "set-off of capital losses against capital gains in accordance with the Act."],
        ]),
        ("Exemptions on reinvestment", [
            "The law provides exemption from tax on long-term capital gains that are reinvested, within specified periods and subject to conditions, in a residential house or in specified bonds. These are commonly known by the earlier section numbers 54, 54EC and 54F. Where the amount is not reinvested before the due date of the return, it may be deposited in the Capital Gains Account Scheme to preserve the exemption.",
        ]),
        ("How we assist", [
            ["computation of gains from broker, depository and mutual fund statements;",
             "computation of gains on sale of land and buildings, including inherited property;",
             "advice on reinvestment and the timing of sale before a transaction;",
             "reporting in the appropriate schedule of the return, and TDS credit where tax was deducted by the buyer."],
        ]),
    ],
    faqs=[
        ("Is capital gains tax payable on the sale of inherited property?",
         "Inheritance itself is not taxed, but when the inherited property is sold the gain is taxable. The cost and holding period of the previous owner are taken into account in computing the gain."),
        ("Can I save tax on the sale of land by buying a house?",
         "An exemption is available where long-term capital gains are invested in a residential house in India within the prescribed time and conditions. The amount and conditions depend on the asset sold and the investment made."),
        ("Do I need to report mutual fund redemptions?",
         "Yes. Every redemption or switch is a transfer and must be reported in the return, even where the gain is small or within an exemption limit."),
    ],
    related=["fo-trading-tax", "income-tax-return-filing", "tax-planning", "nri-taxation"],
),

"fo-trading-tax": dict(
    group="capital-gains-and-investments", name="F&O and Intraday Trading Tax",
    title="F&O Trading Tax & Tax Audit for Traders in Nagercoil | Chartered Accountants",
    desc="Taxation of futures and options (F&O) and intraday trading: turnover computation, ITR-3, books of account, tax audit applicability and losses, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="F&O and intraday trading taxation",
    lead="Income from trading in futures and options (F&O) and from intraday trading in shares is taxed as business income, not as capital gains. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, computes trading turnover and income, maintains the books required, examines whether a tax audit applies and files the return for traders.",
    sections=[
        ("How trading income is classified", [
            ["Trading in exchange-traded futures and options is treated as non-speculative business income.",
             "Intraday trading in equity shares, where delivery is not taken, is treated as speculative business income.",
             "Delivery-based purchases and sales of shares held as investments are taxed as capital gains."],
            "Losses from speculative business can be set off only against speculative income, while losses from F&O trading can be set off against other income except salary, and carried forward for a limited number of years if the return is filed in time.",
        ]),
        ("Computing turnover", [
            "Turnover for derivatives trading is not the contract value of the trades. In line with the Guidance Note on Tax Audit issued by the Institute of Chartered Accountants of India, it is generally computed as the aggregate of the favourable and unfavourable differences on each trade, together with the premium received on the sale of options. Turnover so computed determines whether a tax audit is required.",
        ]),
        ("When a tax audit applies", [
            "A tax audit may be required where the trading turnover exceeds the limit prescribed under the Act, or where profits are declared below the presumptive rate in the circumstances specified in the law. The answer depends on the turnover, the other income of the trader and the basis on which income was declared in earlier years. We examine this before the return is filed.",
        ]),
        ("How we assist traders", [
            ["computation of turnover and profit or loss from the broker's statements;",
             "maintenance of books of account and claim of expenses such as brokerage, charges and interest;",
             "tax audit where applicable, and the return in ITR-3;",
             "set-off and carry-forward of losses, and advance tax."],
        ]),
    ],
    faqs=[
        ("Is F&O income taxed as capital gains?",
         "No. Income from exchange-traded futures and options is treated as non-speculative business income and is reported in ITR-3."),
        ("Is a tax audit compulsory if I have an F&O loss?",
         "Not always. It depends on the turnover and on whether, in the circumstances specified in the law, profits lower than the presumptive rate are declared. Each case needs to be examined on its facts."),
        ("Can F&O losses be carried forward?",
         "Yes, for a limited number of years, provided the return is filed by the due date. They can be set off against business income in later years."),
    ],
    related=["tax-audit", "capital-gains-tax", "income-tax-return-filing", "tax-planning"],
),

"nri-taxation": dict(
    group="nri-and-international-taxation", name="NRI Taxation",
    title="NRI Tax Consultants in Nagercoil: NRI Income Tax Returns & Property Sale",
    desc="Residential status, income-tax returns for NRIs, NRI property sale, lower TDS certificates, NRE / NRO interest and repatriation, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="NRI taxation",
    lead="Non-resident Indians are taxed in India only on income that is received in India or that accrues or arises in India, such as rent, interest on NRO deposits, capital gains on property and shares, and salary for services rendered in India. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, acts for NRIs living overseas on their Indian income-tax matters.",
    sections=[
        ("Residential status", [
            "Residential status is determined separately for each financial year, mainly on the basis of the number of days the person was in India during that year and the preceding years. An individual may be resident, resident but not ordinarily resident (RNOR), or non-resident. Status for income-tax is distinct from status under the foreign exchange law (FEMA).",
        ]),
        ("Income-tax returns for NRIs", [
            ["rental income from property in India;",
             "interest on NRO accounts and other Indian deposits (interest on NRE and FCNR deposits is generally exempt while the person is non-resident);",
             "capital gains on sale of property, shares and mutual funds in India;",
             "claim of refund where tax has been deducted at higher rates than the actual liability;",
             "relief under the applicable tax treaty."],
        ]),
        ("Sale of property by an NRI", [
            "When a non-resident sells property in India, the buyer must deduct tax at source on the capital gains, at the rates applicable to non-residents, and the buyer needs a TAN to do so. Where the actual tax liability is lower, an application can be made for a certificate permitting lower deduction. The sale proceeds may be remitted abroad subject to FEMA and the remittance procedures, including Forms 145 and 146 (formerly 15CA and 15CB).",
        ]),
        ("How we assist NRIs", [
            ["determination of residential status for each year;",
             "returns, refunds and replies to notices, handled remotely by email and telephone;",
             "computation of capital gains and lower deduction certificate applications on property sales;",
             "remittance certification and advice on returning to India."],
        ]),
    ],
    faqs=[
        ("Does an NRI need to file a return in India?",
         "A return is required where the NRI's total income in India exceeds the amount not chargeable to tax. It is also needed to claim a refund of excess tax deducted, or to carry forward capital losses."),
        ("Is interest on NRE deposits taxable?",
         "Interest on NRE accounts is generally exempt while the depositor is non-resident under the foreign exchange law. Interest on NRO accounts is taxable in India."),
        ("Can you assist NRIs who are abroad?",
         "Yes. Most of the work, including returns, remittance certificates and replies to notices, is carried out electronically, and documents can be shared by email."),
    ],
    related=["dtaa-foreign-tax-credit", "form-15ca-15cb", "capital-gains-tax", "income-tax-return-filing"],
),

"dtaa-foreign-tax-credit": dict(
    group="nri-and-international-taxation", name="DTAA, Foreign Tax Credit & Foreign Assets",
    title="DTAA Relief, Foreign Tax Credit & Foreign Assets Disclosure in Nagercoil",
    desc="Relief under Double Taxation Avoidance Agreements, foreign tax credit, Tax Residency Certificates and disclosure of foreign assets (Schedule FA), by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="DTAA, foreign tax credit and foreign assets",
    lead="Where the same income is taxable in India and in another country, India's Double Taxation Avoidance Agreements (DTAAs) and the foreign tax credit rules prevent it from being taxed twice. Residents with foreign assets must also disclose them in their return. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, advises NRIs and residents with foreign income on treaty relief, credit and disclosure.",
    sections=[
        ("Double Taxation Avoidance Agreements", [
            "India has entered into tax treaties with a large number of countries. A treaty allocates the right to tax different kinds of income between the two countries, may limit the rate of tax on dividends, interest, royalties and fees, and provides tie-breaker rules where a person is resident in both countries. A non-resident may apply the treaty where it is more beneficial than the Act.",
            "To claim treaty benefits, a non-resident generally needs a Tax Residency Certificate (TRC) from the tax authority of the country of residence, along with the prescribed particulars.",
        ]),
        ("Foreign tax credit", [
            "A resident who has paid tax in another country on income that is also taxed in India can claim credit for the foreign tax against the Indian tax on that income, within the limits in the treaty and the rules. The claim requires a statement in the prescribed form (Form 67 under the earlier rules) and proof of the foreign tax paid, furnished within the time prescribed.",
        ]),
        ("Disclosure of foreign assets (Schedule FA)", [
            "A resident must report in the return all foreign assets held during the relevant period, including foreign bank accounts, shares and securities, property, financial interests and signing authority in foreign accounts, even where those assets produce no income. Residents with foreign assets cannot use ITR-1 or ITR-4. Failure to disclose foreign assets can attract significant penalties under the Black Money (Undisclosed Foreign Income and Assets) and Imposition of Tax Act, 2015.",
        ]),
        ("How we assist", [
            ["determination of residence and the applicable treaty provisions;",
             "computation of foreign tax credit and preparation of the supporting statement;",
             "preparation of Schedule FA and the foreign income schedules from bank and brokerage statements;",
             "advice to employees with foreign ESOPs and RSUs and to returning NRIs."],
        ]),
    ],
    faqs=[
        ("I am resident in India and own shares of my foreign employer. Must I disclose them?",
         "Yes. Foreign shares, including ESOPs and RSUs, must be reported in Schedule FA of the return of a resident, whether or not any income arose from them during the year."),
        ("How do I avoid being taxed twice on the same income?",
         "Through the relief provided in the tax treaty between India and the other country and, for residents, by claiming foreign tax credit in the Indian return with the prescribed statement and proof of payment."),
        ("Do I need a Tax Residency Certificate?",
         "A non-resident claiming the benefit of a tax treaty in India generally needs a TRC from the country of residence."),
    ],
    related=["nri-taxation", "form-15ca-15cb", "income-tax-return-filing", "capital-gains-tax"],
),

"form-15ca-15cb": dict(
    group="nri-and-international-taxation", name="Forms 145 & 146 (15CA / 15CB)",
    title="Form 15CA / 15CB (Forms 145 / 146) in Nagercoil | CA Certificate for Remittance",
    desc="Chartered Accountant's certificate in Form 146 (formerly 15CB) and remitter's declaration in Form 145 (formerly 15CA) for foreign remittances, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="Forms 145 and 146 (formerly 15CA and 15CB)",
    lead="Before money is remitted to a non-resident, the remitter generally has to furnish a declaration of the remittance, and in certain cases a certificate from a Chartered Accountant on the tax to be deducted. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, examines remittances and issues the Chartered Accountant's certificate.",
    sections=[
        ("The forms", [
            ["Form 145 (formerly Form 15CA): the declaration by the person making the remittance, furnished online on the income-tax portal;",
             "Form 146 (formerly Form 15CB): the certificate of a Chartered Accountant on the nature of the payment, its taxability in India, the applicable treaty and the rate of tax to be deducted."],
            "The forms were renumbered by the Income-tax Rules, 2026. Banks generally require the acknowledgement of these forms before processing the remittance.",
        ]),
        ("When a Chartered Accountant's certificate is needed", [
            "Whether Form 146 is required depends on the nature and amount of the payment and whether it is chargeable to tax in India. Certain categories of remittance are exempt from the requirement altogether, while for others an order or certificate from the Assessing Officer may be obtained instead. We examine the remittance and advise which parts of the forms apply.",
        ]),
        ("Common situations", [
            ["NRIs remitting sale proceeds of property or balances in NRO accounts abroad;",
             "payments to foreign vendors for services, software, royalty or commission;",
             "interest and loan repayments to non-residents;",
             "education and gift remittances, where the forms apply."],
        ]),
        ("What we examine", [
            ["the nature of the payment and whether it is income chargeable to tax in India;",
             "the applicable tax treaty, and the recipient's Tax Residency Certificate and other particulars;",
             "the rate of tax to be deducted and whether it has been deducted and paid;",
             "for NRIs, the source of the funds and the tax paid on them."],
        ]),
    ],
    faqs=[
        ("Are Forms 15CA and 15CB still used?",
         "For remittances governed by the Income-tax Rules, 2026, they have been renumbered as Form 145 (declaration by the remitter) and Form 146 (Chartered Accountant's certificate). The substance of the requirement is similar."),
        ("Is a CA certificate needed for every foreign remittance?",
         "No. It depends on the nature and amount of the payment and its taxability in India. Some remittances are exempt from the forms altogether."),
        ("Can an NRI repatriate the proceeds of a property sale?",
         "Yes, subject to the limits and conditions under FEMA and the remittance forms, after the tax on the capital gains has been paid or deducted."),
    ],
    related=["nri-taxation", "dtaa-foreign-tax-credit", "net-worth-certificate", "tds-return-filing"],
),

"gst-registration": dict(
    group="gst", name="GST Registration",
    title="GST Registration in Nagercoil: New Registration, Amendment & Cancellation",
    desc="New GST registration, amendment, cancellation and revocation of cancellation, for traders, manufacturers, service providers and e-commerce sellers, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST registration",
    lead="GST registration gives a business a GSTIN, allowing it to collect tax on its supplies and claim input tax credit on its purchases. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, handles new registrations, amendments, cancellations and revocations on the GST portal.",
    sections=[
        ("Who must register", [
            "Registration is required when a supplier's aggregate turnover, computed on an all-India basis for the same PAN, exceeds the threshold:",
            ["in Tamil Nadu and most other states, ₹40 lakh for persons exclusively supplying goods, and ₹20 lakh for suppliers of services or of both goods and services;",
             "lower thresholds apply in certain special category states."],
            "Registration is compulsory regardless of turnover in certain cases, including inter-state taxable supplies of goods, persons liable to pay tax under reverse charge, casual taxable persons and, subject to the relaxations notified, sellers through e-commerce operators. A person below the threshold may also register voluntarily.",
        ]),
        ("Documents commonly required", [
            ["PAN of the business, and PAN and Aadhaar of the proprietor, partners or directors;",
             "photographs of the proprietor, partners or directors;",
             "proof of the principal place of business: ownership document, rent agreement or consent letter, with a recent utility bill;",
             "bank account details;",
             "constitution documents: partnership deed, LLP agreement or certificate of incorporation."],
        ]),
        ("The process", [
            "The application is filed online in Form GST REG-01 and authenticated through Aadhaar. The proper officer may seek clarification or conduct a physical verification of the premises before approving the application and issuing the registration certificate in Form GST REG-06.",
        ]),
        ("Amendment, cancellation and revocation", [
            ["amendment of core and non-core fields, such as the address, partners or additional places of business;",
             "cancellation on closure or transfer of the business, or where turnover falls below the threshold;",
             "replies to notices proposing cancellation, and applications for revocation where registration has been cancelled."],
        ]),
    ],
    faqs=[
        ("What is the GST registration threshold in Tamil Nadu?",
         "₹40 lakh of aggregate turnover for persons exclusively supplying goods, and ₹20 lakh for suppliers of services or of both goods and services, subject to the cases where registration is compulsory regardless of turnover."),
        ("Can I register for GST voluntarily?",
         "Yes. A business below the threshold may register voluntarily, for example to claim input tax credit or to supply to registered businesses. It must then comply with all the requirements of a registered person."),
        ("My GST registration was cancelled. Can it be restored?",
         "An application for revocation can be filed within the time allowed, after filing the pending returns and paying the tax, interest and late fees due."),
    ],
    related=["gst-return-filing", "company-registration", "gst-notice", "gst-refund"],
),

"gst-return-filing": dict(
    group="gst", name="GST Return Filing",
    title="GST Return Filing in Nagercoil: GSTR-1, GSTR-3B, QRMP & GSTR-9",
    desc="Monthly and quarterly GST returns: GSTR-1, GSTR-3B, QRMP, CMP-08, GSTR-4 and GSTR-9, with GSTR-2B reconciliation, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST return filing",
    lead="Every registered person must file GST returns reporting outward supplies, input tax credit and tax paid. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and files GST returns for monthly filers, quarterly (QRMP) filers and composition taxpayers, with reconciliation of input tax credit.",
    sections=[
        ("Principal returns and due dates", [
            ["GSTR-1 (statement of outward supplies): 11th of the following month for monthly filers; 13th of the month after the quarter under QRMP, with the optional Invoice Furnishing Facility in the first two months;",
             "GSTR-3B (summary return and payment of tax): 20th of the following month for monthly filers; 22nd of the month after the quarter for QRMP filers in Tamil Nadu and the other states in that group;",
             "CMP-08 (composition taxpayers): 18th of the month after the quarter, with the annual return GSTR-4 by 30 April;",
             "GSTR-9 annual return and GSTR-9C reconciliation statement: 31 December following the financial year."],
            "Due dates may be extended by notification. Late filing attracts late fees, and interest is payable on tax paid late.",
        ]),
        ("Input tax credit reconciliation", [
            "Input tax credit can be claimed only on invoices that the supplier has reported and that appear in the recipient's GSTR-2B, and only where the other conditions of the law are met. Each month we reconcile the purchase register with GSTR-2B, follow up suppliers who have not reported invoices, and claim credit accordingly.",
        ]),
        ("How we file returns", [
            ["collection of sales and purchase data each month, from the client's accounting software or records;",
             "preparation of GSTR-1 and verification of e-invoices and e-way bills where applicable;",
             "GSTR-2B reconciliation and computation of tax payable after credit;",
             "filing of GSTR-3B and payment, followed by the annual return at the year-end."],
        ]),
    ],
    faqs=[
        ("What is the QRMP scheme?",
         "The Quarterly Return Monthly Payment scheme allows taxpayers with aggregate turnover up to the notified limit to file GSTR-1 and GSTR-3B quarterly, while paying tax monthly."),
        ("What happens if a GST return is filed late?",
         "A late fee is payable for each day of delay, subject to the prescribed maximum, along with interest on tax paid late. Continued non-filing can lead to cancellation of registration."),
        ("Why does my input tax credit not match GSTR-2B?",
         "Usually because a supplier has not reported the invoice, has reported it in a later period or has reported it incorrectly. We reconcile the differences and follow up with suppliers."),
    ],
    related=["gst-registration", "gst-audit", "gst-refund", "gst-notice"],
),

"gst-refund": dict(
    group="gst", name="GST Refund",
    title="GST Refund in Nagercoil: Export Refunds, Inverted Duty & Excess Cash",
    desc="GST refund claims for exports and zero-rated supplies, inverted duty structure, excess cash ledger balance, LUT filing and refund deficiency replies, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="GST refund",
    lead="A GST refund is the repayment of tax, credit or cash balance to a registered person where the law allows it, most often to exporters and to businesses whose input tax rate is higher than the rate on their output. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and follows up refund claims on the GST portal.",
    sections=[
        ("Common types of refund", [
            ["exports of goods or services, and supplies to SEZ units, made without payment of tax under a Letter of Undertaking: refund of unutilised input tax credit;",
             "exports made with payment of integrated tax: refund of the tax paid;",
             "accumulated credit due to an inverted duty structure, where the tax rate on inputs is higher than on outputs;",
             "excess balance in the electronic cash ledger;",
             "tax paid on a supply that was subsequently cancelled or not made."],
        ]),
        ("The process", [
            "A refund claim is generally filed online in Form GST RFD-01 within two years from the relevant date, with a statement of invoices and other supporting documents. The officer may issue a deficiency memo or a notice proposing rejection, to which a reply is filed. For zero-rated supplies, a provisional refund of a large part of the claim may be granted pending final verification. Refunds of integrated tax paid on exports of goods are generally processed on the basis of the shipping bills.",
        ]),
        ("How we assist", [
            ["annual filing of the Letter of Undertaking (LUT) for exporters;",
             "computation of the refund in accordance with the prescribed formula;",
             "preparation and filing of the claim with the required statements;",
             "replies to deficiency memos and notices, and appeals against rejection orders."],
        ]),
    ],
    faqs=[
        ("What is the time limit for a GST refund claim?",
         "Generally two years from the relevant date, which depends on the type of refund, for example the date of export or the due date of the return for the period."),
        ("What is an LUT?",
         "A Letter of Undertaking allows an exporter to export goods or services without paying integrated tax, and to claim a refund of the input tax credit instead. It is filed online for each financial year."),
        ("My refund claim was rejected. What can I do?",
         "An appeal can be filed before the Appellate Authority within the prescribed time. We review the order and the grounds of rejection before advising."),
    ],
    related=["gst-return-filing", "gst-appeal", "gst-registration", "gst-notice"],
),

"tds-return-filing": dict(
    group="tds-tcs-and-payroll", name="TDS Return Filing",
    title="TDS Return Filing in Nagercoil: Forms 138, 140, 144 (24Q, 26Q, 27Q)",
    desc="Quarterly TDS and TCS returns in Forms 138, 140, 144 and 143 (formerly 24Q, 26Q, 27Q and 27EQ), TDS certificates, corrections and TRACES defaults, by B. Thanu Pillai & Co., Chartered Accountants, Nagercoil.",
    h1="TDS return filing",
    lead="A person who deducts tax at source must deposit it with the Government and file a quarterly statement giving the details of each payment and deduction, so that the payee receives credit for the tax. B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, prepares and files TDS and TCS statements, issues certificates and resolves defaults.",
    sections=[
        ("The quarterly statements", [
            ["Form 138 (formerly Form 24Q): tax deducted from salaries;",
             "Form 140 (formerly Form 26Q): tax deducted from other payments to residents, such as contract payments, professional fees, rent, commission and interest;",
             "Form 144 (formerly Form 27Q): tax deducted from payments to non-residents;",
             "Form 143 (formerly Form 27EQ): tax collected at source."],
            "The forms were renumbered by the Income-tax Rules, 2026. Statements for earlier periods continue in the earlier forms.",
        ]),
        ("Due dates", [
            "Tax deducted is generally deposited by the 7th of the following month (for March, by 30 April). The quarterly statements are generally due by 31 July, 31 October, 31 January and 31 May for the quarters ending June, September, December and March respectively. A late fee applies for each day of delay, and a penalty may be levied in certain cases.",
        ]),
        ("TDS certificates", [
            "After the statement is processed, certificates are downloaded from TRACES and issued to the payees: Form 130 (formerly Form 16) to employees, annually, and Form 131 (formerly Form 16A) to other payees, quarterly.",
        ]),
        ("How we assist", [
            ["TAN registration and verification of PAN of the payees;",
             "computation of tax to be deducted at the correct rates, including lower deduction certificates;",
             "preparation and filing of statements and issue of certificates;",
             "correction statements, and resolution of short payment, short deduction and late filing defaults on TRACES."],
        ]),
    ],
    faqs=[
        ("What is Form 138?",
         "Form 138 is the quarterly statement of tax deducted from salaries under the Income-tax Rules, 2026. It replaces Form 24Q."),
        ("My deductee is not getting TDS credit. What is the reason?",
         "Usually an incorrect PAN, an error in the challan details, or a statement that has not been filed or processed. A correction statement filed on TRACES generally resolves it."),
        ("What is the penalty for late filing of TDS returns?",
         "A late fee is payable for each day of delay, up to the amount of tax deducted, and a penalty may be levied in certain cases. Interest is separately payable on late deduction or deposit."),
    ],
    related=["income-tax-return-filing", "form-15ca-15cb", "income-tax-notice", "gst-return-filing"],
),

}
