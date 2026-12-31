// Call after the first successful render. The static image stays in place
// if the frame, its scripts, or initialization fail.
function showExplainer() {
  const panel = document.querySelector("main");
  const host = window.frameElement?.closest(".explainer-frame");
  const root = document.documentElement;
  panel.hidden = false;

  if (host) {
    root.classList.add("embedded");
    const site = host.ownerDocument.documentElement;
    const syncTheme = () => root.classList.toggle("dark", site.classList.contains("dark"));
    syncTheme();
    const theme = new MutationObserver(syncTheme);
    theme.observe(site, { attributes: true, attributeFilter: ["class"] });

    // The panel can shrink below the current viewport height.
    function fit() {
      const height = Math.ceil(panel.getBoundingClientRect().height);
      if (height > 0) {
        host.style.setProperty("--explainer-height", height + "px");
        host.classList.add("is-ready");
      }
    }
    const resize = new ResizeObserver(fit);
    resize.observe(panel, { box: "border-box" });
    fit();
    window.addEventListener("pagehide", (event) => {
      if (event.persisted) return;
      theme.disconnect();
      resize.disconnect();
      host.classList.remove("is-ready");
    });
  } else {
    const preference = window.matchMedia("(prefers-color-scheme: dark)");
    const syncTheme = () => root.classList.toggle("dark", preference.matches);
    syncTheme();
    preference.addEventListener("change", syncTheme);
  }
}
