/* Browser-state tests using only Node's standard library. */
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");

const source = readFileSync(join(__dirname, "../docs/javascripts/banner-motion.js"), "utf8");

function banner({ role = false } = {}) {
  const basename = role ? "branch-decision-tree" : "banner";
  const attributes = { src: `../resources/diagrams/${basename}.en.png` };
  const image = {
    writes: 0,
    getAttribute: (name) => attributes[name],
    setAttribute(name, value) { attributes[name] = value; this.writes += 1; },
  };
  const original = { setAttribute(name, value) { this[name] = value; } };
  const imageLink = role ? { setAttribute(name, value) { this[name] = value; } } : null;
  const button = { hidden: true, disabled: false };
  const element = {
    dataset: {
      staticSrc: attributes.src, animatedSrc: `../resources/diagrams/${basename}.en.svg`,
      playLabel: "Play animation", stopLabel: "Stop animation",
      reducedLabel: "Animation disabled: reduced motion is on",
    },
    querySelector: (selector) => ({ img: image, ".aaz-banner__toggle": button, ".aaz-banner__original": original, ".aaz-diagram__image-link": imageLink })[selector],
  };
  button.closest = (selector) => selector === ".aaz-banner" ? element : button;
  return { element, image, button, original, imageLink };
}

function browser({ reduced = false, loading = false, instant = true, roadmap = false } = {}) {
  const listeners = {};
  const mediaListeners = [];
  const themeListeners = [];
  const subscribers = [];
  const first = banner();
  const roadmapLink = {
    href: "resources/diagrams/banner.png",
    dataset: {
      aazLightHref: "resources/diagrams/banner.png",
      aazDarkHref: "resources/ui/roadmaps/roadmap-dark.png",
    },
    getAttribute(name) { return this[name]; },
    setAttribute(name, value) { this[name] = value; },
  };
  if (roadmap) first.element.dataset.darkSrc = "../resources/ui/roadmaps/roadmap-dark.png";
  const media = { matches: reduced, addEventListener: (event, callback) => mediaListeners.push(callback) };
  const document = {
    readyState: loading ? "loading" : "complete", banners: [first.element],
    body: { dataset: { mdColorScheme: "default" } },
    querySelectorAll(selector) {
      if (selector === ".aaz-banner") return this.banners;
      if (selector === "a[data-aaz-dark-href]") return roadmap ? [roadmapLink] : [];
      throw new Error(`Unexpected selector ${selector}`);
    },
    addEventListener(event, callback) { (listeners[event] ??= []).push(callback); },
  };
  class MutationObserver {
    constructor(callback) { this.callback = callback; }
    observe(target, options) {
      assert.equal(target, document.body);
      assert.equal(options.attributes, true);
      assert.equal(options.attributeFilter.join(), "data-md-color-scheme");
      themeListeners.push(this.callback);
    }
  }
  const context = vm.createContext({ window: { matchMedia: () => media }, document, MutationObserver });
  if (instant) context.document$ = { subscribe: (callback) => { subscribers.push(callback); callback(); } };
  vm.runInContext(source, context);
  return {
    ...first, context, document, listeners, mediaListeners, subscribers, roadmapLink,
    click() { listeners.click.forEach((callback) => callback({ target: this.button })); },
    setReduced(value) { media.matches = value; mediaListeners.forEach((callback) => callback()); },
    setTheme(scheme) {
      document.body.dataset.mdColorScheme = scheme;
      themeListeners.forEach((callback) => callback());
    },
    navigate(next) { document.banners = [next.element]; subscribers.forEach((callback) => callback()); },
  };
}

test("normal motion swaps one image and full-size target; stop and play stay accurate", () => {
  const page = browser();
  assert.equal(page.image.getAttribute("src"), page.element.dataset.animatedSrc);
  assert.equal(page.original.href, page.element.dataset.animatedSrc);
  assert.equal(page.button.textContent, "Stop animation");
  assert.equal(page.button.hidden, false);
  assert.equal(page.image.writes, 1);
  page.click();
  assert.equal(page.image.getAttribute("src"), page.element.dataset.staticSrc);
  assert.equal(page.original.href, page.element.dataset.staticSrc);
  assert.equal(page.button.textContent, "Play animation");
  page.click();
  assert.equal(page.image.getAttribute("src"), page.element.dataset.animatedSrc);
});

