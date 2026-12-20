// actions.js - measures, simulated examples and rule-based action prompts.
// All school data here is SIMULATED demo data, not real school findings.

const MEASURES = {
  playground:   { label: "Playground access",       threshold: 60 },
  equipment:    { label: "Equipment sharing",       threshold: 60 },
  activityTime: { label: "Protected activity time", threshold: 60 },
  leadership:   { label: "Captain turns",           threshold: 60 }
};

const SCENARIOS = {
  "Example A: low playground and equipment access": { playground: 45, equipment: 40, activityTime: 80, leadership: 70 },
  "Example B: activity time often lost":            { playground: 85, equipment: 80, activityTime: 35, leadership: 75 },
  "Example C: same students always captain":        { playground: 80, equipment: 85, activityTime: 78, leadership: 30 },
  "Example D: no gaps":                             { playground: 90, equipment: 88, activityTime: 85, leadership: 82 }
};

// One short, editable action prompt per measure.
// "rule" explains WHY the prompt appears (shown to the teacher).
const ACTIONS = [
  { id: "rotate-playground", measure: "playground",
    text: "Rotate playground access by class each week.",
    rule: (s, t) => `Shown because Playground access is ${s}%, below the ${t}% check level in this simulated example.` },
  { id: "share-equipment", measure: "equipment",
    text: "Share equipment fairly: sign-out list, one item per small group.",
    rule: (s, t) => `Shown because Equipment sharing is ${s}%, below the ${t}% check level in this simulated example.` },
  { id: "protect-time", measure: "activityTime",
    text: "Protect the PE period in the timetable so it is not replaced.",
    rule: (s, t) => `Shown because Protected activity time is ${s}%, below the ${t}% check level in this simulated example.` },
  { id: "rotate-captains", measure: "leadership",
    text: "Rotate captain turns from a name list so every student leads.",
    rule: (s, t) => `Shown because Captain turns are ${s}%, below the ${t}% check level in this simulated example.` }
];

// Returns the measures where the score is below its threshold.
function findGaps(scores) {
  return Object.keys(MEASURES).filter(k => scores[k] < MEASURES[k].threshold);
}

// Returns the action prompts linked to the gap measures.
function actionsForGaps(gaps) {
  return ACTIONS.filter(a => gaps.includes(a.measure));
}
