// Use the same examples, links and tutor instructions as the GitHub page.
(() => {
  function node(tag, text) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    return el;
  }

  function setup() {
    const guide = document.querySelector(".md-typeset .study-guide");
    if (!guide || guide.querySelector(".study-card")) return;
    const labels = guide.dataset;
    const tutor = guide.parentElement.querySelector("pre code")?.textContent.trim();
    const topics = Array.from(guide.querySelectorAll(":scope > h2"), heading => {
      const title = heading.cloneNode(true);
      title.querySelector(".headerlink")?.remove();
      const passage = heading.nextElementSibling;
      const list = passage?.nextElementSibling;
      return {
        name: title.textContent.trim(),
        example: passage?.textContent.trim(),
        steps: list?.matches("ol") ? Array.from(list.children) : [],
      };
    });
    if (!tutor || !topics.length || topics.some(t => !t.example || t.steps.length !== 3)) return;

    const card = node("div");
    card.className = "study-card";
    const controls = node("div");
    controls.className = "study-controls";
    function choice(name, options) {
      const label = node("label", name);
      const select = node("select");
      options.forEach(text => select.add(new Option(text)));
      label.append(select);
      controls.append(label);
      return select;
    }
    const goal = choice(labels.goal, topics.map(t => t.name));
    const level = choice(labels.level, [labels.start, labels.repeat]);
    const time = choice(labels.time, [10, 20].map(n => n + " " + labels.unit));
    const output = node("div");
    output.className = "study-result";
    output.setAttribute("aria-live", "polite");
    output.setAttribute("aria-atomic", "true");
    const copy = node("button", labels.copy);
    copy.type = "button";
    const status = node("p", labels.scope);
    status.setAttribute("role", "status");
    const manual = node("textarea");
    manual.readOnly = true;
    manual.hidden = true;
    manual.setAttribute("aria-label", labels.copy);
    card.append(controls, output, copy, status, manual);

    function refresh() {
      const topic = topics[goal.selectedIndex];
      const start = level.selectedIndex;
      const selected = topic.steps.slice(start, start + time.selectedIndex + 1);
      const next = topic.steps[start + selected.length];
      const heading = labels.today + " · " + time.value;
      const steps = node("ol");
      steps.start = start + 1;
      selected.forEach(step => steps.append(step.cloneNode(true)));
      output.replaceChildren(node("strong", heading), node("p", topic.example), steps);
      if (next) {
        const later = node("p");
        later.append(node("strong", labels.next + " · "), next.textContent.trim());
        output.append(later);
      }
      // Include the source text so the assistant doesn't need access to the site.
      manual.value = [
        topic.name + " · " + level.value, topic.example, heading,
        ...selected.map((step, i) => {
          const text = (start + i + 1) + ". " + step.textContent.trim();
          const links = Array.from(step.querySelectorAll("a[href]"), link => link.href);
          return [text, ...links].join("\n");
        }),
        "", tutor,
      ].join("\n");
      manual.hidden = true;
      status.textContent = labels.scope;
    }

    copy.addEventListener("click", async () => {
      const text = manual.value;
      try {
        await navigator.clipboard.writeText(text);
        if (manual.value === text) status.textContent = labels.copied;
      } catch {
        if (manual.value !== text) return;
        status.textContent = labels.manual;
        manual.hidden = false;
        manual.focus();
        manual.select();
      }
    });
    controls.addEventListener("change", refresh);
    refresh();
    guide.prepend(card);
  }

  if (typeof document$ !== "undefined") document$.subscribe(setup);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup, { once: true });
  else setup();
})();
