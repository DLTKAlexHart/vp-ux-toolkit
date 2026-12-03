# Ask Dela — Reference Guide

## Overview

Ask Dela is an AI assistant embedded in Vantagepoint, accessible from the persistent right-side Context Menu. It supports natural language queries, record creation and updates, document chat, and navigation across supported domains.

> **Note:** Enhanced capabilities (marked as "Dela Expansion") are available to Vantagepoint Cloud customers who have opted in beginning with version 2026.4. These features are not available to On-Premises customers or Cloud customers who have not opted in. See *Dela Deployment Options* for details.

---

## Accessing Ask Dela

In the new Vantagepoint user experience, click the Ask Dela icon in the Context Menu (right side of screen).

Starting in 2026.4 (Dela Expansion opt-in), a "(Preview)" label appears in the Ask Dela title bar, and additional Vantagepoint learning content is available.

---

## Ask Dela Panel Options

| Control | Description |
|---|---|
| Ask Dela Box | Enter questions or commands; submit with the Send icon or ENTER. Supports Speech to Text dictation. Click the New Chat icon (top-right) to start a new conversation. |
| + (Attach) | Attach a file or take a photo to include with your question. |
| Save As | Save a response as PDF, Word (.doc), or Excel (.csv). |
| Email Message | Open the Email dialog to send a response to a specific employee. |
| Copy Message | Copy a response to clipboard. |
| Thumbs Up | Rate a response as satisfactory. |
| Thumbs Down | Rate a response as unsatisfactory. |
| History | Display or search past conversations; enable feedback collection. |

---

## How Conversational Context Works

Ask Dela remembers the subject of your questions within a conversation, so you do not need to repeat identifiers in every follow-up.

**Example:**
1. You ask: *"Who is the PM for Albany High School Expansion?"*
2. Dela answers: *"William Apple is the PM for Albany High School Expansion."*
3. You ask: *"What is the outstanding AR for that project?"* — Dela applies the previous context automatically.

If Dela loses context or returns unrelated responses, clear the conversation history or rephrase your question.

---

## Usage Guidelines

| Guideline | Detail |
|---|---|
| Be Specific | Ask clear, detailed questions about individual records. |
| Provide Context | Include record names, IDs, or other identifiers. |
| Structure Prompts Logically | Keep prompts concise and to the point. |
| Use Proper Terminology | Use Vantagepoint field names; for user-defined fields, use the exact UD field or grid caption name. |
| Verify Responses | Double-check results before making critical decisions. |
| Understand Limitations | Complex calculations or out-of-scope queries may not be handled. |
| Check Data Access | Your security permissions govern what data Dela can return. |
| Use for Intended Purpose | Dela is for Vantagepoint data inquiries and record creation/updates. |
| Adapt Prompts | Adjust prompt style based on past interactions. |
| Report Issues | Report persistent inaccuracies to Deltek Support Services. |

---

## Record Creation

You can create records in supported domains using natural language or data extracted from uploaded documents.

**Supported file types for document-based record creation:**
- XLSX
- PDF
- DOCX
- JPG
- PNG

Dela extracts relevant data and creates records in supported hubs (Projects, Employees, Firms, Expense Reports, etc.). Up to two records can be created from a single document. If required fields are missing, Dela prompts you to supply them.

---

## Document Chat (Contract Management)

Ask Dela can chat about contract documents from the Contract tab in Contract Management when a grid includes a user-defined Document column.

- Select up to 10 supported files, then open Ask Dela.
- Dela uses the current project, row, and selected documents as context.
- **Supported file types:** text-based PDF, DOC, DOCX, DOT, DOTX, RTF, TXT.

**Entry points:**

| Scope | Steps |
|---|---|
| Selected documents across all contracts | On the Contract Management grid toolbar, click the Ask Dela icon → select documents or click Select All → click Select. |
| All documents for an individual contract | Scroll to the end of a contract row → hover and click the Ask Dela icon. |
| Selected document for an individual contract | On a contract row, click the attachment icon in the Document column → hover over a document and click the Ask Dela icon. |

---

## Integrations

