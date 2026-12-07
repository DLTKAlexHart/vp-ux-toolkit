# How Vantagepoint integrates Dela (Dela 3 vs Dela 4)

**Source:** Deltek-internal Teams chat, "Ask Dela – Dashpart Analysis" team, 2026-12-03. Not from the Dela product docs. Answers are from Ankit Prasad (VP engineering), unless marked otherwise. Hand-written, so the docs converter script does not regenerate it.

**Read this as reported, not verified.** Nobody tested these answers against a running Dela 4. Each statement is tagged **Confirmed** (the source says it checked the code), **Reported** (stated, not checked), or **Unconfirmed**. Do not present Reported or Unconfirmed items as fact. The Dela product docs (the other files here) describe the widget API in general. They do not say what VP does with it.

## Two versions of Dela in VP

| | Dela 4 | Dela 3 |
|---|---|---|
| What it is | An SST-built chat panel that VP embeds. "What QE3 and most environments run today." | The classic VP-hosted chat, "still used in some setups". |
| Who owns the system prompt | SST | VP |
| Who owns the tool list | SST | VP |
| What VP controls | Only what it passes in (below) | Everything Dela knows and can do |
| Role of SST | Builds the panel, prompt and tools | Only the AI model: VP sends the whole conversation and gets a reply |

All of this is **Reported**.

## What VP passes to Dela 4

Per Ankit, VP can pass two things to Dela 4 (**Reported**):

1. **App and record.** On navigation, VP tells Dela 4 which app the user is in (for example Projects) and which record they are viewing (for example project 0000001234). SST uses this to decide what to look up.
2. **Scope name and extra data.** For features such as Draft Email or Pursuit Score, VP tells Dela 4 it is in a named scope. SST decides what the scope means.

Ankit's summary: "SST decides the system prompt, the tools Dela can call, and how to respond. We don't control those."

## What VP can and cannot do on Dela 4

| Question | Answer | Status |
|---|---|---|
| Does VP call `setInitialContext()` on Dela 4? | Yes, "we call `setInitialContext(JSON)` today". | **Confirmed** in code (Ankit) |
| Does VP use `ask()` or `setGreeting()` on Dela 4? | VP has not used them. Ankit has "not seen them exercised anywhere in our integration" and "can't confirm they work without testing". | **Unconfirmed**. Ankit suggests asking Andy Woodcock-Squires whether they are stable and available to VP. |
| Can a scope limit which tools Dela 4 uses (for example, answer only from the data VP passed)? | No. SST owns the tool list. VP passes context, not constraints. | **Reported** |
| Can VP see or change the Dela 4 system prompt? | No. | **Reported** |

Because VP cannot limit Dela 4's tools, VP cannot guarantee that a first reply uses only the data it passed in. Ankit's own endpoint (below) can, since it gives the model no tools.

**Open inconsistency.** Ankit first says VP passes two things (app and record, scope), then says VP calls `setInitialContext()`. The chat does not say whether `setInitialContext()` is how the app and record or scope are sent, or a separate call. Do not guess.

The widget methods themselves (`setInitialContext`, `setGreeting`, `ask`) are documented in `api-reference.md` and `context-share-docs.md`. Those docs describe the widget in general and do not say which of them VP uses on Dela 4.

## Example prompt: Ankit's own endpoint, not Dela 4

Ankit gave a full prompt example when asked for one for Dela 4. He said it is what the team does **on its own endpoint, chosen for the current sprint**, not Dela 4. In that setup "the AI has no tools at all": it can only read what VP sends in the message. Dela 4's real prompt is not available to VP.

System prompt (abbreviated, as shared; the rest was not shared):

> You help a user understand a single dashboard dashpart in a professional services business application. The user's latest message starts with a `<dashpart_context>` section describing the dashpart, followed by their question...

User message, sent on every turn:

```
<dashpart_context>
Dashpart Name: Project Revenue by Month
Dashpart Type: Chart
Description: Shows billed revenue by project, filtered to the current fiscal year.
Columns (JSON): ["Month","Project","Revenue"]
Rendered Data (JSON): [["Jan 2026","P-0001",12000],["Feb 2026","P-0001",8500]]
Applied Filters (JSON): {"fiscalYear":"2026"}
</dashpart_context>

Which project had the highest revenue in February?
```

The dashpart name, description and data are HTML-escaped before they go into the block, so a value that looks like a prompt tag cannot break out of the data block (**Reported**, own endpoint only).

## Dela 3: what VP sends

On Dela 3, VP prepends context to every message: the user's employee number, their org, and any scope-specific information (for example, the pursuit being scored). **Reported.**

## Dashpart Analysis project: reported claims and proposals

From Judy Murphy's message of 2026-12-02. These are the team's working notes. **None are decided or verified.** The team planned a working session to settle them before updating the Feature/PBI requirements.

- **Reported by Brent:** Dela 4 can already analyze an image, and with a description and a prompt should handle the dashpart analysis. He worked through an example. Not independently tested here.
- **Goal being worked on:** one click on a dashpart icon should (1) invoke Ask Dela, (2) give it an image of the dashpart plus its description, and (3) give it a prompt to analyze. The user can then ask follow-up questions that may go beyond the data in the image, using other data Ask Dela can reach.
- **Needs testing:** many dashpart types, to find any Dela struggles with and any limit on records in a chart or graph.
- **Proposal:** make the description required when Ask Dela is enabled for a dashpart, with an info button explaining how it works.
- **Proposal:** start each analysis with a title like "{Dashpart Name} - Analysis", so it is easy to find in History. Judy assumes that closing the chat or moving to another dashpart sends the chat to History. This is an assumption, not confirmed behavior.

## Not stated in the chat

- Whether Dela 4 accepts an image from VP in the way the proposal assumes.
- What Dela 4's system prompt says.
- Which tools Dela 4 has. For the documented domains and actions, see `dela-supported-domains.md`.
- Whether the "Dela Expansion" opt-in in `dela-supported-domains.md` (Cloud customers on version 2026.4 or later) corresponds to Dela 4 or Dela 3. The two sets of documents do not link them.
