/* Search only the pages in the reader's language.

   The site build writes one search index for all three languages. This worker drops the
   pages of the other two, then hands the rest to the search worker of the theme.
   scripts/mkdocs_hooks.py puts the language and the name of the theme's file in the address. */
(() => {
  const FOLDERS = { en: "en/", "zh-Hans": "zh-Hans/" };
  const asked = new URL(self.location).searchParams;
  const own = FOLDERS[asked.get("language")];
  const theme = asked.get("theme") || "";
  if (!/^search\.[0-9a-f]+\.min\.js$/.test(theme)) throw new Error("Unknown search file: " + theme);

  // Traditional Chinese pages have no folder of their own, so they are what the others leave.
  const isOwn = ({ location }) => own
    ? location.startsWith(own)
    : !Object.values(FOLDERS).some((folder) => location.startsWith(folder));

  // This listener comes first, so the theme only ever sees the shorter list.
  addEventListener("message", ({ data: message }) => {
    if (message?.type === 0) message.data.docs = message.data.docs.filter(isOwn);
  });
  importScripts(theme);
})();
