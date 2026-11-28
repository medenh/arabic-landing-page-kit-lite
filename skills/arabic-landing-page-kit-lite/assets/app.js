"use strict";
(() => {
  const form = document.getElementById("enquiry-form");
  const dialog = document.getElementById("request-dialog");
  const summary = document.getElementById("request-summary");
  const status = document.getElementById("copy-status");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const name = String(data.get("name") || "").trim();
    const service = String(data.get("service") || "").trim();
    const details = String(data.get("details") || "").trim();
    if (details.length < 10) {
      document.getElementById("details").setCustomValidity("اكتب وصفًا من عشرة أحرف على الأقل.");
      form.reportValidity();
      return;
    }
    summary.value = ["ملخص طلب — معاينة محلية لم تُرسل", name ? "الاسم: " + name : "", "الخدمة: " + service, "الفكرة: " + details].filter(Boolean).join("\n\n");
    status.textContent = "";
    dialog.showModal();
  });
  document.getElementById("details").addEventListener("input", (event) => event.target.setCustomValidity(""));
  document.getElementById("preview-button").disabled = false;
  document.getElementById("copy-summary").addEventListener("click", async () => {
    try {
      if (!navigator.clipboard || !window.isSecureContext) throw new Error("manual");
      await navigator.clipboard.writeText(summary.value);
      status.textContent = "تم نسخ الملخص على جهازك. لم يتم إرساله.";
    } catch (_) {
      summary.focus();
      summary.select();
      status.textContent = "الملخص محدد الآن؛ استخدم أمر النسخ في جهازك. لم يتم إرساله.";
    }
  });
  document.getElementById("download-summary").addEventListener("click", () => {
    const url = URL.createObjectURL(new Blob(["\uFEFF" + summary.value], {type: "text/plain;charset=utf-8"}));
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = "request-preview.txt";
    document.body.appendChild(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = "بدأ تنزيل ملف محلي. لم يتم إرسال الطلب.";
  });
})();
