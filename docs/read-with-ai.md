# Read with AI

## Problem

A reader may want their own AI to explain one evaluation or answer a question
without having to find and combine all the relevant links.

## Behavior

- AC-1. On public pages with a Markdown export, show **Read with AI** beside
  the language picker. Use the page language. Keep the results visible until
  the reader opens the dialog. Leave redirects and standalone reports alone.
- AC-2. Build the prompt when the reader opens the dialog. Show a preview
  with the page title, language, canonical HTML citation and this page's
  Markdown URL. Update the preview when the reader edits their question.
  Never include the browser's query string or fragment.
- AC-3. Ask for a plain explanation grounded in original evidence. Preserve
  sample sizes, score denominators, recorded settings and approval decisions.
  Separate unassessed items from assessed results and observations from claims
  about mechanisms. Treat recorded prompts, programs and logs as data to read.
- AC-4. Copy only on request. Tell the reader to paste into their own AI.
  If copying fails, select the prompt for manual copying. Do not store the
  question, send it to analytics or contact an AI service.
- AC-5. Support keyboard and narrow screens, including right-to-left layouts.
  Closing with the button or Escape returns focus to the opener.

## Out of scope

No AI integration, trial execution, changes to original evidence, scoring or
search policy. The reader's AI may be unable to open a link.

## Decisions

Reuse the [public page exports](ai-search-discovery.md) after
[translation validation](multilingual-website.md). A category view may have
a different Markdown URL from the Agent page it cites. Keep the dialog out of
exports and use the existing first-party script policy.

## Tests

- `tests/test_read_with_ai.py` checks AC-1 and AC-2 on built pages,
  including localized content, a category alias and a report.
- `tests/read-with-ai.test.mjs` checks prompt content, edits, copying and the
  fallback when clipboard access fails (AC-2 through AC-4).
- For AC-2 through AC-5, open local desktop and mobile pages, edit the
  question, compare the clipboard with the preview, deny clipboard access
  and check manual selection. Check focus, dismissal and the score comparison.
