const STATUS_COLUMNS = ["Roadmap", "In Build", "Built"];
const STATUS_TO_ID = { "Roadmap": "roadmap", "In Build": "in-build", "Built": "built" };

let allAgents = [];
let currentDept = "";

async function loadData() {
  try {
    const res = await fetch("/api/data");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    allAgents = data.agents || [];
    populateDeptFilter(data.by_department || {});
    updateLastSync(data.refreshed_at, data.github_sync_error);
    render();
  } catch (e) {
    console.error("Failed to load data:", e);
    document.getElementById("last-sync").textContent = "Failed to load data";
  }
}

function populateDeptFilter(byDept) {
  const select = document.getElementById("dept-filter");
  while (select.options.length > 1) select.remove(1);
  Object.keys(byDept).sort().forEach(dept => {
    if (byDept[dept] === 0) return;
    const opt = document.createElement("option");
    opt.value = dept;
    opt.textContent = humanize(dept);
    select.appendChild(opt);
  });
  select.addEventListener("change", e => {
    currentDept = e.target.value;
    render();
  });
}

function updateLastSync(iso, errorMsg) {
  const el = document.getElementById("last-sync");
  if (!iso) {
    el.textContent = "";
    return;
  }
  const dt = new Date(iso);
  const stamp = `Last sync: ${dt.toLocaleString()}`;
  el.textContent = errorMsg ? `${stamp} (GitHub sync error: ${errorMsg})` : stamp;
  if (errorMsg) el.style.color = "#dc2626";
}

function render() {
  const filtered = currentDept ? allAgents.filter(a => a.department === currentDept) : allAgents;
  const counts = { "Built": 0, "In Build": 0, "Roadmap": 0 };

  STATUS_COLUMNS.forEach(status => {
    const id = STATUS_TO_ID[status];
    const container = document.getElementById(`cards-${id}`);
    container.innerHTML = "";
    const agents = filtered.filter(a => a.status === status);
    counts[status] = agents.length;
    document.getElementById(`col-${id}`).textContent = agents.length;
    agents
      .sort((a, b) => a.name.localeCompare(b.name))
      .forEach(a => container.appendChild(renderCard(a)));
  });

  document.getElementById("count-built").textContent = counts["Built"];
  document.getElementById("count-in-build").textContent = counts["In Build"];
  document.getElementById("count-roadmap").textContent = counts["Roadmap"];
}

function renderCard(agent) {
  const card = document.createElement("article");
  card.className = "card";
  card.addEventListener("click", () => openModal(agent));

  const repoLink = agent.github && agent.github.repo_url
    ? `<a href="${agent.github.repo_url}" target="_blank" rel="noopener" onclick="event.stopPropagation()">GitHub &rarr;</a>`
    : "";

  const release = agent.github && agent.github.latest_release_tag
    ? `<div class="card-release">Released ${escapeHtml(agent.github.latest_release_tag)}</div>`
    : "";

  const savings = (agent.monthly_savings_low && agent.monthly_savings_high)
    ? `$${agent.monthly_savings_low.toLocaleString()} &ndash; $${agent.monthly_savings_high.toLocaleString()}/mo`
    : `<em>Impact TBD</em>`;

  const tier = agent.tier ? `<span class="badge tier-${agent.tier}">Tier ${agent.tier}</span>` : "";
  const deptBadge = `<span class="badge dept-${escapeAttr(agent.department)}">${humanize(agent.department)}</span>`;

  card.innerHTML = `
    <div class="card-title">
      <span>${escapeHtml(agent.name)}</span>
      ${repoLink}
    </div>
    <div class="card-meta">
      ${deptBadge}
      ${tier}
    </div>
    <div class="card-savings">${savings}</div>
    ${release}
  `;
  return card;
}

function openModal(agent) {
  const modal = document.getElementById("modal");
  const content = document.getElementById("modal-content");

  const list = items => items && items.length
    ? `<ul>${items.map(i => `<li>${escapeHtml(i)}</li>`).join("")}</ul>`
    : `<p><em>None listed.</em></p>`;

  const impact = (agent.monthly_savings_low && agent.monthly_savings_high)
    ? `<strong>$${agent.monthly_savings_low.toLocaleString()} &ndash; $${agent.monthly_savings_high.toLocaleString()}</strong>/month`
    : `<em>TBD &mdash; no client data yet</em>`;

  const hours = agent.time_saved_hours_per_week
    ? ` &middot; ${agent.time_saved_hours_per_week} hrs/week saved`
    : "";

  const featured = agent.featured_clients && agent.featured_clients.length
    ? `<p>${agent.featured_clients.map(escapeHtml).join(", ")}</p>`
    : `<p><em>None yet.</em></p>`;

  const repoBlock = agent.github && agent.github.repo_url
    ? `<p><a href="${agent.github.repo_url}" target="_blank" rel="noopener">View repo on GitHub &rarr;</a>${
        agent.github.latest_release_tag
          ? ` &middot; Latest release: <strong>${escapeHtml(agent.github.latest_release_tag)}</strong>`
          : " &middot; no releases yet"
      }</p>`
    : `<p><em>No GitHub repo yet.</em></p>`;

  content.innerHTML = `
    <button class="close-button" id="close-modal" aria-label="Close">&times;</button>
    <h2>${escapeHtml(agent.name)}</h2>
    <div class="card-meta">
      <span class="badge dept-${escapeAttr(agent.department)}">${humanize(agent.department)}</span>
      ${agent.tier ? `<span class="badge tier-${agent.tier}">Tier ${agent.tier}</span>` : ""}
      <span class="badge">${escapeHtml(agent.status)}</span>
    </div>
    ${repoBlock}
    <div class="modal-section">
      <h3>What it does</h3>
      <p>${escapeHtml(agent.what_it_does || "")}</p>
    </div>
    <div class="modal-section">
      <h3>When the client needs this</h3>
      ${list(agent.when_needed)}
    </div>
    <div class="modal-section">
      <h3>Integrations</h3>
      ${list(agent.integrations)}
    </div>
    <div class="modal-section">
      <h3>Impact</h3>
      <p>${impact}${hours}</p>
    </div>
    <div class="modal-section">
      <h3>Featured clients</h3>
      ${featured}
    </div>
  `;

  modal.classList.remove("hidden");
  document.getElementById("close-modal").addEventListener("click", closeModal);
  document.getElementById("modal-backdrop").addEventListener("click", closeModal);
}

function closeModal() {
  document.getElementById("modal").classList.add("hidden");
}

function humanize(s) {
  if (!s) return "";
  return s.replace(/-/g, " ").replace(/\b\w/g, c => c.toUpperCase());
}

function escapeHtml(text) {
  if (text == null) return "";
  return String(text).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

function escapeAttr(s) {
  return String(s || "").replace(/[^a-z0-9-]/gi, "");
}

document.addEventListener("keydown", e => {
  if (e.key === "Escape") closeModal();
});

loadData();
