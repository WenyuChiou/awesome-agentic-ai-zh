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
        icon: heading.querySelector("img.course-symbol"),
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
    const stepName = index => labels.step.replace("#", index + 1);
    const level = choice(labels.level, topics[0].steps.map((_, index) => stepName(index)));
    const time = choice(labels.time, [10, 20].map(n => n + " " + labels.unit));
    const output = node("div");
    output.className = "study-result";
    output.setAttribute("aria-live", "polite");
    output.setAttribute("aria-atomic", "true");
    const copy = node("button", labels.copy);
    copy.type = "button";
    const scope = node("p", labels.scope);
    scope.className = "study-scope";
    const status = node("p");
    status.setAttribute("role", "status");
    const manual = node("textarea");
    manual.readOnly = true;
    manual.hidden = true;
    manual.setAttribute("aria-label", labels.copy);
    const handoff = node("div");
    handoff.className = "study-handoff";
    const noteLabel = node("label", labels.notes);
    const notes = node("textarea");
    notes.placeholder = labels.bring;
    notes.autocomplete = "off";
    noteLabel.append(notes);
    const resume = node("button");
    resume.type = "button";
    handoff.append(node("strong", labels.done), noteLabel, resume);
    card.append(controls, output, scope, copy, status, manual, handoff);

    // Only the selected steps go into a prompt. A new chat needs the example
    // and the actual next task, even if the previous chat has disappeared.
    function plan(topic, start, selected) {
      const heading = labels.today + " · " + (selected.length * 10) + " " + labels.unit;
      const prompt = [
        topic.name + " · " + stepName(start), topic.example, heading,
        ...selected.map((step, i) => {
          const text = (start + i + 1) + ". " + step.textContent.trim();
          const links = Array.from(step.querySelectorAll("a[href]"), link => link.href);
          return [text, ...links].join("\n");
        }),
        "", tutor,
      ].join("\n").replace(/\u00a0/g, " ");
      return { heading, prompt };
    }

    let today;
    let tomorrow;
    let revision = 0;
    function clearFeedback() {
      revision++;
      manual.value = "";
      manual.hidden = true;
      status.textContent = "";
    }
    function refresh() {
      copy.after(status, manual);
      const topic = topics[goal.selectedIndex];
      const start = level.selectedIndex;
      const selected = topic.steps.slice(start, start + time.selectedIndex + 1);
      const after = start + selected.length;
      const next = topic.steps[after];
      today = plan(topic, start, selected);
      tomorrow = next ? plan(topic, after, [next]) : null;
      const steps = node("ol");
      steps.start = start + 1;
      selected.forEach(step => steps.append(step.cloneNode(true)));
      const heading = node("strong", today.heading);
      if (topic.icon) heading.prepend(topic.icon.cloneNode(true), " ");
      output.replaceChildren(heading, node("p", topic.example), steps);
      handoff.hidden = !next;
      if (next) {
        resume.textContent = labels.resume.replace("#", after + 1);
        tomorrow.prompt = labels.after.replace("#", after) + "\n" + tomorrow.prompt;
        const later = node("p");
        later.append(node("strong", labels.next + " · " + stepName(after) + " "), ...next.cloneNode(true).childNodes);
        output.append(later);
      } else {
        output.append(node("p", labels.finished));
      }
      notes.value = topic.note || "";
      clearFeedback();
    }

    async function copyPrompt(button, text, success) {
      clearFeedback();
      button.after(status, manual);
      const request = revision;
      try {
        await navigator.clipboard.writeText(text);
        if (revision === request) status.textContent = success;
      } catch {
        if (revision !== request) return;
        status.textContent = labels.manual;
        manual.setAttribute("aria-label", button.textContent);
        manual.value = text;
        manual.hidden = false;
        manual.focus();
        manual.select();
      }
    }
    notes.addEventListener("input", () => {
      topics[goal.selectedIndex].note = notes.value;
      clearFeedback();
    });
    copy.addEventListener("click", () => copyPrompt(copy, today.prompt, labels.copied));
    resume.addEventListener("click", () => {
      if (!tomorrow) return;
      const context = notes.value.trim();
      const appendix = context ? "\n\n" + labels.context + "\n" + context : "";
      copyPrompt(resume, tomorrow.prompt + appendix, labels.saved);
    });
    controls.addEventListener("change", refresh);
    refresh();
    guide.prepend(card);
  }

  if (typeof document$ !== "undefined") document$.subscribe(setup);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup, { once: true });
  else setup();
})();
