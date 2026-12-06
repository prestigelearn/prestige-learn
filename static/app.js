const dashboard = document.getElementById("dashboard-view");
const chatView = document.getElementById("chat-view");
const pageLabel = document.getElementById("page-label");
const messages = document.getElementById("messages");
const toast = document.getElementById("toast");
let conversation = [];
let busy = false;

function showToast(text) {
  toast.textContent = text;
  toast.classList.add("show");
  setTimeout(() => toast.classList.remove("show"), 2600);
}
function openChat() {
  dashboard.classList.add("hidden");
  chatView.classList.remove("hidden");
  pageLabel.textContent = "AI Tutor";
}
function resetChat() {
  conversation = [];
  messages.innerHTML = `<div class="message assistant"><div class="message-avatar">P</div><div class="message-body"><strong>Prestige</strong><p>Hey! What are you working on today? Tell me a topic, and we'll work through it together.</p></div></div>`;
  dashboard.classList.remove("hidden");
  chatView.classList.add("hidden");
  pageLabel.textContent = "Dashboard";
}
function addMessage(role, text) {
  const row = document.createElement("div");
  row.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = role === "assistant" ? "P" : "S";
  const body = document.createElement("div");
  body.className = "message-body";
  const name = document.createElement("strong");
  name.textContent = role === "assistant" ? "Prestige" : "You";
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  body.append(name, paragraph);
  row.append(avatar, body);
  messages.append(row);
  row.scrollIntoView({behavior:"smooth", block:"end"});
}
async function sendMessage(text) {
  const clean = text.trim();
  if (!clean || busy) return;
  openChat();
  addMessage("user", clean);
  const previousHistory = conversation.slice(-8);
  conversation.push({role:"user", content:clean});
  busy = true;
  const sendButtons = [document.getElementById("send-button"), document.getElementById("chat-send")];
  sendButtons.forEach(button => { if(button) button.disabled = true; });
  const waiting = document.createElement("div");
  waiting.className = "message assistant";
  waiting.innerHTML = `<div class="message-avatar">P</div><div class="message-body"><strong>Prestige</strong><p>Thinking through that...</p></div>`;
  messages.append(waiting);
  try {
    const response = await fetch("/api/chat", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({message:clean, history:previousHistory})
    });
    const data = await response.json();
    waiting.remove();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    conversation.push({role:"assistant", content:data.reply});
    addMessage("assistant", data.reply);
  } catch (error) {
    waiting.remove();
    addMessage("assistant", error.message);
  } finally {
    busy = false;
    sendButtons.forEach(button => { if(button) button.disabled = false; });
  }
}
document.getElementById("chat-form").addEventListener("submit", e => {
  e.preventDefault();
  const input = document.getElementById("message-input");
  const text = input.value;
  input.value = "";
  sendMessage(text);
});
document.getElementById("chat-form-bottom").addEventListener("submit", e => {
  e.preventDefault();
  const input = document.getElementById("chat-input");
  const text = input.value;
  input.value = "";
  sendMessage(text);
});
document.getElementById("new-chat").addEventListener("click", resetChat);
document.querySelectorAll(".feature-card").forEach(card => {
  card.addEventListener("click", () => sendMessage(card.dataset.prompt));
});
document.querySelectorAll(".nav-item").forEach(item => {
  item.addEventListener("click", () => {
    const view = item.dataset.view;
    if (view === "dashboard") resetChat();
    else if (view === "tutor") openChat();
    else showToast("This feature is planned for a future Prestige update.");
    document.querySelectorAll(".nav-item").forEach(nav => nav.classList.toggle("active", nav === item));
  });
});
document.getElementById("mobile-menu").addEventListener("click", () => {
  document.getElementById("sidebar").classList.toggle("open");
});
document.getElementById("message-input").addEventListener("keydown", e => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    document.getElementById("chat-form").requestSubmit();
  }
});
document.getElementById("chat-input").addEventListener("keydown", e => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    document.getElementById("chat-form-bottom").requestSubmit();
  }
});
