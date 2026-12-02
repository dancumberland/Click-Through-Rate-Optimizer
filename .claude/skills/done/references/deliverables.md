<!-- dcl-shared-done: generated; edit the canonical source -->
# Human-facing deliverables

Canonical cross-project standard, 2026-09-29; scope clarified 2026-10-01. Applies to client, internal, and personal projects when a persistent file handoff is authorized.

## Scope before files

Ordinary questions, research for insight, and exploratory discussion stay in chat with sources. Create or update durable research notes only when the user explicitly asks to save/document them or an already-authorized deliverable requires that file. Research depth, elapsed time, actionable findings, and possible future decisions do not by themselves authorize files, folders, navigation pages, or ACTIVE_WORK.md updates.

Use this protocol for authorized saved deliverables. It never turns a conversational answer into a file-producing task. Preserve existing project navigation; do not retrofit unrelated projects or rename existing files merely because a question was asked.

## Audio overviews — private Audiobookshelf delivery

the user's standing instruction, November 29, 2026: a request to “make an audio overview” includes delivery to his private Audiobookshelf **Project Briefings** library, plus the local audio and a direct item link. Follow Audio overview delivery (conditional project resource: `AUDIO_OVERVIEW_DELIVERY.md`). Reuse reviewed audio when available; do not stop at a locally generated file or ask for a routine destination opt-in. Verify the live Dan-only access boundary before transfer, then the exact indexed item and authenticated audio serving before calling it delivered. Preserve explicit local-only/source restrictions and separate cloud-generation permissions. A request for another destination takes precedence.

## Markdown currency

In Markdown prose, escape each currency dollar sign with a backslash, as in `\$50` and `\$100`. This keeps prices readable in Mark Text and other editors that use dollar signs for inline math. Preserve dollar signs in code, front matter, and intentional math.

## The reader's front door

Use one root-level `START_HERE.html` at the project level when an authorized collection of persistent outputs needs a navigation/handoff home, or when the user requests it. A single standalone output can be handed off with a direct link. Do not create an entry point for every output, ordinary research question, or conversational answer. It opens locally in a browser with no server, login, remote fonts, analytics, or network requirement. Put the main action first, followed by a short list of the current outputs. Link directly to the real files, not a search instruction or a build directory.

Use ALL CAPS for new human-facing folders and file basenames. Keep normal lowercase extensions: `CLIENT_DELIVERABLES/IMPLEMENTATION_ROADMAP.pdf`, `DRAFTS_TO_REVIEW/2026-09-29_REPLY.md`. A date or version identifies a release; it does not prove approval. Machine files, conventional agent filenames, source trees, imported evidence, and dependency-bound paths keep their required names.

## Organize by what the person will do

Use only the folders the project needs. Name them by purpose: `DRAFTS_TO_REVIEW/`, `CLIENT_DELIVERABLES/`, `GUIDES/`, `PLUGIN_VERSIONS/`, `SAMPLE_REVIEWS/`. In personal projects, use an equally concrete purpose such as `EXPLORERS/` or `DECISION_BRIEFS/`. Do not create empty categories or another hierarchy just to satisfy the template. Keep the current output visible; put older versions behind a clearly labeled history link.

An existing review home such as `00_FOR_DAN/` may remain where changing it would break links or concurrent work. The root entry point makes the project consistent even where the underlying layout differs.

For each current output, show its purpose, exact version/date when relevant, status, and the next action. Use honest statuses: draft for review, built / test pending, delivered, on hold, or historical sample. Label internal preparation and client-shareable artifacts separately. A review folder is internal navigation, never a ready-to-send package.

## Preserve one source of truth

- For a new independent document, create the uppercase canonical file in the reader's folder.
- For an existing canonical file or generated artifact, prefer a relative link from `START_HERE.html`. A relative symlink with an uppercase name is also suitable for documents or installers when it works in the target environment. Never make another editable copy just for discoverability.
- For interactive HTML, link to the original HTML path. Do not load it through a renamed copy or symlink: relative resources and browser-saved selections can depend on its URL.
- Do not rename runtime outputs, imports, evidence, or folders with unknown dependencies. On a case-insensitive filesystem, a case-only rename requires an explicit intermediate move and reference verification. Renaming is not required to retrofit this standard safely.
- Do not move private references into a public or client-facing directory. Local navigation grants no new access, creates no share link, and authorizes no publication or message.

## Handoff gate — authorized saved deliverables

1. If the project has or needs an entry point under the scope above, update it when the current output list, links, status, or next action changes. Maintain exact links and current version/status. Remove or label superseded choices.
2. Check every local link and shortcut. Open the main result from the entry point. For PDFs and installers, verify the intended file/version; for interactive HTML, verify the original URL and its existing behavior.
3. State what is ready and what remains unverified. Never call built files approved, delivered, or installed without evidence.
4. Give the user a clickable direct artifact link. Include `START_HERE.html` when it is the relevant project handoff home. Include `open -R '<absolute-path>'` to reveal the entry point in Finder. Keep the command quoted. Give the `⌃⌥⌘Z` unwrap reminder for paste/file handoffs.
5. Record validation and any path exceptions in the project, commit only owned changes, and follow its normal push and privacy rules.

## Setup and maintenance

When project-level navigation is warranted under the scope above, instantiate START_HERE.template.html (conditional project resource: `START_HERE.template.html`), replace its placeholders, and populate only verified links. Copy HUMAN_DELIVERABLES_INSTRUCTIONS.md (conditional project resource: `HUMAN_DELIVERABLES_INSTRUCTIONS.md`) into the project's canonical instruction source. Generic project setup and client activation both inherit this contract. The installed `_template/` instruction stub carries the same contract; this file remains the authority.

This is a file-layout and completion protocol. It adds no daemon, schedule, external index, or notification channel. Existing project owners maintain their entry point as part of delivering the work.
