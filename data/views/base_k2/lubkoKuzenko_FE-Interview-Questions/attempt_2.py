from diagrams import Diagram
from diagrams.generic.blank import Blank
from diagrams.generic.device import Tablet
from diagrams.generic.network import Switch
from diagrams.generic.os import LinuxGeneral
from diagrams.onprem.network import Apache
from diagrams.programming.framework import Angular, Django, FastAPI, Flask, React
from diagrams.programming.language import JavaScript, Kotlin, Python, TypeScript
from diagrams.generic.virtualization import Virtualbox


with Diagram("Interview Questions Repository Architecture", filename="interview_questions_arch", direction="LR"):
    user = Tablet("Interview Candidate")

    # Foundational Layer
    how_web = Blank("How the Web Works\n(Request/Response Lifecycle)")
    html = Blank("HTML\n47 Q&A")
    css = Blank("CSS\n29 Q&A")
    js_basic = Blank("JavaScript Core\nES6+ Async DOM OOP")

    # Framework Layer
    react = React("React\n130+ Q&A")
    angular = Angular("Angular\n224 Q&A")
    django = Django("Django")
    flask = Flask("Flask")
    fastapi = FastAPI("FastAPI")

    # Language/Coding Layer
    kotlin = Blank("Kotlin")
    py_general = Blank("Coding\nGeneral Q&A")
    py_lang = Python("Python")

    # Supporting Services
    git = Blank("Git Repository")
    switch = Switch("Package Structure")
    linux = LinuxGeneral("Dev Environment")

    # Knowledge Flow
    user >> how_web
    how_web >> html
    how_web >> css
    css >> js_basic
    js_basic >> react
    js_basic >> angular
    react >> django
    react >> flask
    angular >> kotlin
    js_basic >> py_general
    py_general >> py_lang
    git >> switch
    switch >> how_web
    user >> git
    linux >> user

    # READMEs
    for section in [how_web, html, css, js_basic, react, angular, django, flask, fastapi, kotlin, py_general]:
        section.note("Consistent Q&A Format: Question → Answer → Code Example → Caveats")

    # Metadata Annotations
    note = Blank("Key Design Patterns\nRevealing Module, Proxy, HOC, Container/Presentational,\nSaga, Callback/Memoization")
    how_web >> note
    note.note("Security: XSS Prevention, CSP, CSRF/XSRF")
    note >> Virtualbox("Modern Dev Stack: VS Code, Node, Docker")
    apache = Apache("Static Hosting")
    note >> apache
    apache.note("GitHub Pages / Netlify")