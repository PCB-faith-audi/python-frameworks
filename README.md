# 🧰 Python Frameworks (Web, API, Dashboards) — Purpose, Features, Trade-offs

![Python frameworks banner](assets/banner.svg)

This repo is a **quick tour of popular Python frameworks** through tiny “Hello World” examples.

**Goal:** help you understand what each framework is *for*, what it typically provides out-of-the-box, and the **main advantages vs limitations** so you can pick the right tool.

## 📦 What’s in this repo
Each file is a minimal example:

- `bottle.py` — Bottle
- `cherrypy.py` — CherryPy
- `dash.py` — Dash
- `django.py` — Django
- `falcon.py` — Falcon
- `fastAPI.py` — FastAPI
- `flask.py` — Flask
- `gradio.py` — Gradio
- `panel.py` — Panel
- `pyramid.py` — Pyramid
- `sanic.py` — Sanic
- `streamlit.py` — Streamlit
- `tornado.py` — Tornado
- `turbogears.py` — TurboGears
- `web2py.py` — web2py

> Note: These are intentionally small. Some frameworks (especially **Django** and **web2py**) are normally used via project scaffolding/CLIs, so the snippet shows the *shape* of code, not a full project.

## ⚡ Quick start (recommended)
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
```

Then install and run a framework example.

Example:
```bash
pip install flask
python flask.py
```

## 🗺️ Frameworks by category

![Framework map by category](assets/framework-map.svg)

### 🏗️ Full-stack web frameworks (batteries included)
These are best when you want *a whole web platform* (ORM, migrations, templating, auth patterns, admin, etc.).

#### Django 🛡️
**Purpose:** full-featured framework for database-backed web apps.

**Core functionalities**
- URL routing, views, templates
- ORM + migrations, forms, admin interface
- Auth/session system, security defaults, middleware

**Advantages**
- Very productive for CRUD apps; excellent ecosystem
- Strong conventions and security posture

**Limitations**
- Heavier learning curve; more “framework way”
- Pure microservices/APIs can feel overbuilt

---

#### TurboGears 🧱
**Purpose:** full-stack, WSGI-based framework (historically aimed at rapid development).

**Core functionalities**
- MVC-ish structure, routing/controllers, templating integrations
- Pluggable components (varies by version/stack)

**Advantages**
- Productive “full-stack” approach for server-rendered apps

**Limitations**
- Smaller community compared to Django/Flask/FastAPI
- Fewer modern tutorials; ecosystem less active

---

#### web2py 🧩
**Purpose:** integrated full-stack framework emphasizing simplicity and a built-in web IDE.

**Core functionalities**
- Built-in admin, forms, DAL (database abstraction), scaffolding
- Convention-based app structure (controllers/models/views)

**Advantages**
- Very quick prototyping; many features bundled

**Limitations**
- Less common in modern greenfield projects
- Deployment/integration patterns can differ from mainstream WSGI/ASGI stacks

---

### 🧪 Micro web frameworks (minimal core, assemble what you need)
These excel at small-to-medium apps, teaching, and custom architectures.

#### Flask 🍶
**Purpose:** lightweight WSGI web framework with a huge ecosystem.

**Core functionalities**
- Routing + request/response handling
- Jinja2 templating (commonly used)
- Extensions for auth, ORM, admin, etc.

**Advantages**
- Very approachable and flexible
- Massive extension ecosystem

**Limitations**
- Architecture choices are on you (can lead to inconsistent patterns)
- Async-first workloads are better served by ASGI frameworks

---

#### Bottle 🍼
**Purpose:** ultra-small, single-file-friendly micro framework.

**Core functionalities**
- Routing, templates, basic server
- Minimal dependencies

**Advantages**
- Great for tiny services, prototypes, and learning

**Limitations**
- Smaller ecosystem than Flask
- Not ideal for large applications without careful structure

---

#### CherryPy 🍒
**Purpose:** minimalist framework that can act as both a web framework and embedded HTTP server.

**Core functionalities**
- Object-publishing style (methods exposed as endpoints)
- Built-in production-capable server options

**Advantages**
- Straightforward for small apps; fewer moving parts

**Limitations**
- Less popular today; smaller ecosystem and mindshare

---

#### Pyramid 🏛️
**Purpose:** “start small, finish big” framework—more structured than Flask, lighter than Django.

**Core functionalities**
- Flexible routing/views, configuration system
- Strong integration patterns; extensible architecture

**Advantages**
- Scales well from small to complex apps
- Very flexible for custom needs

**Limitations**
- Smaller community than Django/Flask
- More setup/concepts than micro frameworks

---

### 🚀 API-first and performance-oriented frameworks
These are designed for APIs (JSON, validation, async, high throughput, low overhead).

#### FastAPI 📘
**Purpose:** modern ASGI framework for building APIs with validation and automatic docs.

**Core functionalities**
- Type-hint-based request/response validation
- Automatic OpenAPI + Swagger UI/Redoc
- Async endpoints, dependency injection patterns

**Advantages**
- Excellent developer experience for APIs
- Great performance; strong typing and documentation story

**Limitations**
- You’ll still pick your DB/ORM, background jobs, auth strategy, etc.
- Production requires an ASGI server (e.g., `uvicorn`)

---

#### Falcon 🦅
**Purpose:** minimalist, high-performance framework focused on REST APIs.

**Core functionalities**
- Very low-level HTTP primitives
- Explicit request/response lifecycle

**Advantages**
- Extremely fast and predictable; great for “thin” APIs

**Limitations**
- Less “batteries included” (validation, docs, auth are add-ons)
- You write more plumbing compared to FastAPI

---

#### Sanic ⚡
**Purpose:** async-first web framework for high concurrency.

**Core functionalities**
- Async request handlers, routing
- WebSocket and async-friendly patterns (depending on version)

**Advantages**
- Good fit for realtime-ish apps (many concurrent connections)

**Limitations**
- Smaller ecosystem than FastAPI
- Be mindful of async correctness and deployment choices

---

#### Tornado 🌪️
**Purpose:** mature async networking framework; great for long-lived connections.

**Core functionalities**
- Non-blocking I/O, event loop, web server
- WebSockets and streaming support

**Advantages**
- Battle-tested for realtime apps

**Limitations**
- Different “feel” than modern ASGI frameworks
- Some teams prefer ASGI standardization today

---

### 📊 Data apps, dashboards, and ML demos
These prioritize interactive UIs, rapid iteration, and data/ML workflows.

#### Streamlit 🎛️
**Purpose:** fastest path from Python script to interactive data app.

**Core functionalities**
- UI widgets from Python, reactive reruns
- Built-in charts, media, caching primitives

**Advantages**
- Extremely quick to build internal tools and prototypes

**Limitations**
- App structure is script-centric; complex multi-user apps need care
- Not a general-purpose web framework

---

#### Dash 📈
**Purpose:** analytical web apps (Plotly-based) with a component model.

**Core functionalities**
- Declarative layout + callbacks
- Strong Plotly integration for interactive charts

**Advantages**
- Great for dashboards; strong plotting story

**Limitations**
- Callback architecture can get complex at scale
- Not intended for general CRUD websites

---

#### Panel 🧱
**Purpose:** build interactive web apps from Python (HoloViz ecosystem).

**Core functionalities**
- Widgets, layouts, and server deployment
- Works well with Bokeh/HoloViews/hvPlot

**Advantages**
- Flexible for scientific/data tooling; rich layout options

**Limitations**
- Ecosystem knowledge helps (Bokeh/HoloViz concepts)
- Not a typical “web app + ORM” framework

---

#### Gradio 🤖
**Purpose:** quickly wrap ML/data functions into shareable web UIs.

**Core functionalities**
- UI components (text, images, audio, etc.)
- Local web app + easy sharing patterns

**Advantages**
- Perfect for demos, model previews, internal review tools

**Limitations**
- Not a general-purpose web framework
- Long-lived production apps may need more control than Gradio provides

---

## 🧾 Comparison summary (high-level)
| Framework | Category | Best for | Biggest strengths | Main trade-offs |
|---|---|---|---|---|
| Django | Full-stack web | CRUD apps, admin panels, content sites | ORM/admin/security conventions | Heavier; more opinions |
| Flask | Micro web | Small/medium web apps, custom architectures | Simplicity + huge ecosystem | You assemble many pieces |
| Bottle | Micro web | Tiny apps, learning, prototypes | Single-file simplicity | Smaller ecosystem |
| CherryPy | Micro web | Small apps, embedded server use | Straightforward, fewer dependencies | Less popular today |
| Pyramid | Web framework | Apps that may grow in complexity | Flexible, scales well | More concepts than micro |
| TurboGears | Full-stack web | Rapid server-rendered apps | Integrated full-stack approach | Smaller modern ecosystem |
| web2py | Full-stack web | Fast prototyping with bundled features | Built-in tooling/features | Less common in new projects |
| FastAPI | API-first (ASGI) | APIs, microservices | Validation + docs + async | Choose your own app stack parts |
| Falcon | API-first (WSGI/ASGI) | Very fast “thin” APIs | Minimal overhead | More manual plumbing |
| Sanic | Async web | High-concurrency services | Async-first | Smaller ecosystem |
| Tornado | Async networking | WebSockets, streaming, realtime | Mature non-blocking core | Different style vs ASGI-first |
| Streamlit | Data apps | Internal tools, dashboards | Extremely fast iteration | Not general-purpose web |
| Dash | Dashboards | Analytics dashboards | Plotly + callback model | Complexity at scale |
| Panel | Data apps | Scientific/data tooling | HoloViz integration, layouts | Learning curve for ecosystem |
| Gradio | ML demos | Model demos, quick UIs | Easy components + sharing | Not general-purpose web |

## 🧭 Choosing the right one (quick guide)

![Quick framework picker flow](assets/pick-flow.svg)
- Want a full website with DB, auth, admin? → **Django**
- Want a flexible lightweight web app? → **Flask** (or **Pyramid** if you want more structure)
- Want a modern API with typing + docs? → **FastAPI**
- Want an ultra-lean high-performance API core? → **Falcon**
- Need lots of concurrent connections / websockets? → **Tornado** or **Sanic**
- Building dashboards/internal tools? → **Streamlit**, **Dash**, or **Panel**
- Showing an ML model quickly? → **Gradio**

## Important limitations (for this repo)
- These are **minimal examples**, not production templates.
- Production apps need: input validation, auth, logging, error handling, configuration, deployment, and security hardening.
- Some examples require installing extra runtime servers (e.g., ASGI servers for ASGI frameworks).
