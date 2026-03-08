/**
 * Ege AI Chatbot Widget
 * FastAPI backend (/api/chat) ile iletişim kurar.
 * Konfigürasyon: window.APP_CONFIG.CHATBOT_API_URL
 */
(function () {
    "use strict";

    /* ── CONFIG ─────────────────────────────────────── */
    const CHATBOT_API_URL =
        (window.APP_CONFIG && window.APP_CONFIG.CHATBOT_API_URL)
            ? window.APP_CONFIG.CHATBOT_API_URL
            : "http://127.0.0.1:8000";

    const ENDPOINT = CHATBOT_API_URL + "/api/chat";
    const PROVIDER = "gemini"; // veya "openai"

    /* ── STATE ──────────────────────────────────────── */
    let chatHistory = []; // { role: "user"|"assistant", content: "..." }
    let isLoading = false;

    /* ── DOM REFERENCES ─────────────────────────────── */
    const toggleBtn = document.getElementById("chatbot-toggle-btn");
    const chatWindow = document.getElementById("chatbot-window");
    const messagesEl = document.getElementById("chatbot-messages");
    const inputEl = document.getElementById("chatbot-input");
    const sendBtn = document.getElementById("chatbot-send-btn");
    const clearBtn = document.getElementById("chatbot-clear-btn");

    if (!toggleBtn || !chatWindow) return; // widget HTML yok, çık

    /* ── HELPERS ─────────────────────────────────────── */
    function escapeHtml(text) {
        const d = document.createElement("div");
        d.textContent = text;
        return d.innerHTML;
    }

    function scrollBottom() {
        messagesEl.scrollTop = messagesEl.scrollHeight;
    }

    /* ── RENDER MESSAGES ─────────────────────────────── */
    function appendMessage(role, content, isError = false) {
        const wrap = document.createElement("div");
        wrap.className = "cb-msg " + (role === "user" ? "cb-user" : "cb-bot") + (isError ? " cb-error" : "");

        const icon = document.createElement("div");
        icon.className = "cb-msg-icon";
        icon.innerHTML = role === "user"
            ? '<i class="fa fa-user"></i>'
            : '<i class="fa fa-robot"></i>';

        const bubble = document.createElement("div");
        bubble.className = "cb-bubble";
        bubble.innerHTML = escapeHtml(content);

        wrap.appendChild(icon);
        wrap.appendChild(bubble);
        messagesEl.appendChild(wrap);
        scrollBottom();
        return wrap;
    }

    function showTyping() {
        const wrap = document.createElement("div");
        wrap.className = "cb-msg cb-bot cb-typing";
        wrap.id = "cb-typing-indicator";
        wrap.innerHTML = `
            <div class="cb-msg-icon"><i class="fa fa-robot"></i></div>
            <div class="cb-bubble">
                <div class="cb-typing-dot"></div>
                <div class="cb-typing-dot"></div>
                <div class="cb-typing-dot"></div>
            </div>`;
        messagesEl.appendChild(wrap);
        scrollBottom();
    }

    function hideTyping() {
        const el = document.getElementById("cb-typing-indicator");
        if (el) el.remove();
    }

    /* ── SEND MESSAGE ────────────────────────────────── */
    async function sendMessage() {
        if (isLoading) return;
        const text = inputEl.value.trim();
        if (!text) return;

        // UI
        inputEl.value = "";
        inputEl.style.height = "auto";
        appendMessage("user", text);

        // Update history
        chatHistory.push({ role: "user", content: text });

        // Loading state
        isLoading = true;
        sendBtn.disabled = true;
        showTyping();

        try {
            const res = await fetch(ENDPOINT, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    messages: chatHistory,
                    provider: PROVIDER
                })
            });

            if (!res.ok) {
                throw new Error("Sunucu hatası: " + res.status);
            }

            const data = await res.json();
            const botReply = data.response || "Üzgünüm, bir cevap alamadım.";

            hideTyping();
            appendMessage("assistant", botReply);
            chatHistory.push({ role: "assistant", content: botReply });

        } catch (err) {
            hideTyping();
            const msg = err.message.includes("Failed to fetch")
                ? "Bağlantı hatası! Chatbot arkayüzü çalışıyor mu? (127.0.0.1:8000)"
                : "Hata: " + err.message;
            appendMessage("assistant", msg, true);
        } finally {
            isLoading = false;
            sendBtn.disabled = false;
            inputEl.focus();
        }
    }

    /* ── CLEAR HISTORY ───────────────────────────────── */
    function clearHistory() {
        chatHistory = [];
        messagesEl.innerHTML = "";
        renderWelcome();
    }

    /* ── WELCOME MESSAGE ─────────────────────────────── */
    function renderWelcome() {
        const w = document.createElement("div");
        w.className = "cb-welcome";
        w.innerHTML = `
            <strong>👋 Merhaba! Ben Ege AI Asistanı</strong>
            Ege Yapay Zeka Topluluğu hakkında sorularını yanıtlamaya hazırım.
        `;
        messagesEl.appendChild(w);
    }

    /* ── TOGGLE WINDOW ───────────────────────────────── */
    let firstOpen = true;
    function toggleWindow() {
        const isOpen = chatWindow.classList.toggle("is-open");
        toggleBtn.classList.toggle("is-open", isOpen);

        // Remove notification badge on first open
        const badge = toggleBtn.querySelector(".cb-badge");
        if (badge) badge.remove();

        if (isOpen) {
            if (firstOpen) {
                renderWelcome();
                firstOpen = false;
            }
            inputEl.focus();
        }
    }

    /* ── AUTO-RESIZE TEXTAREA ────────────────────────── */
    inputEl.addEventListener("input", function () {
        this.style.height = "auto";
        this.style.height = Math.min(this.scrollHeight, 100) + "px";
    });

    /* ── KEYBOARD: Enter to send, Shift+Enter newline ── */
    inputEl.addEventListener("keydown", function (e) {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    /* ── EVENT LISTENERS ─────────────────────────────── */
    toggleBtn.addEventListener("click", toggleWindow);
    sendBtn.addEventListener("click", sendMessage);
    clearBtn.addEventListener("click", clearHistory);

    // Close when clicking outside
    document.addEventListener("click", function (e) {
        if (
            chatWindow.classList.contains("is-open") &&
            !chatWindow.contains(e.target) &&
            !toggleBtn.contains(e.target)
        ) {
            toggleWindow();
        }
    });

})();
