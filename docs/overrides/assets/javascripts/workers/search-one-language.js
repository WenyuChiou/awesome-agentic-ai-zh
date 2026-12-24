/* List the pages in the reader's language, and other languages only when it has none.

   The site build writes one search index for all three languages, so every lesson is in it
   three times. The search worker of the theme does the searching. This file stands in front
   of it and shortens each answer.
   scripts/mkdocs_hooks.py puts the language and the name of the theme's file in the address. */
(() => {
  const FOLDERS = { en: "en/", "zh-Hans": "zh-Hans/" };
  const ANSWER = 3;
  const asked = new URL(self.location).searchParams;
  const own = FOLDERS[asked.get("language")];
  const theme = asked.get("theme") || "";
  if (!/^search\.[0-9a-f]+\.min\.js$/.test(theme)) throw new Error("Unknown search file: " + theme);

  // Traditional Chinese pages have no folder of their own, so they are what the others leave.
  const isOwn = (address) => own
    ? address.startsWith(own)
    : !Object.values(FOLDERS).some((folder) => address.startsWith(folder));

  const send = self.postMessage.bind(self);
  self.postMessage = (message) => {
    if (message.type === ANSWER) {
      // One item is one page: a list of the places in it that match.
      const { items, suggest = [] } = message.data;
      const pages = items.filter((places) => isOwn(places[0].location));
      // Someone who types in the other Chinese script still finds the lesson.
      if (pages.length) {
        message.data.items = pages;
        // The search box completes a word from one title, which can be in another language.
        const titles = pages.flat().map((place) => place.title.replace(/<[^>]*>/g, "").toLowerCase());
        if (!titles.some((title) => suggest.every((word) => title.includes(word)))) {
          message.data.suggest = [];
        }
      }
    }
    send(message);
  };
  importScripts(theme);
})();