test("dark theme selects the roadmap and restores the light cover and its controls", () => {
  const page = browser({ roadmap: true });
  const role = banner({ role: true });
  page.document.banners.push(role.element);
  page.setTheme("slate");
  const darkSrc = page.element.dataset.darkSrc;
  assert.equal(page.image.getAttribute("src"), darkSrc);
  assert.equal(page.original.href, darkSrc);
  assert.equal(page.roadmapLink.href, page.roadmapLink.dataset.aazDarkHref);
  assert.equal(page.button.hidden, true);
  assert.equal(role.image.getAttribute("src"), role.element.dataset.animatedSrc);

  page.setTheme("default");
  assert.equal(page.image.getAttribute("src"), page.element.dataset.animatedSrc);
  assert.equal(page.roadmapLink.href, page.roadmapLink.dataset.aazLightHref);
  assert.equal(page.button.hidden, false);
  page.click();
  page.setTheme("slate");
  page.setTheme("default");
  assert.equal(page.image.getAttribute("src"), page.element.dataset.staticSrc);
  assert.equal(page.button.textContent, "Play animation");
});

test("reduced motion starts static, explains disabled play, and follows system changes", () => {
  const page = browser({ reduced: true });
  assert.equal(page.image.getAttribute("src"), page.element.dataset.staticSrc);
  assert.equal(page.image.writes, 0);
  assert.equal(page.button.disabled, true);
  assert.equal(page.button.textContent, page.element.dataset.reducedLabel);
  page.click();
  assert.equal(page.image.writes, 0);
  page.setReduced(false);
  assert.equal(page.image.getAttribute("src"), page.element.dataset.animatedSrc);
  assert.equal(page.button.disabled, false);
  assert.equal(page.button.textContent, "Stop animation");
  page.setReduced(true);
  assert.equal(page.image.getAttribute("src"), page.element.dataset.staticSrc);
});

test("instant navigation preserves manual stop and never retains detached banner images", () => {
  const page = browser();
  page.click();
  const next = banner();
  page.navigate(next);
  assert.equal(next.image.getAttribute("src"), next.element.dataset.staticSrc);
  assert.equal(next.button.textContent, "Play animation");
  const oldWrites = page.image.writes;
  page.setReduced(true);
  page.setReduced(false);
  assert.equal(next.image.getAttribute("src"), next.element.dataset.staticSrc);
  assert.equal(page.image.writes, oldWrites);
  page.listeners.click[0]({ target: next.button });
  assert.equal(next.image.getAttribute("src"), next.element.dataset.animatedSrc);
});

test("repeated script execution and instant navigation add no duplicate listeners", () => {
  const page = browser();
  vm.runInContext(source, page.context);
  page.navigate(page);
  page.navigate(page);
  assert.equal(page.listeners.click.length, 1);
  assert.equal(page.mediaListeners.length, 1);
  assert.equal(page.subscribers.length, 1);
  assert.equal(page.image.writes, 1);
  page.click();
  assert.equal(page.image.getAttribute("src"), page.element.dataset.staticSrc);
});

test("standalone DOM-ready initialization works without Material document$", () => {
  const page = browser({ loading: true, instant: false });
  assert.equal(page.button.hidden, true);
  page.listeners.DOMContentLoaded[0]();
  assert.equal(page.button.hidden, false);
  assert.equal(page.button.textContent, "Stop animation");
});

test("role figures update both full-size links and share pause and reduced-motion state", () => {
  const page = browser();
  const role = banner({ role: true });
  page.document.banners.push(role.element);
  page.subscribers[0]();
  for (const asset of [page, role]) {
    assert.equal(asset.image.getAttribute("src"), asset.element.dataset.animatedSrc);
    assert.equal(asset.original.href, asset.element.dataset.animatedSrc);
  }
  assert.equal(role.imageLink.href, role.element.dataset.animatedSrc);
  page.listeners.click[0]({ target: role.button });
  for (const asset of [page, role]) {
    assert.equal(asset.image.getAttribute("src"), asset.element.dataset.staticSrc);
    assert.equal(asset.original.href, asset.element.dataset.staticSrc);
    assert.equal(asset.button.textContent, "Play animation");
  }
  assert.equal(role.imageLink.href, role.element.dataset.staticSrc);
  page.setReduced(true);
  assert.equal(role.button.disabled, true);
  assert.equal(role.button.textContent, role.element.dataset.reducedLabel);
  page.setReduced(false);
  page.click();
  assert.equal(role.imageLink.href, role.element.dataset.animatedSrc);
  page.setReduced(true);
  assert.equal(role.imageLink.href, role.element.dataset.staticSrc);
});
