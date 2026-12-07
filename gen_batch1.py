import os

MODULES = [
    {
        "id": "01_02",
        "file": "Lecture_01_02_Introduction.html",
        "title": "Lectures 1 & 2: Introduction to Optimization in Data Science & Support Vector Machines",
        "pdf": "Lecture 1 and 2: Introduction.pdf",
        "prev": None,
        "next": "Lecture_03_04a_Optimization_Terminologies_Convex_Sets.html",
        "prev_title": None,
        "next_title": "Lectures 3 & 4 (Part 1): Optimization Terminologies & Convex Sets"
    },
    {
        "id": "03_04a",
        "file": "Lecture_03_04a_Optimization_Terminologies_Convex_Sets.html",
        "title": "Lectures 3 & 4 (Part 1): Optimization Terminologies, Convex Sets & Convex Functions",
        "pdf": "Lecture 3 and 1st part of Lecture 4: Optimization terminologies, and Convex Functions and Sets.pdf",
        "prev": "Lecture_01_02_Introduction.html",
        "next": "Lecture_04b_05_Convex_Optimization_Multivariate_Calculus.html",
        "prev_title": "Lectures 1 & 2: Introduction & SVM",
        "next_title": "Lectures 4 (Part 2) & 5: Convex Properties & Multivariable Calculus"
    },
    {
        "id": "04b_05",
        "file": "Lecture_04b_05_Convex_Optimization_Multivariate_Calculus.html",
        "title": "Lectures 4 (Part 2) & 5: Convex Optimization Properties & Multivariable Calculus Review",
        "pdf": "Lecture 4 (2nd part) and Lecture 5: Convex optimization properties and multivariate calculus review.pdf",
        "prev": "Lecture_03_04a_Optimization_Terminologies_Convex_Sets.html",
        "next": "Lecture_06_Equivalent_Conditions_Convex_Functions.html",
        "prev_title": "Lectures 3 & 4 (Part 1): Terminologies & Convex Sets",
        "next_title": "Lecture 6: Equivalent Conditions of Convex Functions"
    },
    {
        "id": "06",
        "file": "Lecture_06_Equivalent_Conditions_Convex_Functions.html",
        "title": "Lecture 6: Equivalent Conditions of Convex Functions & Monotonicity",
        "pdf": "Lecture 6: equivalent conditions of convex functions.pdf",
        "prev": "Lecture_04b_05_Convex_Optimization_Multivariate_Calculus.html",
        "next": "Lecture_07_Gradient_Descent.html",
        "prev_title": "Lectures 4 (Part 2) & 5: Convex Properties & Calculus",
        "next_title": "Lecture 7: Gradient Descent"
    },
    {
        "id": "07",
        "file": "Lecture_07_Gradient_Descent.html",
        "title": "Lecture 7: Gradient Descent Fundamentals & Descent Directions",
        "pdf": "Lecture 7: gradient descent.pdf",
        "prev": "Lecture_06_Equivalent_Conditions_Convex_Functions.html",
        "next": "Lecture_08_09a_Optimality_Conditions.html",
        "prev_title": "Lecture 6: Equivalent Conditions of Convex Functions",
        "next_title": "Lectures 8 & 9 (Part 1): Optimality Conditions"
    }
]

def html_template(title, meta, toc_items, content, prev_link, prev_title, next_link, next_title):
    toc_html = "\n".join([f'<li><a href="#{item[0]}">{item[1]}</a></li>' for item in toc_items])
    
    prev_btn = f'<a href="{prev_link}" class="module-nav-btn">&larr; {prev_title}</a>' if prev_link else '<span></span>'
    next_btn = f'<a href="{next_link}" class="module-nav-btn">{next_title} &rarr;</a>' if next_link else '<span></span>'
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Math 173A Notes</title>
  <link rel="stylesheet" href="style.css">
  <script>
    MathJax = {{
      tex: {{
        inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
        displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']]
      }},
      svg: {{ fontCache: 'global' }}
    }};
  </script>
  <script type="text/javascript" id="MathJax-script" async
    src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js">
  </script>
</head>
<body>
  <header class="site-header">
    <div class="header-container">
      <a href="index.html" class="brand">
        <span class="brand-badge">MATH 173A</span>
        <span class="brand-title">Optimization for Data Science</span>
      </a>
      <div class="nav-actions">
        <a href="index.html" class="nav-link">&larr; Back to Index</a>
        <button class="theme-toggle-btn" onclick="toggleTheme()">Toggle Theme</button>
      </div>
    </div>
  </header>

  <div class="page-wrapper">
    <aside class="sidebar">
      <h3>Contents</h3>
      <ul class="toc-list">
        {toc_html}
      </ul>
    </aside>

    <main class="main-content">
      <h1>{title}</h1>
      <div class="lecture-meta">
        <span><strong>Course:</strong> UCSD Math 173A</span>
        <span><strong>Instructor:</strong> Prof. Rayan Saab</span>
        <span>{meta}</span>
      </div>

      {content}

      <div class="module-nav-footer">
        {prev_btn}
        <a href="index.html" class="module-nav-btn">&#8962; Course Hub</a>
        {next_btn}
      </div>
    </main>
  </div>

  <script>
    function toggleTheme() {{
      const cur = document.documentElement.getAttribute('data-theme');
      const target = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', target);
      localStorage.setItem('theme', target);
    }}
    const saved = localStorage.getItem('theme');
    if (saved) document.documentElement.setAttribute('data-theme', saved);
  </script>
</body>
</html>"""

print("Batch 1 template loaded.")
