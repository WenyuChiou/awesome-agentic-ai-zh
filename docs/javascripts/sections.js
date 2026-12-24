// Long pages open with one line for each section. A link still leads to the exact place,
// and a page a reader comes back to looks the way they left it.
(() => {
  let left = new Map(); // Page address, then which of its sections were open.
  let shown = "";
  // This tab remembers them, so a reload does not close what the reader opened. In private mode it may not.
  try { left = new Map(JSON.parse(sessionStorage.getItem("aaz-folds") || "[]")); } catch { /* Start with an empty list. */ }
  const keep = () => { try { sessionStorage.setItem("aaz-folds", JSON.stringify([...left])); } catch { /* The list above still works. */ } };

  // Open everything around the linked place, then bring it into view.
  function reveal(move = false) {
    let target = null;
    try {
      const name = decodeURIComponent(location.hash.slice(1));
      target = document.getElementById(name) || document.getElementsByName(name)[0]; // Stage 1 names some of its targets.
    } catch { return; }
    if (!target?.closest(".md-content")) return;
    // A link target on a line of its own names the box right below it.
    const line = target.closest("p");
    const below = line && !line.textContent.trim() ? line.nextElementSibling : null;
    const nearest = below?.matches("details") ? below : target.closest("details");
    for (let box = nearest; box; box = box.parentElement.closest("details")) {
      if (!box.open) { box.open = true; move = true; }
    }
    if (move) target.scrollIntoView();
  }

  function mount() {
    const page = location.pathname;
    const visited = history.state; // The theme keeps the scroll position of a visited page here.
    const folds = [...document.querySelectorAll(".md-content details.aaz-fold")];
    // On the first page only a reload or the back button brings the old rows back. A new visit starts fresh.
    const back = shown ? visited || page === shown
      : ["reload", "back_forward"].includes(performance.getEntriesByType("navigation")[0]?.type);
    if (back) left.get(page)?.forEach((open, index) => { if (folds[index]) folds[index].open = open; });
    shown = page;

    // The theme also measures titles inside closed sections and boxes. Tell the contents list which ones those are.
    // A phone shows the same list inside the menu.
    const links = [...document.querySelectorAll(".md-nav--secondary a[href*='#']")];
    const contents = () => links.forEach(link => {
      const title = document.getElementById(decodeURIComponent(link.hash.slice(1)));
      link.toggleAttribute("data-closed", !!title?.closest("details:not([open]) > :not(summary)"));
    });
    document.querySelectorAll(".md-content details").forEach(box => box.addEventListener("toggle", contents));

    const button = document.querySelector(".aaz-fold-tools > button");
    const allOpen = () => folds.every(box => box.open);
    const label = () => { if (button) button.textContent = allOpen() ? button.dataset.hide : button.dataset.show; };
    folds.forEach(box => box.addEventListener("toggle", () => {
      left.set(page, folds.map(fold => fold.open));
      keep();
      label();
    }));
    if (button) {
      button.addEventListener("click", () => {
        const open = !allOpen();
        folds.forEach(box => { box.open = open; });
      });
      button.hidden = false;
    }
    label();
    contents();

    reveal(!visited);
    if (visited?.y) scrollTo(0, visited.y);
  }

  addEventListener("hashchange", () => reveal());
  // The same link can be used again after its section was closed.
  document.addEventListener("click", event => {
    const link = event.target.closest?.("a[href*='#']");
    if (link && link.pathname === location.pathname && link.hash === location.hash) setTimeout(reveal);
  });
  if (typeof document$ !== "undefined") document$.subscribe(mount);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount, { once: true });
  else mount();
})();