| Integration | Description |
|---|---|
| **Dela for Outlook** | Ask questions about Vantagepoint data and perform supported actions (create records, draft email replies, retrieve information) directly from Microsoft Outlook. See *Use Ask Dela in Outlook*. |
| **Dela for Teams** | Access Vantagepoint information and complete common tasks using natural language in Microsoft Teams (find project/team info, access records, create/review/update records). See *Use Ask Dela in Teams*. |

---

## Current Limitations

| Limitation | Detail |
|---|---|
| Project Summary / Hub Data Scope | Ask Dela supports WBS1 (work breakdown structure level 1) only. WBS2/WBS3 data and financials for specific phases or tasks are not supported. |
| Security Role Requirement | The Ask Dela security role setting is disabled by default. Users must have appropriate data access rights to query Dela. |

---

## Supported Domains

> Applies to Vantagepoint 2026.4 and later (Dela Expansion opt-in required).

| Domain | Supported Actions | Limitations | Sample Prompts |
|---|---|---|---|
| **Absence Requests** | Check available time off by accrual type (vacation, sick, PTO, etc.); submit absence requests; check request status; update comments on existing requests. | Cannot delete requests or adjust accrual balances. Balances and new requests available only for accrual types connected to the approval workflow. | "How much PTO does William Apple have left this year?" / "Submit a sick day request for William Apple for next Monday." / "What's the status of my vacation request from last week?" |
| **Accounts Receivable** | Review outstanding AR balances by invoice; retainage and invoice details by billing section; linked cash receipt history. | Cannot create or update AR records. For firm-wide financial totals (JTD revenue, profit), use the Projects domain. | "What's the outstanding AR balance for the Riverside Tower project?" / "Show me the last three payments received from Apple & Bartlett." / "How much retainage is being held on the Downtown Campus project?" |
| **Activities** | View, create, and update activities associated with firms, projects, contacts, or employees. Manage activity details, priority, recurrence, status, and attachments. | Cannot delete an activity once created. | "Log a call with William Apple about the Q3 proposal follow-up." / "What activities are scheduled this week?" / "Link this meeting to the Harbor View project and mark it complete." |
| **Billing** | Review current in-progress client invoices: unbilled labor, expenses, units, billing limits, add-ons, consultant and fixed-fee amounts, queued interest. | Cannot create, update, or finalize billing transactions. | "Show me unbilled labor on the Lakeside Renovation project." / "What expenses are pending on this month's draft invoice for Project 04521?" / "Give me a breakdown of billable units for the current invoice on the Elm Street job." |
| **Boilerplates** | Find and manage reusable proposal content in the Text Library (qualification statements, resumes, standard text for proposals and SF330 packages). Create and update content; manage attachments. | Cannot delete boilerplate entries. | "Find the standard qualifications statement for healthcare projects." / "Update the boilerplate resume for William Apple with his new certification." / "Attach the updated firm overview document to the boilerplate library entry." |
| **Contacts** | Find, create, and update contact records (firm, address, qualification status, linked marketing campaigns). With CRM Plus and lead qualification enabled: qualify, disqualify, or revert lead status. Add or replace a photo. | Cannot remove a photo or delete a contact. | "Look up the contact info for William Apple at Apple & Bartlett." / "Add a new contact for the procurement lead at Apple & Bartlett." / "Which marketing campaigns is William Apple currently linked to?" |
| **Employees** | Find, create, and update employee records: job details, credentials, licenses, skills, education, citizenship, project history. Add or replace an employee photo. | Cannot remove a photo or delete employee records or associated entries. | "What's William Apple's current job title and department?" / "Add a new PE license for employee William Apple." / "Show me the project history for William Apple." |
| **Expense Reports** | Create and update your own expense reports and line items; submit or recall a report; review report status and details. | Cannot update reports that are posted or locked. Cannot approve, reject, reopen, or permanently delete reports or line items. | "Submit an expense report for my trip to the Denver site visit." / "What's the status of my expense report from last month?" / "Show me the details on expense report #4471." |
| **Files** | Attach a file to or retrieve a file from records in supported domains (Activities, Projects, Firms, Contacts, Employees, Boilerplates, Marketing Campaigns, User Defined hubs, Billing, Expense Reports). Files are shared attachments, not a standalone record type. | — | "Attach this site inspection photo to the Fairview project record." / "Retrieve the signed contract file attached to firm Apple & Bartlett." / "What files are attached to the contact record for William Apple?" |
| **Firms** | Find, create, and update records for clients, vendors, subcontractors, and prospects (addresses, related firms, relationship owners, vendor payment terms). Add or replace a firm photo or logo. | Cannot remove a photo or delete a firm. | "Look up the firm record for Apple & Bartlett." / "Add a new vendor firm called Apple & Bartlett." / "What subcontractors are related to the Broadway Tower project?" |
| **Lists** | Find the meaning of coded values or retrieve valid values for a list (e.g., project type, client type, contract type codes). | Cannot create, update, or delete list values. | "What does project type code 03 actually mean?" / "What are the possible values for employee credential type?" |
| **Marketing Campaigns** | Review, create, and update active or past marketing campaigns (linked contacts and projects, responses, calculated revenue and cost). Manage attachments; add or replace a campaign image. | Cannot remove a campaign image or delete a campaign. | "Create a new campaign for the fall healthcare conference outreach." / "Which contacts have responded to the Spring Webinar Series campaign, and what's their status?" / "How many responses has the Product Launch campaign gotten so far?" |
| **Navigation** | Get a direct link to a Vantagepoint application or specific record (employee, project, firm, contact, invoice). | Returns links only — does not return data contained in the record. | "Give me a link to jump straight to employee William Apple's record." / "Get me a direct link to the Fairmont Tower project." / "Link me to the firm record for Apex Consulting." |
| **Organizations** | Look up your firm's internal organizational structure (offices, divisions, business units); translate between organization names and internal Vantagepoint codes. | Cannot create or update organizational records. | "What business unit does the Midtown Office project belong to?" / "Which office is employee William Apple assigned to?" / "Look up the organizational hierarchy for the West Region division." |
| **Projects** | Access and manage project information across the lifecycle: teams, staffing plans, contracts, milestones, linked records, campaigns, competition tracking, financials. Create and update project records and contract terms. | Cannot delete projects. Expense budget worksheets, individual posted expense transaction details, and retainer information are not supported. | "What's the current profitability on the Cedar Creek Bridge project?" / "Add a new team member to the Lincoln Plaza project." / "Show me the staffing plan for the Highland Park pursuit." |
| **Pursuit Score** | Review and configure the Pursuit Score model (scoring factors and weights). Dela can recommend, add, or update factors and rebalance weights to total 100%. | Cannot look up a calculated score for a specific opportunity. | "What factors are currently being used to score our pursuits?" / "Help me set up pursuit scoring factors for our firm." / "I want to adjust how much weight we give to client relationship strength." |
| **Security** | Look up what a security role permits (applications, tabs, hubs, fields, transaction types, reports, approval-workflow permissions, company-level restrictions). Compare two roles side by side. Answer cross-role questions (e.g., "which roles can see this field"). Look up Vantagepoint user accounts: find users, see role assignments, create or update user accounts, assign roles, link users to employee records. Pull a 30-day activity log. | Cannot create, change, or delete a security role or its settings. Cannot reset, set, or change passwords. Cannot answer questions about saved searches, saved grid views, or report favorites. No visibility into login/authentication or who is currently logged in. | "Which roles have access to the Billing tab?" / "Compare the Project Manager and Project Director roles." / "Create a new user account for William Apple and assign the Project Manager role." |
| **User Defined** | Find, create, and update records in custom Vantagepoint hubs. Available fields and attachment support depend on hub configuration. Where supported: manage files and add or replace a photo. | Cannot remove a photo or delete a record. | "Create a new record in the Equipment Tracking custom hub." / "Update the inspection date field on this custom safety record." / "Attach a photo to the custom vehicle maintenance record." |

