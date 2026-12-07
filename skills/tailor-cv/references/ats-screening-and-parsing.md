# ATS screening and CV parsing

Read this before drafting a vacancy-specific CV or reviewing one for ATS readability. Add the findings to the existing requirement map and evidence ledger. Use the employer's actual instructions over generic ATS advice.

## Identify the screening risks

| What to check | Evidence | Action |
| --- | --- | --- |
| Published eligibility gate | Exact employer or attributable ATS posting. Look for required, must, current, minimum, or eligible. | Record the condition, timing, candidate evidence, and outcome. Use meets, apparent mismatch, unknown, or employer conflict. Escalate a material mismatch even when technical fit is good. |
| Screening question or rejection rule | Candidate-supplied question, public employer instructions, or attributable source for the exact requisition. | Record the question and confirm its effect separately. Keep form interactions out of this workflow. |
| Required capability or differentiator | Vacancy qualifications and responsibilities. | Map to evidence and show level. A required technical skill such as basic Java merits visibility and honest assessment. A requirement in a listing alone does not establish an automated filter. |
| Logistics | Public format instructions, location and work pattern, duration, hours, start date, or work authorization where stated. | State conflicts or unknowns that could change eligibility. Verify availability separately. Use employer file type or size instructions when verified. |

- Look for final-year enrollment, degree field and status, graduation window, student status at start, work authorization or sponsorship, location or attendance, hours, duration, language level, and minimum experience when relevant. Compare timing against the employer's exact wording. Current enrollment and expected graduation can answer different eligibility questions.
- Use the employer-linked listing to investigate contradictions. Report both versions when unresolved and ask for the minimum missing candidate fact. Confirm an exception with explicit employer evidence. A referral or a similar listing is insufficient.
- Check parsing, candidate search or matching, and rules acting on application answers separately. A vendor's feature list does not establish a particular requisition's settings. Avoid universal pass thresholds, rejection percentages, and invented ATS scores.

## Map vacancy language to proof

For each meaningful requirement, record the employer's phrase, the supporting evidence and its scope, the term decision, the planned location, and what should appear in extracted text. Reuse the requirement map rather than creating a parallel scorecard.

| Term decision | Example and placement |
| --- | --- |
| Supported exact term | A posting asks for Java. Verified coursework supports **Java (coursework)** in skills and a concrete example under Education. |
| Supported equivalent | If a Flask project verifies REST endpoints, use **Flask REST API**. If it only verifies HTTP endpoints, use **Flask HTTP endpoints**. |
| Supported but missing | Tests and the workflow configuration establish CI. Add **GitHub Actions (CI)** with a concrete project detail. Claim continuous delivery only if the evidence supports it. |
| Unsupported | The vacancy mentions Kubernetes and the project uses Docker only. Keep Docker where relevant and record Kubernetes as a gap. |
| Potentially misleading | The vacancy says LLM evaluation and the candidate wrote heuristic prompt scoring. Use **heuristic prompt scoring** and omit the LLM evaluation phrase from the CV. |

- Prefer exact terms when they express verified work. Use a common expansion and acronym together once when useful, such as **retrieval-augmented generation (RAG)**. Preserve significant punctuation in names such as **C++**, **C#**, **.NET**, and **Node.js**.
- Give high-priority terms readable context in the profile, skills, coursework or a project bullet. Use visible text, concrete evidence, and natural repetition only. A keyword hit does not establish proficiency or remedy a gate.
- Record a meaningful gap or transferable skill in the fit notes when the evidence falls short. Keep employer products and technologies out of the skills list until candidate use is verified.

## Check the exported CV as a parser input

1. Confirm any publicly stated file type and size limits. Deliver the requested PDF and editable source by default. If the employer requires another format, produce and check that format. Record material unverified constraints.
2. Preserve the approved layout. For new designs favor standard headings, single-column flow and selectable contact details in ordinary body paragraphs. The centered name block can look like a header while remaining in the document body. When actual Word headers or footers, text boxes, columns, tables, icons or scan-only text cause parsing issues, fix the smallest affected area and recheck appearance. Flag any material tradeoff.
3. Extract text from the delivered binary and read it in order. Check name and contact details, degree and school, role or project titles, dates and time windows, section labels, and each selected high-priority term in context. Look for split words, lost punctuation, glyph corruption, and details associated with the wrong entry. Use a second local extractor to investigate anomalies.
4. Fix confirmed issues at the editable source, re-export and repeat the affected checks. A shorter visible link label can repair a parser split while preserving the destination. Keep files local and avoid third-party CV scanners that require private documents.
5. In the delivery notes, mention the material screening risk, the supported terms that changed the CV, and what actually passed extraction. State any format issue that remains. Local extractability leaves employer configuration, ranking and portal acceptance unverified.

## Vendor documentation for specific questions

Recheck these official examples when relevant. The employer's guidance and exact vacancy determine what can be concluded.

- Greenhouse documents [application-answer auto-reject rules](https://support.greenhouse.io/hc/en-us/articles/360000653472-Auto-reject), [Talent Matching](https://support.greenhouse.io/hc/en-us/articles/41396009937307-Talent-Matching), and [resume parsing failure modes](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) separately.
- [SAP SuccessFactors documentation](https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/configuring-questions-on-requisitions?locale=en-US%2Cen-US) distinguishes required questions from disqualifiers. Configurability in SuccessFactors does not establish which platform features are used for a SmartRecruiters posting.
