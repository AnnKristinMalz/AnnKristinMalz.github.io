// theme.js: light/dark mode toggle

// Start with the visitor's saved choice, or else their device setting
const saved = localStorage.getItem("theme");
const deviceDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
document.documentElement.dataset.theme = saved || (deviceDark ? "dark" : "light");

// Switch mode when the button is clicked, and remember the choice
function toggleTheme() {
  const html = document.documentElement;
  html.dataset.theme = html.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem("theme", html.dataset.theme);
}
