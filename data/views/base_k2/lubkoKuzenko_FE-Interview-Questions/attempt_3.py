from diagrams import Diagram, Edge

with Diagram(
    "Interview Questions Repository Architecture",
    filename="interview_questions_arch",
    direction="LR",
):
    user = Edge("Interview Candidate", style="invis")

    # Foundational Layer
    how_web = Edge("How the Web Works\n(Request/Response Lifecycle)", style="filled")
    html = Edge("HTML\n47 Q&A", style="filled")
    css = Edge("CSS\n29 Q&A", style="filled")
    js_basic = Edge("JavaScript Core\nES6+ Async DOM OOP", style="filled")

    # Framework Layer
    react = Edge("React\n130+ Q&A", style="filled")
    angular = Edge("Angular\n224 Q&A", style="filled")

    # Language/Coding Layer
    kotlin = Edge("Kotlin")
    py_general = Edge("Coding\nGeneral Q&A")
    py_lang = Edge("Python")

    # Supporting Services
    git = Edge("Git Repository", style="filled")
    switch = Edge("Package Structure")
    linux = Edge("Dev Environment")

    # Connections & Flows
    user >> how_web
    how_web >> html
    how_web >> css
    css >> js_basic
    js_basic >> react
    js_basic >> angular
    js_basic >> py_general
    react >> kotlin
    py_general >> py_lang
    git >> switch
    switch >> how_web
    user >> git
    linux >> user

    # Knowledge Flow Annotations
    for section in [how_web, html, css, js_basic, react, angular, kotlin, py_general]:
        section.note("Consistent Q&A Format: Question → Answer → Code Example → Caveats")

    # Design Patterns & Dev Stack
    patterns = Edge("Key Design Patterns\nRevealing Module, Proxy, HOC, Container/Presentational,\nSaga, Callback/Memoization", style="filled")
    patterns.note("Security: XSS Prevention, CSP, CSRF/XSRF")
    patterns >> how_web
    patterns >> git
    dev_stack = Edge("Modern Dev Stack: VS Code, Node, Docker", style="filled")
    patterns >> dev_stack
    dev_stack.note("Docker containerized development environment")
    hosting = Edge("Static Hosting\nGitHub Pages / Netlify", style="filled")
    patterns >> hosting
    hosting.note("Deploys markdown READMEs as static sites")