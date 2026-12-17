(function () {
  var btn = document.querySelector("[data-nav-toggle]");
  var bar = document.querySelector("[data-nav-bar]");
  if (btn && bar) {
    btn.addEventListener("click", function () {
      bar.classList.toggle("collapsed");
    });
  }
})();