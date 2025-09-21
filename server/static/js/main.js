function insertFooter() {
  const year = new Date().getFullYear();
  const footerHTML = `
    <footer style="margin-top: 14px; opacity: 0.7;">
      © ${year} — GitHub Pages
    </footer>
  `;
  document.body.insertAdjacentHTML("beforeend", footerHTML);
}

insertFooter();