---

## Sample Prompts by Category

### Projects — Profitability and Revenue

| Request Type | Sample Prompt |
|---|---|
| Profit Inquiry | "What is the profit amount for Project X?" |
| Role Inquiry | "Who is the PM for Albany High School Expansion?" |
| Revenue Ranking | "What are the top 10 revenue-earning projects in fiscal year 20XX?" |
| Profitability Analysis | "What are the top 10 active regular projects by JTD revenue in my organization? Among these projects, which ones have the lowest profit percentage?" |
| Profitability Analysis | "Which are the five least profitable projects that have over $50,000 in JTD revenue?" |
| Profitability Analysis | "As a project manager, which of my active, regular, awarded projects need financial attention based on JTD profit?" |
| Profitability Analysis | "What is the total JTD profit for active, awarded projects that I manage as a project manager?" |
| Revenue Analysis | "What is the year-to-date revenue in this fiscal year?" |

### Projects — Project Health, Fee, and Activity

| Request Type | Sample Prompt |
|---|---|
| Fee Ranking | "What are our top in-pursuit projects by estimated fee?" |
| Fee Ranking | "Rank the top 5 regular awarded projects from highest to lowest based on total compensation." |
| Project Health | "Which of my projects have a negative backlog?" |
| Project Health | "Which projects do I manage as a project manager that have a negative backlog?" |
| Effective Multiplier | "What is the JTD effective multiplier across all active awarded projects in this database?" |
| Billing Activity | "Which projects have not had billing in the last two months?" |
| Activity | "List regular awarded projects that have cost but no revenue." |
| Activity | "List my projects where the current-period billed amount is 0 and there is current-period activity (labor, expenses, cash receipts, or invoices) greater than 0." |

