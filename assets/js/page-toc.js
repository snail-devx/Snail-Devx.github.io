// 自动为 Markdown 页面生成右侧固定、可逐级折叠的章节大纲树
// 依赖 just-the-docs 的 heading_anchors（默认开启）；少于 2 个章节时不显示
(function () {
  "use strict";

  var DEFAULT_EXPAND_LEVEL = 2; // 默认展开到第 2 级（h2、h3）
  var STORAGE_KEY = "page-toc-collapsed";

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

  function makeId(h) {
    if (!h.id) h.id = slugify(h.textContent.trim()) || "section";
    return h.id;
  }

  // 由 h2/h3/h4 构建章节树
  var roots = [];
  var stack = [];
  var nodeById = {};

  headings.forEach(function (h) {
    var level = Number(h.tagName.charAt(1)) || 2;
    var node = {
      heading: h,
      id: makeId(h),
      level: level,
      children: [],
      parent: null,
      sub: null,
      toggle: null
    };
    while (stack.length && stack[stack.length - 1].level >= level) stack.pop();
    if (stack.length) {
      node.parent = stack[stack.length - 1];
      node.parent.children.push(node);
    } else {
      roots.push(node);
    }
    stack.push(node);
    nodeById[node.id] = node;
  });

  var nav = document.createElement("nav");
  nav.className = "page-toc";
  nav.setAttribute("aria-label", "本页大纲");

  var collapsed = false;
  try {
    collapsed = localStorage.getItem(STORAGE_KEY) === "1";
  } catch (e) {}

  var details = document.createElement("details");
  details.className = "page-toc-details";
  details.open = !collapsed;

  var summary = document.createElement("summary");
  summary.setAttribute("aria-label", "收起或展开本页大纲");

  var list = document.createElement("ul");
  list.className = "page-toc-list";

  function setSubOpen(node, open) {
    if (!node.sub) return;
    node.sub.hidden = !open;
    node.toggle.textContent = open ? "-" : "+";
    node.toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function renderNode(node, depth) {
    var li = document.createElement("li");
    li.className = "page-toc-item page-toc-h" + node.level;

    var row = document.createElement("div");
    row.className = "page-toc-row";

    var a = document.createElement("a");
    a.href = "#" + node.id;
    a.textContent = node.heading.textContent.trim();
    row.appendChild(a);

    if (node.children.length) {
      var toggle = document.createElement("button");
      toggle.type = "button";
      toggle.className = "page-toc-toggle";
      toggle.setAttribute("aria-label", "展开或折叠子章节");
      row.insertBefore(toggle, a);

      var sub = document.createElement("ul");
      sub.className = "page-toc-list page-toc-sublist";
      node.children.forEach(function (child) {
        sub.appendChild(renderNode(child, depth + 1));
      });
      toggle.addEventListener("click", function () {
        setSubOpen(node, sub.hidden);
      });

      node.sub = sub;
      node.toggle = toggle;
      setSubOpen(node, depth < DEFAULT_EXPAND_LEVEL);
      li.appendChild(row);
      li.appendChild(sub);
    } else {
      var spacer = document.createElement("span");
      spacer.className = "page-toc-spacer";
      spacer.setAttribute("aria-hidden", "true");
      row.insertBefore(spacer, a);
      li.appendChild(row);
    }
    return li;
  }

  roots.forEach(function (node) {
    list.appendChild(renderNode(node, 1));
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

  // 滚动时高亮当前章节；若当前章节藏在折叠分支里，自动展开其祖先
  function expandAncestors(node) {
    var parent = node.parent;
    while (parent) {
      if (parent.sub && parent.sub.hidden) setSubOpen(parent, true);
      parent = parent.parent;
    }
  }

  var ticking = false;
  function updateActive() {
    ticking = false;
    var activeIndex = 0;
    for (var i = 0; i < headings.length; i++) {
      if (headings[i].getBoundingClientRect().top <= 120) activeIndex = i;
    }
    var active = nodeById[headings[activeIndex].id];
    if (active) expandAncestors(active);
    list.querySelectorAll("a").forEach(function (a) {
      a.classList.toggle("active", a.getAttribute("href") === "#" + (active ? active.id : ""));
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
