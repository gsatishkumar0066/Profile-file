const STORAGE_KEY = "devmetrics_demo_tasks_v1";

const DEFAULT_TASKS = [
  { id: 1, title: "Design REST API endpoints for tasks", priority: "High", status: "Done" },
  { id: 2, title: "Add SQLite migrations and unit tests", priority: "High", status: "In Progress" },
  { id: 3, title: "Configure GitHub Actions CI workflow", priority: "Medium", status: "Done" },
  { id: 4, title: "Write architecture notes in README", priority: "Low", status: "Todo" },
];

let tasks = loadTasks();

function loadTasks() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    return saved ? JSON.parse(saved) : [...DEFAULT_TASKS];
  } catch {
    return [...DEFAULT_TASKS];
  }
}

function saveTasks() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

function render() {
  const total = tasks.length;
  const active = tasks.filter((t) => t.status === "In Progress").length;
  const done = tasks.filter((t) => t.status === "Done").length;
  const rate = total === 0 ? 0 : Math.round((done / total) * 100);

  document.getElementById("kpiTotal").textContent = total;
  document.getElementById("kpiActive").textContent = active;
  document.getElementById("kpiDone").textContent = done;
  document.getElementById("kpiRate").textContent = `${rate}%`;

  const query = document.getElementById("searchInput").value.trim().toLowerCase();
  const statusFilter = document.getElementById("statusFilter").value;

  const visible = tasks.filter((t) => {
    const matchesStatus = statusFilter === "All" || t.status === statusFilter;
    const matchesQuery = !query || t.title.toLowerCase().includes(query);
    return matchesStatus && matchesQuery;
  });

  const tbody = document.getElementById("taskRows");
  if (visible.length === 0) {
    tbody.innerHTML = `<tr><td colspan="4" style="text-align:center;color:var(--muted);">No matching tasks.</td></tr>`;
    return;
  }

  tbody.innerHTML = visible
    .map(
      (t) => `
      <tr>
        <td>${escapeHtml(t.title)}</td>
        <td><span class="badge ${t.priority.toLowerCase()}">${t.priority}</span></td>
        <td>${t.status}</td>
        <td class="right">
          <button class="btn secondary small" onclick="cycleStatus(${t.id})">Next Status</button>
          <button class="btn secondary small" onclick="removeTask(${t.id})">Delete</button>
        </td>
      </tr>`
    )
    .join("");
}

function cycleStatus(id) {
  const order = ["Todo", "In Progress", "Done"];
  tasks = tasks.map((t) => {
    if (t.id !== id) return t;
    const next = order[(order.indexOf(t.status) + 1) % order.length];
    return { ...t, status: next };
  });
  saveTasks();
  render();
}

function removeTask(id) {
  tasks = tasks.filter((t) => t.id !== id);
  saveTasks();
  render();
}

document.getElementById("taskForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const titleEl = document.getElementById("taskTitle");
  const title = titleEl.value.trim();
  if (!title) return;
  const nextId = tasks.length ? Math.max(...tasks.map((t) => t.id)) + 1 : 1;
  tasks.unshift({
    id: nextId,
    title,
    priority: document.getElementById("taskPriority").value,
    status: document.getElementById("taskStatus").value,
  });
  titleEl.value = "";
  saveTasks();
  render();
});

document.getElementById("searchInput").addEventListener("input", render);
document.getElementById("statusFilter").addEventListener("change", render);
document.getElementById("themeToggle").addEventListener("click", () => {
  document.body.classList.toggle("dark");
});
document.getElementById("resetDemo").addEventListener("click", () => {
  tasks = [...DEFAULT_TASKS];
  saveTasks();
  render();
});

render();
