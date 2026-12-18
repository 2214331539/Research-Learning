/* Minimal search placeholder polish (compatible with navigation.instant) */
(function () {
  function refineSearch() {
    var input = document.querySelector(".md-search__input");
    if (input && !input.dataset.rlReady) {
      input.setAttribute("placeholder", "搜索文档…");
      input.dataset.rlReady = "1";
    }
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(refineSearch);
  } else {
    document.addEventListener("DOMContentLoaded", refineSearch);
  }
})();
