(() => {
  const slides = [...document.querySelectorAll(".deck .slide")];
  const controls = document.querySelector(".controls");
  const jumps = [...controls.querySelectorAll(".controls-index a")];
  const previous = document.getElementById("prev");
  const next = document.getElementById("next");
  const position = document.getElementById("position");
  const theme = document.getElementById("theme");
  let active = 0;

  function show(index, focusHeading = false) {
    active = index;
    slides.forEach((slide, i) => { slide.hidden = i !== active; });
    jumps.forEach((jump, i) => {
      if (i === active) jump.setAttribute("aria-current", "page");
      else jump.removeAttribute("aria-current");
    });
    previous.setAttribute("aria-disabled", String(active === 0));
    next.setAttribute("aria-disabled", String(active === slides.length - 1));
    position.textContent = `${String(active + 1).padStart(2, "0")} / ${String(slides.length).padStart(2, "0")}`;
    window.scrollTo(0, 0);
    if (focusHeading) slides[active].querySelector("h1, h2").focus({ preventScroll: true });
  }

  function go(index, focusHeading) {
    if (index < 0 || index >= slides.length || index === active) return;
    history.pushState(null, "", `#${slides[index].id}`);
    show(index, focusHeading);
  }

  function syncHash(focusHeading) {
    const index = slides.findIndex(slide => `#${slide.id}` === location.hash);
    if (index >= 0 || !location.hash) show(Math.max(0, index), focusHeading);
  }

  const narrow = matchMedia("(max-width: 760px)");
  previous.addEventListener("click", () => go(active - 1, narrow.matches));
  next.addEventListener("click", () => go(active + 1, narrow.matches));
  jumps.forEach((jump, index) => {
    jump.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      go(index, narrow.matches);
    });
  });
  window.addEventListener("hashchange", () => syncHash(true));
  document.addEventListener("keydown", event => {
    if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
        event.target.closest("input, textarea, select, [contenteditable]")) return;
    const destination = {
      ArrowLeft: active - 1, PageUp: active - 1, ArrowRight: active + 1, PageDown: active + 1,
      Home: 0, End: slides.length - 1
    }[event.key];
    if (destination === undefined) return;
    event.preventDefault();
    go(destination, true);
  });
  theme.addEventListener("click", () => {
    const light = document.documentElement.dataset.theme !== "light";
    document.documentElement.dataset.theme = light ? "light" : "dark";
    theme.setAttribute("aria-pressed", String(light));
  });

  syncHash(false);
  document.body.classList.add("presenting");
  controls.hidden = false;
})();
