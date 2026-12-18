// Build the mailto link at runtime so the address is not plain text in the HTML.
document.querySelectorAll("[data-email-user]").forEach(function (el) {
  var addr = el.dataset.emailUser + "@" + el.dataset.emailDomain;
  var a = document.createElement("a");
  a.href = "mailto:" + addr;
  a.textContent = addr;
  el.replaceChildren(a);
});
