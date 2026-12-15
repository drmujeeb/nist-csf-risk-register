# Northstar Medical Group: NIST CSF 2.0 Risk Register

**Mujeeb Balogun** · Healthcare GRC case study · Assessed Nov 19, 2026 · Revised Dec 15, 2026

> This is a point-in-time assessment. Statuses and target dates are as of Nov 26, 2026, and the remediations were planned, not carried out.

A baseline cybersecurity risk assessment of the identity environment at Northstar Medical Group, a fictional healthcare company. It is mapped to the **NIST Cybersecurity Framework (CSF) 2.0** and the **HIPAA Security Rule**. It follows on from my [Active Directory rebuild](https://github.com/drmujeeb/active-directory-iam-lab) of the same environment. Out of the nine risks, five are gaps I observed in that lab, one combines a lab gap with the scenario, and three come from the training scenario's description of Northstar.

In CSF terms, this register is the output of **Organizational Profile step 4**: "Analyze the gaps between the Current and Target Profiles, and create an action plan."

**Skills:** risk identification · likelihood × impact scoring · NIST CSF 2.0 mapping (Functions, Profiles, Tiers) · HIPAA Security Rule mapping · risk treatment, including acceptance · remediation planning · Excel (formulas, conditional formatting) · Python

![Risk heat map: inherent risk today and target residual risk after treatment](assets/risk-heat-map.png)

## Files

| File | Contents |
|---|---|
| [`Northstar_NIST_CSF_Risk_Register.csv`](Northstar_NIST_CSF_Risk_Register.csv) | The full register as a spreadsheet: 24 columns, one row per risk |
| [`Northstar_Risk_Heat_Map.xlsx`](Northstar_Risk_Heat_Map.xlsx) | Excel version: the register with live formulas, and a heat map that redraws itself when a score changes |
| [`assets/risk-heat-map.png`](assets/risk-heat-map.png) | Inherent vs target residual heat map |
| [`scripts/make_heatmap.py`](scripts/make_heatmap.py) | Rebuilds the heat map image from the CSV |

## Reproducing the heat map

The heat map is reproducible two ways, and both apply the same rules as the Scoring method section below.

- **In Excel:** open `Northstar_Risk_Heat_Map.xlsx` and change any likelihood or impact on the Register sheet. Scores, ratings and both heat map grids update on their own. The Settings sheet holds the band thresholds and the impact-5 floor. Needs Excel 2019, 2021 or Microsoft 365.
- **In Python:** edit the scores in the CSV, then run `python scripts/make_heatmap.py` (needs matplotlib). It redraws `assets/risk-heat-map.png`.

## Current state: Tier and Profile

**Tier.** Northstar is currently at **Tier 1 (Partial)**. The CSF describes Tier 1 as risk management done "on an irregular, case-by-case basis," with an organization "generally unaware of the cybersecurity risks associated with its suppliers." That matches the lab and the scenario: accounts disabled inconsistently, no written policy, and an outgoing MSP whose access nobody inventoried. The target is **Tier 3 (Repeatable)**: practices "formally approved and expressed as policy" and reviewed regularly. A higher target is justified because the CSF encourages moving up "when risks or mandates are greater," and HIPAA is that kind of mandate for ePHI.

**Profile.** Current and Target ratings for the outcomes this register covers. Scale: 0 = not in place, 1 = partly, 2 = mostly, 3 = fully. The gaps are the action plan in the risk register below.

| CSF outcome | Current | Target | Gap | Closed by |
|---|---|---|---|---|
| GV.SC-05 Supply chain requirements in contracts | 0 | 3 | 3 | RSK-004 |
| GV.SC-10 Provisions for after a supplier relationship ends | 0 | 3 | 3 | RSK-004 |
| ID.AM-08 Assets managed through their life cycles | 0 | 3 | 3 | RSK-009 |
| PR.AA-01 Identities and credentials managed | 1 | 3 | 2 | RSK-001, RSK-007 |
| PR.AA-05 Least privilege, reviewed | 1 | 3 | 2 | RSK-003, RSK-007 |
| PR.AT-01 Awareness and training | 0 | 3 | 3 | RSK-006 |
| PR.DS-11 Backups created, protected, maintained and tested | 0 | 3 | 3 | RSK-002 |
| PR.IR-03 Resilience mechanisms implemented | 0 | 3 | 3 | RSK-002 |
| DE.CM-03 Personnel activity and technology usage monitored | 1 | 3 | 2 | RSK-005 |
| RS.MA-01 Incident response plan executed | 0 | 3 | 3 | RSK-008 |
| RC.RP-01 Recovery portion of the plan executed | 0 | 3 | 3 | RSK-008 |

Ratings reflect my judgment of the lab and the scenario. The PR.AA-05 Current rating of 1 credits the role-based groups and OUs I built in the AD lab.

## Coverage across the six Functions

The CSF says the Functions "should be addressed concurrently," so the register covers all six.

| Function | Primary mappings | Also covered by secondary mappings |
|---|---|---|
| Govern | RSK-004 | RSK-001 (GV.RR-04), RSK-004 (GV.SC-04, GV.SC-05) |
| Identify | RSK-009 | |
| Protect | RSK-001, RSK-002, RSK-003, RSK-006, RSK-007 | RSK-005 (PR.PS-04), RSK-009 (PR.PS-02) |
| Detect | RSK-005 | RSK-004 (DE.CM-06) |
| Respond | RSK-008 | RSK-008 (RS.CO-02) |
| Recover | | RSK-008 (RC.RP-01) |

Protect still holds most risks, which is expected for an identity-focused assessment.

## Scoring method

Each risk is scored **Likelihood × Impact**, both on a 1–5 scale. This is a standardized, documented method, as GV.RM-06 asks: "A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established and communicated."

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Negligible |
| 2 | Unlikely | Minor |
| 3 | Moderate | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe (ePHI breach or clinic-wide outage) |

| Rating | Score | Required response |
|---|---|---|
| Critical | 20–25 | Remediate within 15 days; report to the Director of IT |
| High | 15–19 | Remediate within 30–45 days |
| Moderate | 8–14 | Remediate within 60 days, or accept with the Director of IT's documented approval |
| Low | 1–7 | Accept and monitor through routine reviews |

**Impact-5 floor.** Any risk with an impact of 5 is rated at least **Moderate**, whatever its score. An impact of 5 here means an ePHI breach or a clinic-wide outage, so it should never drop to "accept and monitor" without someone signing for it. A risk held at Moderate by this rule is not reopened for more remediation. It needs the Director of IT's documented acceptance and a quarterly review. This rule is Northstar's risk tolerance statement (GV.RM-02) written into the scoring. It applies to RSK-001 and RSK-004, whose residual scores of 5 would otherwise be Low; the heat map marks the affected cell "floor".

**Inherent risk** is the risk with today's controls. **Target residual risk** is the expected risk once the treatment is complete; none of the remediations have been carried out yet. Each residual score states which factor changes and why: most controls lower likelihood, and impact only falls where a control limits the damage.

**Basis** shows where each risk comes from: *observed in lab* (seen in the MJ-DC1 environment), *scenario assumption* (taken from the training scenario's description of Northstar), or both.

## Risk register summary

| ID | Risk | CSF 2.0 | Inherent | Treatment | Target residual | Target date |
|---|---|---|---|---|---|---|
| [RSK-001](#rsk-001) | Active Directory user accounts | PR.AA-01 | **20** Critical | Mitigate | **5** Moderate\* | Dec 4, 2026 |
| [RSK-002](#rsk-002) | Domain controller MJ-DC1 | PR.IR-03 | **15** High | Mitigate | **4** Low | Jan 3, 2027 |
| [RSK-003](#rsk-003) | Privileged administrator accounts | PR.AA-05 | **20** Critical | Mitigate | **10** Moderate | Dec 4, 2026 |
| [RSK-004](#rsk-004) | Former MSP (third party) | GV.SC-10 | **15** High | Mitigate | **5** Moderate\* | Dec 19, 2026 |
| [RSK-005](#rsk-005) | Security event logging | DE.CM-03 | **12** Moderate | Mitigate | **6** Low | Jan 18, 2027 |
| [RSK-006](#rsk-006) | Staff security awareness | PR.AT-01 | **16** High | Mitigate | **8** Moderate | Jan 3, 2027 |
| [RSK-007](#rsk-007) | User provisioning and group membership | PR.AA-05 | **12** Moderate | Mitigate | **4** Low | Jan 18, 2027 |
| [RSK-008](#rsk-008) | Incident response and recovery | RS.MA-01 | **15** High | Mitigate | **9** Moderate | Jan 10, 2027 |
| [RSK-009](#rsk-009) | Domain controller operating system | ID.AM-08 | **8** Moderate | Accept (lab); Avoid (production) | **8** Moderate | Feb 26, 2027 |

\* Held at Moderate by the impact-5 floor. Click an ID for its basis, HIPAA reference, owner and full plan.

**Treatments.** Eight risks are mitigated. RSK-009 shows the other two responses the CSF names: the risk is **accepted** for the lab, which holds no real patient data, and **avoided** in production by barring prerelease builds from domain controllers. Choosing, tracking and communicating these responses is ID.RA-06: "Risk responses are chosen, prioritized, planned, tracked, and communicated."

## Risk details

### RSK-001
**Active Directory user accounts** · Scenario + lab · Protect

Former staff accounts stay enabled after they leave (the MSP left some active for months), leaving unauthorized paths to ePHI.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | PR.AA-01: "Identities and credentials for authorized users, services, and hardware are managed by the organization" |
| **Secondary mappings** | GV.RR-04 (Cybersecurity is included in human resources practices) |
| **HIPAA** | § 164.308(a)(3)(ii)(C) Termination procedures |
| **Inherent risk** | 20 (Critical): likelihood 4 × impact 5 |
| **Existing controls** | None formal; accounts disabled manually and inconsistently. No offboarding checklist. |
| **Treatment** | Mitigate |
| **Plan** | Documented offboarding checklist triggered by HR; disable the account within 24 hours of termination (Disable-ADAccount) and remove group memberships; monthly stale-account review (Search-ADAccount -AccountInactive). |
| **Owner / date** | IAM Lead, Dec 4, 2026 |
| **Target residual risk** | 5 (Moderate under the impact-5 floor; the score alone would be Low): likelihood 1 × impact 5. Likelihood falls with a same-day disable and a monthly review; impact is unchanged because an abused account still exposes ePHI. |
| **Status** | Open |

### RSK-002
**Domain controller MJ-DC1** · Observed in lab · Protect

A single domain controller is a single point of failure for sign-in and DNS; a host or VM outage stops clinic logins.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | PR.IR-03: "Mechanisms are implemented to achieve resilience requirements in normal and adverse situations" |
| **Secondary mappings** | PR.DS-11 (Backups of data are created, protected, maintained, and tested) |
| **HIPAA** | § 164.308(a)(7) Contingency plan |
| **Inherent risk** | 15 (High): likelihood 3 × impact 5 |
| **Existing controls** | dcdiag health checks. No second DC; no system-state backup or snapshot yet. |
| **Treatment** | Mitigate |
| **Plan** | Deploy a second domain controller (MJ-DC2) on a separate host and site; take system-state backups and test a restore. |
| **Owner / date** | Infrastructure Lead, Jan 3, 2027 |
| **Target residual risk** | 4 (Low): likelihood 2 × impact 2. With two DCs, losing one no longer stops sign-in, so impact drops; tested backups lower the chance of an unrecoverable outage. |
| **Status** | Open |

### RSK-003
**Privileged administrator accounts** · Observed in lab · Protect

Day-to-day administration is done with the built-in domain Administrator account, so one stolen credential gives full control of the directory.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | PR.AA-05: "Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties" |
| **Secondary mappings** | PR.AA-03 (Users, services, and hardware are authenticated); PR.AT-02 (Individuals in specialized roles are provided with awareness and training...) |
| **HIPAA** | § 164.312(a)(1) Access control |
| **Inherent risk** | 20 (Critical): likelihood 4 × impact 5 |
| **Existing controls** | Default domain password complexity policy. No separate admin accounts; no MFA. |
| **Treatment** | Mitigate |
| **Plan** | Named admin accounts (e.g. adm-mbalogun) used only for administration; standard accounts for daily work; MFA on admin sign-ins (requires an MFA product, since on-premises AD has none built in); admin-specific training; built-in Administrator kept as a monitored break-glass account. |
| **Owner / date** | Security Administrator, Dec 4, 2026 |
| **Target residual risk** | 10 (Moderate): likelihood 2 × impact 5. Separating and protecting admin accounts lowers the chance of compromise; a compromised admin account would still be severe. |
| **Status** | Open |

### RSK-004
**Former MSP (third party)** · Scenario assumption · Govern

The outgoing MSP may still hold undocumented remote-access credentials, and no signed Business Associate Agreement is on file.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | GV.SC-10: "Cybersecurity supply chain risk management plans include provisions for activities that occur after the conclusion of a partnership or service agreement" |
| **Secondary mappings** | GV.SC-05 (Requirements to address cybersecurity risks in supply chains are ... integrated into contracts); GV.SC-04 (Suppliers are known and prioritized by criticality); DE.CM-06 (External service provider activities and services are monitored to find potentially adverse events) |
| **HIPAA** | § 164.308(b)(1) Business associate contracts |
| **Inherent risk** | 15 (High): likelihood 3 × impact 5 |
| **Existing controls** | No inventory of MSP accounts or access; BAA status unknown. |
| **Treatment** | Mitigate |
| **Plan** | Inventory and disable all MSP accounts and remote-access tools; rotate any credentials the MSP knew; retrieve or execute the BAA; add exit and access-revocation terms to future vendor contracts; monitor any remaining vendor access. |
| **Owner / date** | GRC Analyst, Dec 19, 2026 |
| **Target residual risk** | 5 (Moderate under the impact-5 floor; the score alone would be Low): likelihood 1 × impact 5. Removing the MSP's access makes misuse unlikely; impact stays severe if any missed access path were used. |
| **Status** | Open |

### RSK-005
**Security event logging** · Observed in lab · Detect

Events are kept only in the local Security log on MJ-DC1 with no alerting, so brute-force attempts or unauthorized group changes go unnoticed.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | DE.CM-03: "Personnel activity and technology usage are monitored to find potentially adverse events" |
| **Secondary mappings** | PR.PS-04 (Log records are generated and made available for continuous monitoring) |
| **HIPAA** | § 164.312(b) Audit controls; § 164.308(a)(1)(ii)(D) Activity review |
| **Inherent risk** | 12 (Moderate): likelihood 3 × impact 4 |
| **Existing controls** | Local Windows Security log on MJ-DC1, reviewed manually when needed. |
| **Treatment** | Mitigate |
| **Plan** | Enable advanced audit policy for logon, account management and group changes; forward events to a SIEM; alert on failed-logon bursts (4625), lockouts (4740), new accounts (4720) and group additions (4728, 4732, 4756). |
| **Owner / date** | SOC / GRC Analyst, Jan 18, 2027 |
| **Target residual risk** | 6 (Low): likelihood 3 × impact 2. Monitoring does not stop attempts, so likelihood is unchanged; faster detection limits the damage, so impact drops. |
| **Status** | Open |

### RSK-006
**Staff security awareness** · Scenario assumption · Protect

Staff have no formal training on phishing or handling patient data, raising the chance of stolen credentials.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | PR.AT-01: "Personnel are provided with awareness and training so that they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind" |
| **Secondary mappings** | None |
| **HIPAA** | § 164.308(a)(5) Security awareness and training |
| **Inherent risk** | 16 (High): likelihood 4 × impact 4 |
| **Existing controls** | Informal onboarding instructions only. |
| **Treatment** | Mitigate |
| **Plan** | Mandatory HIPAA and phishing training at hire and annually; quarterly phishing simulations; completion tracked and reported. |
| **Owner / date** | HR & GRC Analyst, Jan 3, 2027 |
| **Target residual risk** | 8 (Moderate): likelihood 2 × impact 4. Training lowers the chance a user is phished; impact of a successful compromise is unchanged. |
| **Status** | Open |

### RSK-007
**User provisioning and group membership** · Observed in lab · Protect

Accounts can be created in the wrong OU or groups with no second check or periodic review. In the lab, a user placed in the wrong department (a deliberate error in the training scenario) went unnoticed until a support ticket on Day 4.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | PR.AA-05: "Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties" |
| **Secondary mappings** | PR.AA-01 (Identities and credentials for authorized users, services, and hardware are managed by the organization) |
| **HIPAA** | § 164.308(a)(4)(ii)(C) Access establishment and modification |
| **Inherent risk** | 12 (Moderate): likelihood 3 × impact 4 |
| **Existing controls** | One administrator creates accounts from informal requests; no approval record, no second check, no access review. |
| **Treatment** | Mitigate |
| **Plan** | Create accounts only from an approved HR and manager request; place users from a role template (OU and groups by department); second-person check for any group that grants ePHI access; quarterly access review of group memberships (Get-ADGroupMember export) signed off by department managers. |
| **Owner / date** | IAM Lead, Jan 18, 2027 |
| **Target residual risk** | 4 (Low): likelihood 1 × impact 4. Approval, a second check and a quarterly review make a wrong grant unlikely to persist; impact is unchanged if one slips through. |
| **Status** | Open |

### RSK-008
**Incident response and recovery** · Scenario assumption · Respond

Northstar has no documented incident response or recovery plan, so a compromised account or DC outage would be handled ad hoc: unclear roles, slow containment and missed HIPAA breach-notification steps.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | RS.MA-01: "The incident response plan is executed in coordination with relevant third parties once an incident is declared" |
| **Secondary mappings** | RC.RP-01 (The recovery portion of the incident response plan is executed once initiated from the incident response process); RS.CO-02 (Internal and external stakeholders are notified of incidents) |
| **HIPAA** | § 164.308(a)(6) Security incident procedures; § 164.308(a)(7)(ii)(B) Disaster recovery plan |
| **Inherent risk** | 15 (High): likelihood 3 × impact 5 |
| **Existing controls** | None documented; the former MSP handled issues informally. |
| **Treatment** | Mitigate |
| **Plan** | Write an incident response plan (roles, contacts, severity levels, HIPAA breach assessment and notification steps) and an AD recovery runbook (system-state restore, DSRM); run tabletop exercises for a phished account and a lost DC; review the plan after every incident. |
| **Owner / date** | Director of IT & GRC Analyst, Jan 10, 2027 |
| **Target residual risk** | 9 (Moderate): likelihood 3 × impact 3. A plan does not make incidents less likely, so likelihood stays at 3; faster, coordinated containment and recovery cut the damage, so impact falls to 3. |
| **Status** | Open |

### RSK-009
**Domain controller operating system** · Observed in lab · Identify

MJ-DC1 runs a prerelease Windows Server 2025 ARM64 build (26212), which is not a supported production release and may not receive security updates.

| Field | Detail |
|---|---|
| **NIST CSF 2.0** | ID.AM-08: "Systems, hardware, software, services, and data are managed throughout their life cycles" |
| **Secondary mappings** | PR.PS-02 (Software is maintained, replaced, and removed commensurate with risk) |
| **HIPAA** | § 164.308(a)(1)(ii)(B) Risk management |
| **Inherent risk** | 8 (Moderate): likelihood 2 × impact 4 |
| **Existing controls** | Lab virtual machine on a personal Mac; holds no real patient data. |
| **Treatment** | Accept (lab); Avoid (production) |
| **Plan** | Accept in the lab: documented acceptance by the Director of IT, no real data on the domain, revisit if a supported ARM64 release becomes available. Avoid in production: domain controllers run only generally available, supported Windows Server releases; prerelease builds are barred by the build standard. |
| **Owner / date** | Director of IT (risk acceptance), Feb 26, 2027 (acceptance review) |
| **Target residual risk** | 8 (Moderate): likelihood 2 × impact 4. Accepting a risk changes nothing, so the residual equals the inherent score; the acceptance is recorded and reviewed quarterly. |
| **Status** | Accepted (pending Director of IT sign-off) |

## Governance

- **Risk owners** are named roles, each accountable for delivering their treatment by the target date.
- **Residual risk acceptance:** the Director of IT formally accepts the remaining residual risk once remediation is verified. Every Moderate residual needs documented acceptance: RSK-001 and RSK-004 (impact-5 floor), RSK-003, RSK-006, RSK-008, and RSK-009 (proposed for acceptance in the lab).
- **Review cycle:** the register is reviewed quarterly, and whenever a significant change, incident, or audit finding occurs.

## Revision history

| Date | Change |
|---|---|
| Dec 15, 2026 | Corrected RSK-008's target date from Feb 1 to Jan 10, 2027, to fit the 30–45 day window for High risks. Added the Excel workbook and the heat map script so the map can be reproduced. Layout and wording edits only; no other risks or scores changed. |
| Nov 26, 2026 | Rechecked against the full CSF 2.0 text. Added RSK-007 (provisioning review), RSK-008 (no incident response or recovery plan) and RSK-009 (unsupported OS: accept in lab, avoid in production) so all six Functions are covered. Replaced paraphrased Subcategory text with NIST's official wording. Added secondary mappings, the impact-5 floor, Tier and Profile sections, and GV.RM-06 and ID.RA-06 references. RSK-001 and RSK-004 residual ratings move from Low to Moderate under the floor. |
| Nov 19, 2026 | First assessment: six risks. |

## Framework references

- NIST, *The NIST Cybersecurity Framework (CSF) 2.0*, NIST CSWP 29, February 2024. [doi.org/10.6028/NIST.CSWP.29](https://doi.org/10.6028/NIST.CSWP.29)
- NIST, [CSF 2.0 Reference Tool](https://csrc.nist.gov/projects/cybersecurity-framework/filters#/csf/filters): the official searchable Core, used to look up Subcategory wording and Implementation Examples.
- HIPAA Security Rule, 45 CFR Part 164, Subpart C: administrative safeguards (§ 164.308), technical safeguards (§ 164.312) and business associate requirements (§ 164.314). [Regulation text (eCFR)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C) · [HHS summary](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations)

## Notes on Limitations

This is a portfolio exercise in a lab built from a training scenario (Northstar Medical Group, from TotalThreat's 7-day IAM challenge), not an assessment of a real organization. Scores, Profile ratings and the Tier reflect my judgment of the scenario. The lab domain is MJ.local in place of the scenario's NMG.com.

---

*Conceptualized and prepared by Mujeeb Balogun, November 2026. I used AI (Claude) to help draft, check, visualize and format this work. I reviewed every risk, score and mapping, and made the final decisions.*
