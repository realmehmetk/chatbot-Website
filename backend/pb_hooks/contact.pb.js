const RATE_LIMIT_WINDOW_MS = 60 * 1000;
const RATE_LIMIT_MAX = 5;
const rateLimitStore = {};

function getClientIp(c) {
    try {
        const forwarded = c.request?.headers?.get?.("X-Forwarded-For") ||
            c.request?.headers?.Get?.("X-Forwarded-For");
        if (forwarded) {
            return forwarded.split(",")[0].trim();
        }
    } catch (_) {
        // Header okuma hatalarini goz ardi et ve diger yontemlere don.
    }

    return c.request?.remoteIP || (typeof c.remoteIP === "function" ? c.remoteIP() : "unknown");
}

function checkRateLimit(ip) {
    const now = Date.now();
    let entry = rateLimitStore[ip];

    if (!entry || now > entry.resetAt) {
        entry = { count: 0, resetAt: now + RATE_LIMIT_WINDOW_MS };
    }

    entry.count += 1;
    rateLimitStore[ip] = entry;

    if (entry.count > RATE_LIMIT_MAX) {
        return { allowed: false, retryAfter: Math.ceil((entry.resetAt - now) / 1000) };
    }

    return { allowed: true };
}

function normalizeText(value, maxLength) {
    if (!value) return "";
    const text = String(value).trim();
    if (text.length > maxLength) return text.slice(0, maxLength);
    return text;
}

function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

function escapeHtml(value) {
    return String(value)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

routerAdd("POST", "/api/contact", (c) => {
    try {
        const data = new DynamicModel({
            name: "",
            email: "",
            subject: "",
            message: ""
        });

        c.bindBody(data);

        const clientIp = getClientIp(c);
        const rateResult = checkRateLimit(clientIp);
        if (!rateResult.allowed) {
            return c.json(429, {
                message: "Too many requests. Please try again later.",
                retryAfterSeconds: rateResult.retryAfter
            });
        }

        console.log("Contact API received data:", JSON.stringify(data));

        const email = normalizeText(data.email, 254);
        const message = normalizeText(data.message, 2000);
        const name = normalizeText(data.name, 100);
        const subject = normalizeText(data.subject, 150);

        if (!email || !message) {
            console.log("Validation failed: Email or message missing");
            return c.json(400, { message: "Email and message are required" });
        }

        if (!isValidEmail(email)) {
            return c.json(400, { message: "Invalid email format" });
        }

        if (message.length < 5) {
            return c.json(400, { message: "Message is too short" });
        }

        const resendApiKey = $os.getenv("RESEND_API_KEY");
        if (!resendApiKey) {
            return c.json(500, { message: "Email service is not configured" });
        }

        const fromAddress = $os.getenv("RESEND_FROM") || "Acme <onboarding@resend.dev>";
        const toAddress = $os.getenv("RESEND_TO") || "hasanhuseyinyolcu25@gmail.com";

        const res = $http.send({
            url: "https://api.resend.com/emails",
            method: "POST",
            headers: {
                "Authorization": "Bearer " + resendApiKey,
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                from: fromAddress,
                to: [toAddress],
                reply_to: email,
                subject: subject || "Yeni İletişim Formu Mesajı",
                html: `
                    <h3>Yeni İletişim Mesajı</h3>
                    <p><strong>Gönderen:</strong> ${escapeHtml(name || "Isimsiz")} (${escapeHtml(email)})</p>
                    <p><strong>Konu:</strong> ${escapeHtml(subject || "Konu Yok")}</p>
                    <p><strong>Mesaj:</strong></p>
                    <p>${escapeHtml(message)}</p>
                `
            }),
            timeout: 10
        });

        if (res.statusCode >= 400) {
            console.log("Resend Error Response:", res.raw);
            throw new Error("Resend API Error: " + res.raw);
        }

        return c.json(200, { success: true, message: "Email sent successfully" });

    } catch (err) {
        console.log("Contact Hook Error:", err.toString());
        // Dahili hatalarda 500 dondurerek istemcinin bunun dogrulama hatasi olmadigini anlamasini sagla.
        return c.json(500, { message: "Internal Server Error", details: err.message });
    }
});
