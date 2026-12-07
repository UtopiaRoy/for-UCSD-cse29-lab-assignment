# Script to generate modules 1 to 5 with rich mathematical rigor, diagrams, and proofs
import os

def generate_module_1():
    title = "Lectures 1 & 2: Introduction to Optimization in Data Science & Support Vector Machines"
    meta = "Module 1 | Formulating ML as Optimization, Margin Maximization & Hard-Margin SVM"
    prev_link = None
    prev_title = None
    next_link = "Lecture_03_04a_Optimization_Terminologies_Convex_Sets.html"
    next_title = "Lectures 3 & 4 (Part 1): Optimization Terminologies & Convex Sets"
    
    toc_items = [
        ("why-optimization", "1. Why Optimization in Data Science?"),
        ("landscape", "2. Landscape of Data Science Optimization"),
        ("case-study-svm", "3. Case Study: Binary Classification"),
        ("hyperplanes", "4. The Geometry of Separating Hyperplanes"),
        ("margin-derivation", "5. Rigorous Derivation of the Margin"),
        ("qp-formulation", "6. The Quadratic Programming Formulation"),
        ("takeaways", "7. Key Takeaways & Exam Tips"),
        ("practice", "8. Practice Problems & Solutions")
    ]
    
    content = """
      <section id="why-optimization">
        <h2>1. Why Optimization in Data Science?</h2>
        <p>
          Professor Saab introduces data science with an informal yet powerful definition:
        </p>
        <div class="box definition">
          <div class="box-title">Definition: Data Science (Informal)</div>
          <p>
            <strong>Data Science</strong> is the science—and sometimes the art—of extracting knowledge, actionable insights, and structured patterns from data.
          </p>
        </div>
        <p>
          Almost universally, the fundamental goal of data science is to make the <em>optimal decision</em> (or build the <em>best predictive model</em>) based on observed data. Whether we are predicting patient health outcomes, recommending movies, or training deep neural networks with billions of weights, the conceptual pipeline is the same:
        </p>
        <ol>
          <li>Observe empirical data $(\text{features}, \text{targets})$.</li>
          <li>Define a candidate model family parameterized by parameters $\theta$ (e.g., weights and biases).</li>
          <li>Construct an <strong>objective function</strong> (loss function, cost function, or energy function) quantifying how poorly the model fits the data or how costly errors are.</li>
          <li>Apply an <strong>optimization algorithm</strong> to find parameter values $\theta^*$ that minimize loss subject to physical, operational, or statistical constraints.</li>
        </ol>
        <div class="box insight">
          <div class="box-title">Core Insight</div>
          <p>
            Optimization is not merely a computational utility in data science; it is the <strong>engine of learning itself</strong>. Every machine learning algorithm—from ordinary least squares to Transformers—is at its core the solution to an optimization problem.
          </p>
        </div>
      </section>

      <section id="landscape">
        <h2>2. Landscape of Data Science Optimization Problems</h2>
        <p>
          Throughout modern data science, optimization problems take many forms:
        </p>
        <ul>
          <li><strong>Resource Allocation & Revenue Management:</strong> Maximizing revenue or throughput subject to budget, capacity, or supply constraints.</li>
          <li><strong>Clustering & Data Partitioning:</strong> Partitioning $n$ high-dimensional vectors into $k$ groups to minimize intra-cluster variance ($k$-means clustering).</li>
          <li><strong>Fantasy Sports / Portfolio Optimization:</strong> Selecting an optimal roster or asset portfolio to maximize expected performance subject to a hard salary cap or risk threshold.</li>
          <li><strong>Recommender Systems:</strong> Matrix completion algorithms (such as Netflix or Amazon collaborative filtering) completing gigantic matrices of user ratings by minimizing rank or nuclear norm.</li>
          <li><strong>Computer Vision & Speech Recognition:</strong> Optimizing non-convex objective surfaces of convolutional and recurrent networks via stochastic gradient methods.</li>
        </ul>
      </section>

      <section id="case-study-svm">
        <h2>3. Case Study: Formulating Binary Classification</h2>
        <p>
          To understand how an intuitive machine learning goal transforms into a rigorous mathematical optimization problem, we study <strong>linear binary classification</strong>.
        </p>
        <div class="box definition">
          <div class="box-title">Problem Formulation: Binary Classification</div>
          <p>
            Suppose we are given a labeled training set of $n$ points:
            $$\mathcal{D} = \{(x_1, y_1), (x_2, y_2), \dots, (x_n, y_n)\}$$
            where each $x_i \in \mathbb{R}^d$ represents a $d$-dimensional feature vector (e.g., patient vitals, diagnostic test results), and each $y_i \in \{-1, +1\}$ denotes the binary class label (e.g., $y_i = +1$ for healthy, $y_i = -1$ for sick).
          </p>
          <p>
            <strong>Objective:</strong> Learn a classifier function $f: \mathbb{R}^d \to \mathbb{R}$ such that when a brand new, unseen test sample $x \in \mathbb{R}^d$ arrives with true but unknown label $y$, our predictor:
            $$\hat{y} = \text{sign}(f(x)) = \\begin{cases} +1 & \\text{if } f(x) > 0 \\\\ -1 & \\text{if } f(x) < 0 \\end{cases}$$
            correctly identifies the label $y$.
          </p>
        </div>
      </section>

      <section id="hyperplanes">
        <h2>4. The Geometry of Separating Hyperplanes</h2>
        <p>
          The simplest and most fundamental class of predictor functions is an <strong>affine function</strong>:
          $$f(x) = a^T x + b = \\sum_{j=1}^d a_j x_j + b$$
          where $a \in \mathbb{R}^d$ is the weight vector (normal to the separating hyperplane) and $b \in \mathbb{R}$ is the intercept (bias scalar).
        </p>
        <p>
          The decision boundary between positive and negative predictions is the <strong>hyperplane</strong>:
          $$\\mathcal{H} = \\{x \\in \\mathbb{R}^d : a^T x + b = 0\\}$$
        </p>
        <p>
          For complete classification of our training dataset, we require:
          $$\\begin{cases} a^T x_i + b > 0 & \\text{for all } i \\text{ with } y_i = +1 \\\\ a^T x_i + b < 0 & \\text{for all } i \\text{ with } y_i = -1 \\end{cases} \\tag{*}$$
        </p>

        <!-- SVG Illustration of SVM -->
        <div style="text-align: center; margin: 2rem 0;">
          <svg viewBox="0 0 700 400" width="100%" height="auto" style="max-width: 650px; background: var(--bg-card); border: 1px solid var(--border); border-radius: var(--radius-md); box-shadow: var(--shadow);">
            <!-- Grid Lines -->
            <line x1="50" y1="350" x2="650" y2="350" stroke="#94a3b8" stroke-width="1.5" />
            <line x1="100" y1="50" x2="100" y2="380" stroke="#94a3b8" stroke-width="1.5" />
            <text x="640" y="375" fill="#64748b" font-size="14" font-family="sans-serif">x₁</text>
            <text x="75" y="60" fill="#64748b" font-size="14" font-family="sans-serif">x₂</text>

            <!-- Hyperplanes -->
            <!-- Margin -1 -->
            <line x1="120" y1="360" x2="520" y2="60" stroke="#ef4444" stroke-width="2" stroke-dasharray="6,6" />
            <text x="530" y="75" fill="#ef4444" font-size="13" font-family="sans-serif">aᵀx + b = -1</text>

            <!-- Decision Boundary -->
            <line x1="180" y1="360" x2="580" y2="60" stroke="#2563eb" stroke-width="3" />
            <text x="590" y="60" fill="#2563eb" font-size="14" font-weight="bold" font-family="sans-serif">aᵀx + b = 0</text>

            <!-- Margin +1 -->
            <line x1="240" y1="360" x2="640" y2="60" stroke="#10b981" stroke-width="2" stroke-dasharray="6,6" />
            <text x="560" y="40" fill="#10b981" font-size="13" font-family="sans-serif">aᵀx + b = +1</text>

            <!-- Normal vector a -->
            <defs>
              <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 0 L 10 5 L 0 10 z" fill="#2563eb" />
              </marker>
              <marker id="doublearrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
                <path d="M 0 5 L 10 0 L 10 10 z" fill="#8b5cf6" />
              </marker>
            </defs>
            <line x1="380" y1="210" x2="435" y2="137" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arrow)" />
            <text x="445" y="145" fill="#2563eb" font-weight="bold" font-size="15" font-family="sans-serif">a</text>

            <!-- Margin Width Double Arrow -->
            <line x1="320" y1="210" x2="440" y2="210" stroke="#8b5cf6" stroke-width="2" />
            <text x="360" y="235" fill="#8b5cf6" font-weight="bold" font-size="14" font-family="sans-serif">Margin M = 2/||a||</text>

            <!-- Negative Class Points (y = -1, red) -->
            <circle cx="200" cy="240" r="6" fill="#ef4444" />
            <circle cx="250" cy="300" r="6" fill="#ef4444" />
            <circle cx="160" cy="280" r="6" fill="#ef4444" />
            <circle cx="280" cy="240" r="6" fill="#ef4444" />
            <!-- Support vector negative -->
            <circle cx="320" cy="210" r="7" fill="none" stroke="#ef4444" stroke-width="3" />
            <circle cx="320" cy="210" r="4" fill="#ef4444" />

            <!-- Positive Class Points (y = +1, green) -->
            <circle cx="500" cy="110" r="6" fill="#10b981" />
            <circle cx="560" cy="160" r="6" fill="#10b981" />
            <circle cx="480" cy="180" r="6" fill="#10b981" />
            <circle cx="600" cy="100" r="6" fill="#10b981" />
            <!-- Support vector positive -->
            <circle cx="440" cy="210" r="7" fill="none" stroke="#10b981" stroke-width="3" />
            <circle cx="440" cy="210" r="4" fill="#10b981" />
          </svg>
          <p style="font-size: 0.9rem; color: var(--text-muted); margin-top: 0.5rem;">
            Figure 1.1: Geometric configuration of a linearly separable Hard-Margin Support Vector Machine.
          </p>
        </div>

        <h3>Scale Invariance and Canonical Hyperplanes</h3>
        <p>
          Notice an immediate ambiguity with condition $(*)$: if $(a, b)$ satisfies $(*)$, then for any scalar $c > 0$, $(c a, c b)$ produces the exact same separating hyperplane, since:
          $$(c a)^T x + c b = c (a^T x + b) = 0 \\iff a^T x + b = 0$$
        </p>
        <p>
          To fix this degree of freedom and remove scale ambiguity, we introduce a canonical normalization. Instead of strictly requiring $a^T x_i + b > 0$, we require that all positive points lie on or beyond the hyperplane $a^T x + b = +1$, and all negative points lie on or beyond $a^T x + b = -1$:
          $$\\begin{cases} a^T x_i + b \\ge +1 & \\text{when } y_i = +1 \\\\ a^T x_i + b \\le -1 & \\text{when } y_i = -1 \\end{cases} \\tag{**}$$
        </p>
        <p>
          Remarkably, since $y_i \\in \\{-1, +1\\}$, both conditions in $(**)$ can be unified into a single compact inequality for all $i = 1, \\dots, n$:
          $$y_i (a^T x_i + b) \\ge 1, \\quad \\forall i = 1, \\dots, n$$
        </p>
      </section>

      <section id="margin-derivation">
        <h2>5. Rigorous Derivation of the Margin</h2>
        <p>
          Any hyperplane satisfying $(**)$ successfully separates the training data. But which hyperplane is <em>the best</em>?
        </p>
        <p>
          In machine learning, we want the classifier that is most robust to future noise and generalizes best to unseen data. Intuitively, this corresponds to maximizing the "cushion" or buffer between the two classes. This cushion is called the <strong>margin</strong>.
        </p>

        <div class="box theorem">
          <div class="box-title">Theorem: Geometric Margin Width</div>
          <p>
            The Euclidean distance $M$ between the two bounding hyperplanes:
            $$\\mathcal{H}_+ = \\{x \\in \\mathbb{R}^d : a^T x + b = +1\\} \\quad \\text{and} \\quad \\mathcal{H}_- = \\{x \\in \\mathbb{R}^d : a^T x + b = -1\\}$$
            is given precisely by:
            $$M = \\frac{2}{\\|a\\|_2}$$
          </p>
        </div>

        <details class="proof-box" open>
          <summary>Click to view Proof of Margin Width</summary>
          <div class="proof-content">
            <p><strong>Proof:</strong></p>
            <p>
              1. The vector $a \\in \\mathbb{R}^d$ is orthogonal to both hyperplanes $\\mathcal{H}_+$ and $\\mathcal{H}_-$. To verify this, let $u, v \\in \\mathcal{H}_+$. Then $a^T u + b = 1$ and $a^T v + b = 1$, which implies $a^T(u - v) = 0$. Hence $a$ is orthogonal to every displacement within the plane.
            </p>
            <p>
              2. The unit normal vector pointing from $\\mathcal{H}_-$ toward $\\mathcal{H}_+$ is:
              $$\\hat{a} = \\frac{a}{\\|a\\|_2}$$
            </p>
            <p>
              3. Choose any point $x_+ \\in \\mathcal{H}_+$ and any point $x_- \\in \\mathcal{H}_-$. By definition:
              $$a^T x_+ + b = 1 \\quad \\text{and} \\quad a^T x_- + b = -1$$
            </p>
            <p>
              4. The distance $M$ between the two parallel hyperplanes is the length of the orthogonal projection of the displacement vector $(x_+ - x_-)$ onto the unit normal vector $\\hat{a}$:
              $$M = (x_+ - x_-) \\cdot \\hat{a} = (x_+ - x_-) \\cdot \\frac{a}{\\|a\\|_2} = \\frac{a^T x_+ - a^T x_-}{\\|a\\|_2}$$
            </p>
            <p>
              5. Substitute $a^T x_+ = 1 - b$ and $a^T x_- = -1 - b$:
              $$M = \\frac{(1 - b) - (-1 - b)}{\\|a\\|_2} = \\frac{1 - b + 1 + b}{\\|a\\|_2} = \\frac{2}{\\|a\\|_2}$$
              Notice that the bias scalar $b$ cancels out completely! The margin width depends purely on the norm of the weight vector $a$. $\\blacksquare$
            </p>
          </div>
        </details>
      </section>

      <section id="qp-formulation">
        <h2>6. The Quadratic Programming Formulation</h2>
        <p>
          Armed with the margin formula $M = \\frac{2}{\\|a\\|_2}$, our goal of maximizing the separation margin while ensuring correct classification becomes:
        </p>
        <div class="math-display">
          $$\\max_{a \\in \\mathbb{R}^d, b \\in \\mathbb{R}} \\frac{2}{\\|a\\|_2} \\quad \\text{subject to} \\quad y_i(a^T x_i + b) \\ge 1, \\quad \\forall i = 1, \\dots, n$$
        </div>
        <p>
          Maximizing $\\frac{2}{\\|a\\|_2}$ is mathematically equivalent to minimizing its reciprocal $\\frac{\\|a\\|_2}{2}$, which is in turn equivalent to minimizing $\\frac{1}{2}\\|a\\|_2^2$ (squaring preserves monotonicity for non-negative quantities and eliminates the square root, making the function smooth and quadratic).
        </p>
        
        <div class="box definition">
          <div class="box-title">The Hard-Margin Support Vector Machine (Canonical QP)</div>
          <p>
            $$\\min_{a \\in \\mathbb{R}^d, b \\in \\mathbb{R}} \\frac{1}{2} \\|a\\|_2^2$$
            $$\\text{subject to } y_i (a^T x_i + b) \\ge 1, \\quad i = 1, 2, \\dots, n$$
          </p>
        </div>

        <div class="box insight">
          <div class="box-title">Why This Problem is Beautiful</div>
          <ul>
            <li><strong>Convex Quadratic Objective:</strong> $\\frac{1}{2}\\|a\\|_2^2 = \\frac{1}{2} a^T I a$ is strictly convex and differentiable everywhere.</li>
            <li><strong>Linear (Affine) Constraints:</strong> $1 - y_i(a^T x_i + b) \\le 0$ forms a convex polyhedron (the intersection of $n$ halfspaces).</li>
            <li><strong>Global Optimality:</strong> Any local solution found by an optimization algorithm is guaranteed to be the unique global optimum!</li>
          </ul>
        </div>
      </section>

      <section id="takeaways">
        <h2>7. Key Takeaways & Exam Tips</h2>
        <div class="takeaways-card">
          <h3>Summary Checklist</h3>
          <ul>
            <li><strong>Core pipeline:</strong> Problem $\\to$ Formalization $\\to$ Objective function + Constraints $\\to$ Optimization algorithm.</li>
            <li><strong>Scale ambiguity:</strong> $(a, b)$ and $(ca, cb)$ define the same decision boundary. We normalize so that the closest data points satisfy $|a^T x_i + b| = 1$.</li>
            <li><strong>Margin formula:</strong> The geometric margin width between parallel hyperplanes $a^T x + b = \\pm 1$ is $M = \\frac{2}{\\|a\\|_2}$. Be prepared to reproduce the geometric projection proof.</li>
            <li><strong>SVM equivalence:</strong> $\\max \\frac{2}{\\|a\\|_2} \\iff \\min \\frac{1}{2}\\|a\\|_2^2$. This transforms a non-linear fractional problem into a convex Quadratic Program (QP).</li>
          </ul>
        </div>
      </section>

      <section id="practice">
        <h2>8. Practice Problems & Solutions</h2>
        <div class="practice-problem">
          <h4>Problem 1: Explicit Hyperplane Margin</h4>
          <p>
            Suppose in $\\mathbb{R}^2$ a separating hyperplane is given by $3 x_1 + 4 x_2 - 5 = 0$.
            <br>
            (a) What is the unit normal vector to this hyperplane?
            <br>
            (b) What is the Euclidean distance from the origin $(0, 0)$ to this hyperplane?
            <br>
            (c) If the canonical margins are defined by $3 x_1 + 4 x_2 - 5 = \\pm 1$, what is the total margin width $M$?
          </p>
          <details class="proof-box">
            <summary>Show Solution</summary>
            <div class="proof-content">
              <p>
                <strong>Solution:</strong>
                <br>
                (a) The weight vector is $a = \\begin{pmatrix} 3 \\\\ 4 \\end{pmatrix}$. Its Euclidean norm is $\\|a\\|_2 = \\sqrt{3^2 + 4^2} = 5$.
                The unit normal vector is:
                $$\\hat{a} = \\frac{a}{\\|a\\|_2} = \\begin{pmatrix} 3/5 \\\\ 4/5 \\end{pmatrix} = \\begin{pmatrix} 0.6 \\\\ 0.8 \\end{pmatrix}$$
                (b) The distance from any point $x_0$ to $a^T x + b = 0$ is $\\frac{|a^T x_0 + b|}{\\|a\\|_2}$. For $x_0 = (0,0)$:
                $$\\text{dist}(0, \\mathcal{H}) = \\frac{|3(0) + 4(0) - 5|}{5} = \\frac{5}{5} = 1$$
                (c) The margin width is:
                $$M = \\frac{2}{\\|a\\|_2} = \\frac{2}{5} = 0.4$$
              </p>
            </div>
          </details>
        </div>

        <div class="practice-problem">
          <h4>Problem 2: Non-Separable Data Intuition</h4>
          <p>
            What happens to the hard-margin SVM problem $\\min \\frac{1}{2}\\|a\\|_2^2$ s.t. $y_i(a^T x_i + b) \\ge 1$ if the dataset is not linearly separable (i.e. positive and negative points overlap)?
          </p>
          <details class="proof-box">
            <summary>Show Solution</summary>
            <div class="proof-content">
              <p>
                <strong>Solution:</strong>
                If the dataset is not linearly separable, there is no pair $(a, b)$ that can simultaneously satisfy $y_i(a^T x_i + b) \\ge 1$ for all $i$. The feasible set $\\Omega$ becomes empty ($\\Omega = \\emptyset$).
                The optimization problem is said to be <strong>infeasible</strong>, and its optimal value is formally $+\\infty$.
                In practice, this motivates the <em>Soft-Margin SVM</em> (introduced in Lecture 19/20), where slack variables $\\xi_i \\ge 0$ are introduced to penalize margin violations.
              </p>
            </div>
          </details>
        </div>
      </section>
    """
    
    from gen_batch1 import html_template
    return html_template(title, meta, toc_items, content, prev_link, prev_title, next_link, next_title)

print("Module 1 generator ready.")
