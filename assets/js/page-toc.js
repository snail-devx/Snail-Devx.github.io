// 自动为 Markdown 页面生成正文章节大纲（本页目录）
// 依赖 just-the-docs 的 heading_anchors（默认开启）；少于 2 个章节时不显示
(function () {
  "use strict";

  var meta = document.querySelector('meta[name="page-toc"]');
  if (meta && meta.getAttribute("content") === "false") return;

  var main = document.querySelector("#main-content main");
  if (!main) return;

  // 只收集正文标题；children_nav 在正文末尾追加的 "Table of contents" 及之后内容跳过
  var headings = [];
  var nodes = main.querySelectorAll("h2, h3, h4");
  for (var i = 0; i < nodes.length; i++) {
    var h = nodes[i];
    var text = h.textContent.trim();
    if (h.id === "table-of-contents" || text === "Table of contents") break;
    headings.push(h);
  }
  if (headings.length < 2) return;

  function slugify(text) {
    return text
      .toLowerCase()
      .replace(/[^\w\u4e00-\u9fa5\- ]/g, "")
      .trim()
      .replace(/\s+/g, "-");
  }

  var nav = document.createElement("nav");
  nav.className = "page-toc";
  nav.setAttribute("aria-label", "本页大纲");

  var STORAGE_KEY = "page-toc-collapsed";
  var collapsed = false;
  try {
    collapsed = localStorage.getItem(STORAGE_KEY) === "1";
  } catch (e) {}

  var details = document.createElement("details");
  details.className = "page-toc-details";
  details.open = !collapsed;

  var summary = document.createElement("summary");
  summary.textContent = "本页大纲";

  var list = document.createElement("ul");
  list.className = "page-toc-list";
  var links = [];

  headings.forEach(function (h) {
    if (!h.id) h.id = slugify(h.textContent.trim()) || "section";
    var li = document.createElement("li");
    li.className = "page-toc-item page-toc-" + h.tagName.toLowerCase();
    var a = document.createElement("a");
    a.href = "#" + h.id;
    a.textContent = h.textContent.trim();
    li.appendChild(a);
    list.appendChild(li);
    links.push(a);
  });

  details.appendChild(summary);
  details.appendChild(list);
  nav.appendChild(details);
  main.insertBefore(nav, main.firstChild);
  document.body.classList.add("has-page-toc");

  function syncCollapsed() {
    var isCollapsed = !details.open;
    document.body.classList.toggle("page-toc-collapsed", isCollapsed);
    try {
      localStorage.setItem(STORAGE_KEY, isCollapsed ? "1" : "0");
    } catch (e) {}
  }
  details.addEventListener("toggle", syncCollapsed);
  syncCollapsed();

  // 滚动时高亮当前所在章节
  var ticking = false;
  function updateActive() {
    ticking = false;
    var activeIndex = 0;
    for (var i = 0; i < headings.length; i++) {
      if (headings[i].getBoundingClientRect().top <= 120) activeIndex = i;
    }
    links.forEach(function (a, idx) {
      a.classList.toggle("active", idx === activeIndex);
    });
  }
  window.addEventListener(
    "scroll",
    function () {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateActive);
      }
    },
    { passive: true }
  );
  updateActive();
})();
