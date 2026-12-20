// app.js - renders the example, gaps and teacher-review prompts.
const $ = id => document.getElementById(id);
const select = $("scenario");
Object.keys(SCENARIOS).forEach(n => select.add(new Option(n, n)));

function render() {
  const scores = SCENARIOS[select.value];
  const gaps = findGaps(scores);

  $("measures").innerHTML =
    "<tr><th>Measure</th><th>Score</th><th>Status</th></tr>" +
    Object.keys(MEASURES).map(k => {
      const gap = gaps.includes(k);
      return `<tr><td>${MEASURES[k].label}</td><td>${scores[k]}%</td>
              <td class="${gap ? "gap" : "ok"}">${gap ? "Access gap" : "OK"}</td></tr>`;
    }).join("");

  const box = $("prompts");
  box.innerHTML = "";
  const list = actionsForGaps(gaps);
  if (!list.length) {
    box.innerHTML = '<div class="card">No access gap in this example, so no action to review.</div>';
    return;
  }

  list.forEach(a => {
    const m = MEASURES[a.measure];
    const card = document.createElement("div");
    card.className = "card";
    card.innerHTML = `
      <span class="tag">${m.label}</span>
      <span class="tag">Suggestion for teacher review</span>
      <textarea aria-label="Editable action text">${a.text}</textarea>
      <p class="why">${a.rule(scores[a.measure], m.threshold)}</p>
      <p class="why">This is a prompt to review, not a guaranteed fix, and it is not based on real school findings.</p>
      <button data-s="Accepted after teacher review">Accept</button>
      <button class="ghost" data-s="Rejected by teacher">Reject</button>
      <div class="status" aria-live="polite"></div>`;
    card.querySelectorAll("button").forEach(b =>
      b.onclick = () => card.querySelector(".status").textContent = b.dataset.s);
    box.appendChild(card);
  });
}
select.onchange = render;
render();