> You can combine filters (e.g., "projects over $50,000 JTD revenue with low profitability") or ask follow-up questions using conversational context.

### Contract Documents

| Request Type | Sample Prompt |
|---|---|
| Summarize single document | "Summarize this contract document in one paragraph." |
| Important dates | "List the important dates in this contract (effective, renewal, termination)." |
| Clauses and obligations | "Show the renewal and termination clauses and summarize the obligations." |
| Parties and signatures | "Who are the parties to this agreement, and who needs to sign?" |
| Payment terms | "What are the payment terms, invoicing schedule, and due dates?" |
| Highlights and risks | "Provide highlights and note any unusual or risky terms." |
| Summarize multiple documents | "Summarize the selected contract documents in paragraph format." |
| Cross-document dates | "List all renewal and termination dates across the selected documents." |
| Compare documents | "Compare the selected contract documents and list any conflicting terms or dates." |

Document chat is available on the project's Contract tab when a grid includes a user-defined Document column.

### Contacts

| Request Type | Sample Prompt |
|---|---|
| Recent Activity | "What is the most recent activity for William Apple?" |
| Activity Lookup | "What were my activities for the last 30 days?" |
| Activity Lookup | "In the last 30 days, did I have a phone call with William Apple?" |
| Utilization | "What is the utilization target for William Apple?" |
| Project Participation | "List the projects that William Apple has worked on and include his role on the projects if available." |
| Create Contact | "Add contact William Apple at Deltek, [email], 555-555-1234." |
| Status Counts | "Count contacts with Active status." / "List inactive contacts." |
| Qualified Status | "How many contacts were qualified in 2024?" / "Count contacts with qualified status date before 2020." / "Show all contacts whose qualified status is Qualified." |
| Firm Roll-Ups | "List firms with more than 10 contacts." / "Count firms where the market is Commercial." / "How many firms have no active contacts?" |
| Market and Source | "Count contacts in the Commercial market." / "List contacts whose source is Business Partner." / "How many contacts were sourced from referrals?" |
| Last Activity | "Count contacts with no recorded activity in the past year." / "How many contacts had their last activity in 2025?" / "List contacts whose last activity date is missing." |
| Cross-Field | "How many firms have contacts with Qualified and Active status?" / "Show the distribution of contacts by market." / "What percentage of firms have at least one qualified contact?" |

### Applications and Hub Records

| Request Type | Sample Command |
|---|---|
| Application Access | "Open the Timesheets application." / "Launch Expense Reports." / "View Purchase Orders." / "Open Resource Management Project View." |
| Hub Record Access | "Open the employee record for William Apple." / "Open the firm record for Apple & Bartlett." / "Show the Projects Dashboard." / "Open the Belmont project." |

### Activities

