/* Keep Material's navigation, palette, and search state behind native controls. */
(() => {
  "use strict";

  const names = {
    "zh-tw": ["開啟選單", "搜尋", "切換深色", "切換淺色"],
    "zh-hans": ["打开菜单", "搜索", "切换深色", "切换浅色"],
    en: ["Open navigation", "Search", "Switch to dark mode", "Switch to light mode"],
  };
  // Match Material's breakpoint for the primary sidebar.
  const mobileDrawer = matchMedia("(max-width: 76.234375em)");
  let dispose = () => {};

  function useButton(header, toggle, label) {
    const id = toggle.id;
    let button = header.querySelector('[data-aaz-toggle="' + id + '"]');
    if (!button) {
      const original = header.querySelector('label.md-header__button[for="' + id + '"]');
      if (!original) return null;
      button = document.createElement("button");
      button.type = "button";
      button.className = original.className + " aaz-icon-control";
      button.dataset.aazToggle = id;
      // Material still locates these labels when mounting search after navigation.
      button.append(...[...original.childNodes].map((node) => node.cloneNode(true)));
      original.hidden = true;
      original.after(button);
    }
    button.setAttribute("aria-label", label);
    return button;
  }

  function setExpanded(button, open) {
    button.setAttribute("aria-expanded", String(open));
  }

  function enhanceHeader() {
    dispose();
    const header = document.querySelector('[data-md-component="header"]');
    const drawer = document.getElementById("__drawer");
    const search = document.getElementById("__search");
    const sidebar = document.querySelector(".md-sidebar--primary");
    const searchPanel = header?.querySelector('[data-md-component="search"]');
    const searchInput = searchPanel?.querySelector('[data-md-component="search-query"]');
    if (!header || !drawer || !search || !sidebar || !searchPanel || !searchInput) return;

    const lang = document.documentElement.lang.toLowerCase();
    const [menuLabel, searchLabel, darkLabel, lightLabel] = names[lang] || names.en;
    const menuButton = useButton(header, drawer, menuLabel);
    const searchButton = useButton(header, search, searchLabel);
    if (!menuButton || !searchButton) return;
    const controller = new AbortController();
    const listen = { signal: controller.signal };

    sidebar.id ||= "aaz-mobile-navigation";
    sidebar.tabIndex = -1;
    menuButton.setAttribute("aria-controls", sidebar.id);
    searchPanel.id ||= "aaz-search-panel";
    searchPanel.setAttribute("aria-label", searchLabel);
    searchButton.setAttribute("aria-controls", searchPanel.id);
    if (!searchButton.querySelector("span")) searchButton.append(document.createElement("span"));
    searchButton.querySelector("span").textContent = searchLabel;

    function syncDrawer() {
      const open = mobileDrawer.matches && drawer.checked;
      sidebar.inert = mobileDrawer.matches && !open;
      setExpanded(menuButton, open);
    }

    function syncSearch() {
      searchPanel.hidden = !search.checked;
      searchButton.hidden = search.checked;
      setExpanded(searchButton, search.checked);
    }

    menuButton.addEventListener("click", () => {
      drawer.click();
      if (drawer.checked) sidebar.focus({ preventScroll: true });
    }, listen);
    drawer.addEventListener("change", syncDrawer, listen);
    mobileDrawer.addEventListener("change", () => {
      if (!mobileDrawer.matches && drawer.checked) drawer.click();
      syncDrawer();
    }, listen);

    searchButton.addEventListener("click", () => search.click(), listen);
    search.addEventListener("change", () => {
      const returnFocus = !search.checked &&
        (searchPanel.contains(document.activeElement) || document.activeElement === document.body);
      syncSearch();
      if (search.checked) searchInput.focus();
      else if (returnFocus) searchButton.focus({ preventScroll: true });
    }, listen);

    const language = header.querySelector(".md-select");
    const languageButton = language?.querySelector("button");
    const languagePanel = language?.querySelector(".md-select__inner");

    function showLanguages(open) {
      if (!languageButton || !languagePanel) return;
      languagePanel.hidden = !open;
      setExpanded(languageButton, open);
    }

    if (languageButton && languagePanel) {
      language.dataset.aazDisclosure = "";
      languagePanel.id ||= "aaz-language-options";
      languageButton.type = "button";
      languageButton.setAttribute("aria-controls", languagePanel.id);
      languagePanel.querySelectorAll("a[hreflang]").forEach((link) => {
        // Cross-locale navigation needs the matching document language and search index.
        link.target = "_self";
        // Moving to another page keeps the header, so each choice has to follow the page.
        const translation = document.head.querySelector(
          'link[rel="alternate"][hreflang="' + link.hreflang + '"]');
        if (translation) link.href = new URL(translation.href).pathname;
        if (link.hreflang.toLowerCase() === lang) link.setAttribute("aria-current", "page");
        else link.removeAttribute("aria-current");
      });
      languageButton.addEventListener("click", () => showLanguages(languagePanel.hidden), listen);
      language.addEventListener("focusout", (event) => {
        if (!language.contains(event.relatedTarget)) showLanguages(false);
      }, listen);
      document.addEventListener("click", (event) => {
        if (!language.contains(event.target)) showLanguages(false);
      }, listen);
      showLanguages(false);
    }

    const palette = header.querySelector('[data-md-component="palette"]');
    const radios = [...(palette?.querySelectorAll('input[name="__palette"]') || [])];
    const choices = {
      default: { target: "slate", label: darkLabel },
      slate: { target: "default", label: lightLabel },
    };
    let themeObserver;

    if (radios.length === 2) {
      const button = palette.querySelector(".aaz-theme-toggle") || document.createElement("button");
      button.type = "button";
      button.className = "md-header__button md-icon aaz-icon-control aaz-theme-toggle";
      palette.append(button);
      palette.dataset.aazPalette = "";
      radios.forEach((radio) => {
        radio.tabIndex = -1;
        radio.setAttribute("aria-hidden", "true");
      });

      const choice = () => choices[document.body.dataset.mdColorScheme] || choices.default;
      const target = () => radios.find((radio) => radio.dataset.mdColorScheme === choice().target);
      const syncTheme = () => {
        const label = palette.querySelector('label[for="' + target()?.id + '"]');
        const icon = label?.querySelector("svg");
        if (icon) button.replaceChildren(icon.cloneNode(true));
        button.setAttribute("aria-label", choice().label);
        button.title = choice().label;
      };
      // Material also handles Enter on the palette form for its hidden radios.
      button.addEventListener("keydown", (event) => {
        if (event.key === "Enter") event.stopPropagation();
      }, listen);
      button.addEventListener("click", () => target()?.click(), listen);
      themeObserver = new MutationObserver(syncTheme);
      themeObserver.observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
      syncTheme();
    }

    document.addEventListener("keydown", (event) => {
      // Material's shortcuts focus its original input. Open the hidden panel
      // first, so that the same shortcuts still work with the search button.
      if (["f", "s", "/"].includes(event.key) && !search.checked && !drawer.checked &&
          languagePanel?.hidden !== false &&
          !event.altKey && !event.ctrlKey && !event.metaKey &&
          !event.target.closest?.("input, textarea, select, [contenteditable]")) {
        event.preventDefault();
        event.stopPropagation();
        searchButton.click();
        searchInput.select();
        return;
      }
      if (event.key === "Tab") {
        // Material normally dismisses search on Tab. Keep native Tab traversal
        // inside this explicitly opened panel instead.
        if (search.checked) event.stopPropagation();
        const panel = search.checked ? searchPanel
          : mobileDrawer.matches && drawer.checked ? sidebar : null;
        if (!panel) return;
        const controls = [...panel.querySelectorAll("a[href], button, input, [tabindex]")]
          .filter((item) => item.tabIndex >= 0 && !item.disabled &&
            item.getClientRects().length && getComputedStyle(item).visibility === "visible");
        const first = controls[0];
        const last = controls.at(-1);
        const focus = document.activeElement;
        if (first && ((event.shiftKey && (focus === first || focus === panel)) ||
            (!event.shiftKey && focus === last) || !panel.contains(focus))) {
          event.preventDefault();
          (event.shiftKey ? last : first).focus();
        }
        return;
      }
      if (event.key !== "Escape") return;
      if (search.checked) {
        search.click();
        searchButton.focus({ preventScroll: true });
      } else if (languagePanel && !languagePanel.hidden) {
        showLanguages(false);
        languageButton.focus({ preventScroll: true });
      } else if (mobileDrawer.matches && drawer.checked) {
        drawer.click();
        menuButton.focus({ preventScroll: true });
      } else return;
      event.preventDefault();
      event.stopPropagation();
    }, { capture: true, ...listen });

    syncDrawer();
    syncSearch();
    dispose = () => {
      controller.abort();
      themeObserver?.disconnect();
    };
  }

  // The theme changes only the article, and it sends a link to another language to that
  // language's home page. Load such a page in full, so its header and search come with it.
  const folder = (url) => url.pathname.match(/\/(en|zh-Hans)\//)?.[1];
  document.addEventListener("click", (event) => {
    const link = event.target.closest?.("a[href]");
    if (!link || link.target || link.origin !== location.origin) return;
    if (folder(link) !== folder(location)) link.target = "_self";
  }, true);

  if (typeof document$ !== "undefined") document$.subscribe(enhanceHeader);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", enhanceHeader, { once: true });
  else enhanceHeader();
})();
