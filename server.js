// Shine Theory static host + contact-form mail relay via Brevo HTTP API (443 — SMTP egress dead on Railway).
// Canonical funnel lines (websites-build canon 2026-11-28): token parsed from URLSearchParams,
// OPEN logged ONLY on the /open pixel route, JSON payload with ISO ts.
const http = require("http");
const fs = require("fs");
const path = require("path");

const PUBLIC = path.join(__dirname, "public");
const MIME = {
  ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "application/javascript",
  ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".xml": "application/xml",
  ".txt": "text/plain", ".gif": "image/gif", ".ico": "image/x-icon",
};
const SITE = "shine-theory-brooklyn-mi";
const PORT = process.env.PORT || 8080;
const BREVO_KEY = process.env.BREVO_API_KEY || "";
// Lane mailbox alias (websites profile) receives site contact mail.
const MAIL_ALIAS = "jarvis+websites@onsmalltalk.com";
const MAIL_TO = process.env.MAIL_TO || MAIL_ALIAS;
const MAIL_TO_NAME = process.env.MAIL_TO_NAME || "Websites Desk";

const server = http.createServer((req, res) => {
  res.setHeader('x-robots-tag', 'noindex, nofollow');
  const urlPath = (req.url || "/").split("?")[0];
  const sp = new URLSearchParams((req.url || "").split("?")[1] || "");

  if (urlPath === "/healthz") { res.writeHead(200, { "Content-Type": "text/plain" }); return res.end("ok\n"); }

  // Open-pixel route (email-tracked 1x1). Alias /open -> shared silent pixel bytes; the
  // funnel OPEN event fires ONLY here, never on asset loads; footer /pixel.gif stays silent.
  if (urlPath === "/open") {
    try {
      fs.readFile(path.join(PUBLIC, "pixel.gif"), (e, d) => {
        if (e) { res.writeHead(404); return res.end(); }
        res.writeHead(200, { "Content-Type": "image/gif", "Cache-Control": "no-store" });
        res.end(d);
      });
    } catch (e) { res.writeHead(404); res.end(); }
    try {
      console.log("OPEN " + SITE + " " + JSON.stringify({
        t: sp.get("t") || "none",
        ua: (req.headers["user-agent"] || "").slice(0, 60),
        ts: new Date().toISOString(),
      }));
    } catch (e) { console.log("OPEN " + SITE + " " + JSON.stringify({ t: "none", err: String(e), ts: new Date().toISOString() })); }
    return;
  }

  // Click capture — any GET/HEAD whose query carries utm_ (email link clicks).
  if ((req.method === "GET" || req.method === "HEAD") && (req.url || "").includes("utm_")) {
    try {
      console.log("CLICK " + SITE + " " + JSON.stringify({
        c: sp.get("utm_content") || "none", path: urlPath.slice(0, 90),
        ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString(),
      }));
    } catch (e) {}
  }

  if (req.method === "POST" && urlPath === "/contact") {
    let body = "";
    req.on("data", (c) => { if (body.length < 64000) body += c; });
    req.on("end", async () => {
      const params = new URLSearchParams(body);
      const name = (params.get("name") || "").trim().slice(0, 120);
      const phone = (params.get("phone") || "").trim().slice(0, 40);
      const email = (params.get("email") || "").trim().slice(0, 160);
      const message = (params.get("message") || "").trim().slice(0, 2000);
      const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim();
      if (phone || email) {
        try {
          if (!BREVO_KEY) throw new Error("missing BREVO_API_KEY");
          const html = `<p><b>From:</b> ${esc(name)} ${esc(phone ? phone : "")} ${esc(email ? "(" + email + ")" : "")}</p>` +
            `<p>IP: ${esc(ip)}</p><hr><p>${esc(message).replace(/\n/g, "<br>")}</p>` +
            `<p style="color:#888;font-size:12px">via Shine Theory website contact form</p>`;
          const r = await fetch("https://api.brevo.com/v3/smtp/email", {
            method: "POST",
            headers: { "Content-Type": "application/json", "api-key": BREVO_KEY },
            body: JSON.stringify({
              sender: { name: "Shine Theory", email: MAIL_ALIAS },
              to: [{ name: MAIL_TO_NAME, email: MAIL_TO }],
              replyTo: email && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) ? { name, email } : { name: "Shine Theory Website", email: MAIL_ALIAS },
              subject: "[Shine Theory] website contact from " + (name || "a visitor"),
              htmlContent: html,
            }),
          });
          if (!r.ok) throw new Error("HTTP " + r.status + " " + (await r.text()).slice(0, 160));
          console.log("MAILSENT " + SITE + " " + JSON.stringify({ ip, ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString() }));
        } catch (e) {
          console.log("MAILERR " + SITE + " " + JSON.stringify({ err: String(e), ts: new Date().toISOString() }));
          res.writeHead(502, { "Content-Type": "text/html; charset=utf-8" });
          return res.end("<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=robots content='noindex, nofollow'><title>Message — Shine Theory</title><link rel=stylesheet href=/style.css></head><body><main><section class=pagehead><div class=wrap><h1>We couldn&rsquo;t send that</h1><p class=lede>Try again in a moment, or call the salon at <a class=telbig href='tel:+15179441237'>(517) 944-1237</a>.</p></div></section></main></body></html>");
        }
      }
      res.writeHead(303, { Location: "/thanks" });
      res.end();
    });
    return;
  }

  let p = urlPath === "/" ? "/index.html" : urlPath;
  if (!path.extname(p)) p += ".html";
  const file = path.normalize(path.join(PUBLIC, p));
  if (!file.startsWith(PUBLIC)) { res.writeHead(403); return res.end(); }
  fs.readFile(file, (e, data) => {
    if (e) {
      fs.readFile(path.join(PUBLIC, "404.html"), (e2, d2) => {
        res.writeHead(404, { "Content-Type": "text/html; charset=utf-8" });
        res.end(e2 ? "<h1>404</h1>" : d2);
      });
      return;
    }
    res.writeHead(200, { "Content-Type": MIME[path.extname(file)] || "application/octet-stream" });
    res.end(req.method === "HEAD" ? undefined : data);
  });
});

function esc(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

server.listen(PORT, () => console.log("Shine Theory static host on :" + PORT));
