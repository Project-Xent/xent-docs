(function () {
  function attachCopyButtons() {
    var blocks = document.querySelectorAll("div.highlight");
    for (var i = 0; i < blocks.length; i++) {
      var block = blocks[i];
      if (block.querySelector(".copy-btn")) continue;
      var pre = block.querySelector("pre");
      if (!pre) continue;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-btn";
      btn.textContent = "Copy";
      btn.setAttribute("aria-label", "Copy code");
      (function (button, target) {
        button.addEventListener("click", function () {
          var text = target.innerText || target.textContent || "";
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(function () {
              flash(button);
            });
          } else {
            var ta = document.createElement("textarea");
            ta.value = text;
            ta.style.position = "fixed";
            ta.style.opacity = "0";
            document.body.appendChild(ta);
            ta.select();
            try { document.execCommand("copy"); flash(button); } catch (e) {}
            document.body.removeChild(ta);
          }
        });
      })(btn, pre);
      block.appendChild(btn);
    }
  }
  function flash(btn) {
    btn.textContent = "Copied";
    btn.classList.add("copied");
    setTimeout(function () {
      btn.textContent = "Copy";
      btn.classList.remove("copied");
    }, 1400);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", attachCopyButtons);
  } else {
    attachCopyButtons();
  }
})();