| Request Type | Sample Command |
|---|---|
| Create Activity (General) | "Add an activity called Review Leads." |
| Create Email Reminder | "Remind me to email William Apple about the kickoff at 4pm." |
| Create Phone Call Reminder | "Remind me to call William Apple on Friday at 2pm." |
| Create Meeting Reminder | "Remind me to set a meeting with Apple & Bartlett tomorrow." |
| Create a Meeting | "Create a meeting that starts at 10am tomorrow and invite William Apple." |
| Log Mail | "Log mailing for all prior clients." |
| Log Email | "Log email to William Apple." |
| Log Phone Call | "Log call to William Apple." |
| Log Meeting | "Log meeting with Apple & Bartlett." |
| Add Proposal | "Add a proposal activity for the Acme Hospital project." |
| User-Defined Field Value | "Count number of activities with [UD field] < 10." |

### Firms

| Request Type | Sample Command |
|---|---|
| Active Status | "Is firm Herculean Consulting active?" |
| Market | "What market is Apple & Bartlett in?" |
| Primary Contact | "Who is the primary contact for Apple & Bartlett?" |
| Associated Firms | "List the firms associated with Apple & Bartlett." |
| User-Defined Field | "What is the value of [UD field] for firm Apple & Bartlett?" |
| Count by Firm Type | "Count firms by Firm Type Vendor." / "Count firms by Firm Type Partner." |
| Market | "How many firms operate in the Commercial market?" |
| Active Firms | "List firms marked as Active." |
| Financials Threshold | "List firms with annual revenue greater than $50M." |
| Compare Years | "Compare total amount paid this year vs. last year across all firms." |
| Priority Clients | "How many firms are marked as Priority Clients?" |
| Location — State | "Count firms with addresses in Georgia." |
| Location — Country | "How many firms are based in the United States?" |
| Multiple Offices | "List firms with multiple office addresses." |
| Compliance — 1099 | "How many firms require a 1099?" |
| Compliance — BEE | "List firms with a BEE Level of 4." / "Count the number of firms with no BEE certificate." |
| W-9 | "How many firms have W-9 forms received?" |
| Socioeconomic Classification | "Count firms by Socioeconomic Status Disadvantaged Business." / "How many firms are classified as disadvantaged businesses?" / "List firms grouped by Business Organization type." |
| Activity | "How many firms are linked to a Most Recent Project?" / "List firms that have had an activity in 2023." / "Count firms with no recorded recent activity." |
| Purchasing | "What are the total payments made to firms this year across all vendors?" / "How many firms had payments exceeding $500,000 last year?" / "Count the number of firms with a discount code applied." / "List firms using 2-Way Match as the purchasing method." |

### Emails

| Request Type | Sample Command |
|---|---|
| Project Status Email | "Draft a project status email to the project manager of the Children's Hospital project. Include relevant financial metrics and areas of concern." |
| AR Email | "Draft a professional email to Company X regarding their current accounts receivable balance. Do not include threatening language regarding collections or non-payment." |

---

## Security and Access Control

### Project Financial Data Access

Ask Dela sources project financial responses from the Project Report (PR) Summary table. A user must have access to at least one of the following reports to retrieve project financial data:

- Office Earning Report
- Project Earnings Report
- Project Summary Report
- Performance Management: Top-Bottom Performers — Won Projects report

If a user lacks access to all four reports, Ask Dela does not return project financial data from the PR Summary table.

### Labor Cost Security

Labor cost security controls how labor cost information appears in project financial responses. The behavior depends on the user's access level and whether **Include Cost in Spent & Profit Calculations** is enabled.

| Access Level | Behavior |
|---|---|
| **No Access** | Labor cost is restricted at project and employee level. If "Include Cost in Spent & Profit Calculations" is enabled, labor cost is included in overall spent/profit metrics; if disabled, it is excluded. |
| **Sub Totals Only** | Labor cost included in project-level spent and profit metrics. Employee/resource-level labor cost is restricted. |
| **Final Totals Only** | Labor cost included in project-level spent and profit metrics. Employee/resource-level labor cost is restricted. |
| **Full Access** | Labor cost accessible at both project level and employee/resource level, where applicable. Reflected in spent and profit metrics. |
