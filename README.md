# Sugali Harshavardhan — Data Analytics & ML Portfolio

Static personal portfolio website for **Sugali Harshavardhan** (B.Tech ECE, Data Analytics & Machine Learning). Built with semantic HTML5, responsive CSS3, and vanilla JavaScript—with zero build step or backend dependencies.

---

## Key Features

- **Hero & Metrics**: Profile portrait (`Gemini_Generated_Image_x6fv7ax6fv7ax6fv.png`), quick-glance stats (`2` publications, `3` projects, `89%` CGPA), direct phone/email/LinkedIn links, and primary CTAs.
- **About & Experience Timeline**: Academic summary, core capabilities, Deloitte Australia (Forage) Data Analytics simulation, and LearnTricks Machine Learning internship.
- **Technical Skills**: Categorized skill cards covering Python, SQL, Pandas, NumPy, Scikit-learn, Tableau, PowerBI, CNN, YOLO, ViT, and Swin Transformer.
- **Projects & Publications**: Forensic Analytics Dashboard, MNIST Handwritten Digit Recognition (CNN), Real-Time Vehicle Counter (YOLOv8), plus links to IECOM and AICTE conference papers.
- **Responsive Navigation & Accessibility**: Mobile drawer menu with `aria-expanded` and `Escape`-key dismissal, skip-to-content link, `:focus-visible` outlines, scroll-to-top button, and `prefers-reduced-motion` support.

---

## Architecture & Visual Layout

```mermaid
flowchart LR
    A["index.html\n(Semantic Sections & Nav)"] --> B["style.css\n(1024px / 768px Breakpoints)"]
    A --> C["script.js\n(ScrollSpy, Menu, Observer)"]
    C --> D["IntersectionObserver\n(prefers-reduced-motion aware)"]
    C --> E["Mobile Drawer & ScrollTop\n(ARIA + Escape Key)"]
```

### Desktop & Mobile Layout Wireframes

```text
Desktop (> 768px):
+-------------------------------------------------------------------------+
| HV.            About  Experience  Skills  Projects  Education  Contact  |
+-------------------------------------------------------------------------+
|  +-----------------+   [Final Year B.Tech Student]                      |
|  | [Profile Photo] |   Sugali Harshavardhan                             |
|  | [2] [3]  [89%]  |   Data Analytics & Machine Learning Engineer       |
|  +-----------------+   [Phone] [Email] [LinkedIn]  |  [Get In Touch]    |
+-------------------------------------------------------------------------+
| About (3-Column Grid)  |  Experience Timeline  |  Skills (3x2 Grid)     |
| Projects (3 Cards)     |  Education Card       |  Publications (2 Cards)|
| Extracurricular (2)    |  Contact Details + Visual Card                 |
+-------------------------------------------------------------------------+

Mobile (<= 768px):
+------------------------------------+
| HV.                           [=]  |  <-- Hamburger toggles #mobileMenu
+------------------------------------+
|         [Profile Photo]            |
|        [2]   [3]   [89%]           |
|  Sugali Harshavardhan              |
|  [Get In Touch]  [View Projects]   |
|  Stacked Single-Column Sections    |
+------------------------------------+
```

---

## Repository Structure

```text
Harshavardhan-/
├── index.html                           # Semantic markup for all portfolio sections
├── style.css                            # Theme variables, animations, responsive rules
├── script.js                            # Mobile menu, scrollspy, reveals, scroll-to-top
├── Gemini_Generated_Image_x6fv7ax6fv7ax6fv.png  # Hero profile portrait
├── tests/
│   └── smoke_test.py                    # Stdlib-only HTML/CSS/JS integrity checks
├── .github/workflows/
│   └── ci.yml                           # Automated smoke test + Node syntax check
├── .gitignore
└── README.md
```

---

## Local Setup & Usage

Serve the repository root with any static HTTP server:

```bash
python -m http.server 8000
# Open http://localhost:8000/
```

---

## Testing

Run the static HTML/CSS/JS smoke suite and JavaScript syntax check:

```bash
python tests/smoke_test.py
node --check script.js
```
