(function () {
  "use strict";
  window.antics = window.antics || { event: function () {} };
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a") : null;
    if (a && a.hostname && a.hostname !== location.hostname) {
      window.antics.event("Outbound Link", { url: a.href });
    }
  });

  if (typeof navigator !== "undefined" && navigator.modelContext && typeof navigator.modelContext.registerTool === "function") {
    var reg = function (tool) {
      try {
        navigator.modelContext.registerTool(tool);
      } catch (_) {}
    };
    reg({
      name: "get_dseams_wiki_overview",
      description: "Return d-SEAMS Wiki overview, tutorial categories, and documentation index URL.",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
      annotations: { readOnlyHint: true },
      execute: async function () {
        return {
          name: "d-SEAMS Wiki",
          url: "https://wiki.dseams.info/",
          index: "https://wiki.dseams.info/llms.txt",
          sections: ["tutorials", "howto", "explanation", "reference", "community"],
          landing: "https://dseams.info/",
          manual: "https://docs.dseams.info/"
        };
      }
    });
    reg({
      name: "get_dseams_wiki_index",
      description: "Fetch the d-SEAMS Wiki Markdown documentation index.",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
      annotations: { readOnlyHint: true },
      execute: async function () {
        var r = await fetch("/llms.txt");
        return await r.text();
      }
    });
  }
})();
