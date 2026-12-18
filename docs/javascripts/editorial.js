/* Subtle product-doc UX refinements (navigation.instant compatible) */
(function () {
  function refineSearchPlaceholder() {
    var input = document.querySelector(".md-search__input");
    if (input && !input.dataset.rlEnhanced) {
      input.setAttribute("placeholder", "搜索文档…  ( / )");
      input.dataset.rlEnhanced = "1";
    }
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(refineSearchPlaceholder);
  } else {
    document.addEventListener("DOMContentLoaded", refineSearchPlaceholder);
  }
})();
