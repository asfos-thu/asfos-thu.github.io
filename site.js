const menu = document.getElementById("nav-links");
const language = document.querySelector(".language");
const links = [...menu.querySelectorAll("a")];
const sections = links.map(link => document.getElementById(link.hash.slice(1)));
const header = document.querySelector(".site-nav");

// Several sections can share the same final scroll position on a tall screen.
function markSection() {
  const top = header.offsetHeight;
  const target = sections.find(section => "#" + section.id === location.hash);
  const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  let active = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= top + 48) active = section;
  }
  if (atEnd) {
    if (target && target.getBoundingClientRect().top >= top - 2) active = target;
    else if (window.scrollY > 2) active = sections[sections.length - 1];
  }
  if (menu.querySelector("[aria-current]")?.hash === "#" + active.id) return;
  for (const link of links) {
    if (link.hash === "#" + active.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
  language.hash = active === sections[0] ? "" : active.id;
}

window.addEventListener("hashchange", markSection);
window.addEventListener("scroll", markSection, { passive: true });
window.addEventListener("resize", markSection);
window.addEventListener("pageshow", markSection);
markSection();
document.getElementById("footer-year").textContent = new Date().getFullYear();
