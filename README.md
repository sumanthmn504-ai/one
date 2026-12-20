# Connect gaps to practical actions

Subtask of Task 2: Build the equity check and dashboard.

## What it does
For each measure, if the simulated example shows an access gap (score below the check level), the prototype shows one short action prompt for the teacher to review.

| Measure | Gap rule | Action prompt shown |
|---|---|---|
| Playground access | score < 60% | Rotate playground access by class each week. |
| Equipment sharing | score < 60% | Share equipment fairly: sign-out list, one item per small group. |
| Protected activity time | score < 60% | Protect the PE period in the timetable. |
| Captain turns | score < 60% | Rotate captain turns from a name list. |

## Teacher review flow
1. Pick a simulated school example.
2. Gaps are flagged in the table.
3. Each gap shows a prompt with a "Shown because..." line giving the exact score and check level.
4. The teacher can edit the text, then Accept or Reject.

## Honest framing
- Prompts are suggestions for teacher review, not guaranteed fixes.
- They are not based on real school findings. All scores are simulated.

## Files
- `actions.js` - measures, simulated examples, rules and prompts (`findGaps`, `actionsForGaps`)
- `app.js` - rendering and review buttons
- `index.html`, `style.css` - page and styling

Run: open `index.html` in a browser.
