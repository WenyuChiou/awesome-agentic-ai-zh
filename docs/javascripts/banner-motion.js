/* One progressive enhancement for normal loads and Material instant navigation. */
(() => {
  "use strict";
  if (window.__aazBannerMotionInitialized) return;
  window.__aazBannerMotionInitialized = true;

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let userPaused = false;

  function renderBanners() {
    const darkTheme = document.body?.dataset.mdColorScheme === "slate";
    const playing = !reducedMotion.matches && !userPaused;
    document.querySelectorAll("a[data-aaz-dark-href]").forEach((link) => {
      const href = darkTheme ? link.dataset.aazDarkHref : link.dataset.aazLightHref;
      if (link.getAttribute("href") !== href) link.setAttribute("href", href);
    });
    document.querySelectorAll(".aaz-banner").forEach((banner) => {
      const image = banner.querySelector("img");
      const button = banner.querySelector(".aaz-banner__toggle");
      const original = banner.querySelector(".aaz-banner__original");
      if (!image || !button || !original) return;

      const dark = darkTheme && banner.dataset.darkSrc;
      const src = dark || (playing ? banner.dataset.animatedSrc : banner.dataset.staticSrc);
      // Repeated document$ emissions must not restart the SVG animation.
      if (image.getAttribute("src") !== src) image.setAttribute("src", src);
      original.setAttribute("href", src);
      banner.querySelector(".aaz-diagram__image-link")?.setAttribute("href", src);
      button.textContent = reducedMotion.matches
        ? banner.dataset.reducedLabel
        : playing ? banner.dataset.stopLabel : banner.dataset.playLabel;
      button.disabled = reducedMotion.matches;
      button.hidden = Boolean(dark);
    });
  }

  // Delegation avoids retaining removed pages or adding a listener on every visit.
  document.addEventListener("click", (event) => {
    const button = event.target.closest?.(".aaz-banner__toggle");
    if (!button || !button.closest(".aaz-banner") || button.disabled) return;
    userPaused = !userPaused;
    renderBanners();
  });
  function watchTheme() {
    new MutationObserver(renderBanners).observe(document.body, {
      attributes: true,
      attributeFilter: ["data-md-color-scheme"],
    });
    renderBanners();
  }

  reducedMotion.addEventListener("change", renderBanners);
  if (typeof document$ !== "undefined") document$.subscribe(renderBanners);
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", watchTheme, { once: true });
  } else {
    watchTheme();
  }
})();
