import diagrams
from diagrams import Diagram, Cluster, Edge
from diagrams.aws.storage import S3
from diagrams.onprem.compute import Server
from diagrams.onprem.database import MariaDB
from diagrams.programming.framework import React
from diagrams.programming.language import JavaScript
from diagrams.onprem.network import Internet
from diagrams.onprem.vcs import Github
from diagrams.aws.compute import EC2

with Diagram("ImmerseVR Architecture", filename="immersevr_architecture.png", direction="TB") as diagram:
    with Cluster("Client Side (React 15 + A-Frame + A-Frame-React + Webpack/Babel)") as client:
        react = React("App.js")
        image = React("Image.js")
        textplane = React("TextPlane.js")
        home = React("Home.js")

        with Cluster("Scene Structure (SF.js, Berlin.js, Rome.js, Milan.js, Louvre.js)") as scenes:
            sf = React("SF.js")
            berlin = React("Berlin.js")
            rome = React("Rome.js")
            milan = React("Milan.js")
            louvre = React("Louvre.js")

        with Cluster("Comment Interaction (Voice + Typed)") as comments:
            voice = React("annyang Speech Recognition")
            typed = React("prompt() Text Input")
            observer = React("onRaycasterIntersected Observer Pattern")

        image >> Edge(label="renders")
        textplane >> Edge(label="info cards with math helpers")
        home >> Edge(label="carousel navigation")
        react >> Edge(label="centralizes state", style="invis")

        react >> Edge(label="renders", style="invis")
        image >> Edge(label="used by", style="invis")
        home >> Edge(label="connects", style="invis")

        for scene in [sf, berlin, rome, milan, louvre]:
            scene >> Edge(label="duplicated boilerplate: Camera/Sky/Light", style="dashed")
            react >> Edge(label="renders", style="invis")

        observer >> Edge(label="voice capture", style="invis")
        observer >> Edge(label="typed input", style="invis")
        voice >> Edge(label="feeds", style="invis")
        typed >> Edge(label="feeds", style="invis")
        observer >> Edge(label="decouples interaction from persistence")

    with Cluster("Server Side (Express 4 + Sequelize 4)") as server:
        server_api = Server("server.js Main Express API")
        controllers = React("db/controllers/ Thin Sequelize Wrappers")
        models = React("db/models/index.js Model Registry")
        utilities = React("server/lib/utilities.js")

        server_api >> Edge(label="uses", style="invis")
        controllers >> Edge(label="wraps", style="invis")
        models >> Edge(label="associations: User<->Photo, User<->Bookmark, User<->Like")

    database = MariaDB("MariaDB (db/schema.sql)")
    s3 = S3("S3 vrpics bucket (AWS S3)")
    wikipedia = Internet("Wikipedia API (GET /getWikiArticleTitle)")

    server_api >> Edge(label="auth: bcrypt + cookie sessions", style="invis")
    server_api >> Edge(label="photo upload: base64 -> resized-512", style="invis")
    server_api >> Edge("comment/like/bookmark endpoints", style="invis")
    controllers >> Edge("findOne/create callbacks", style="invis")
    server_api >> Edge("stores photos in S3", style="invis")
    database >> Edge("persist comments/likes/bookmarks", style="invis")

    with Cluster("External Services") as external:
        wikipedia >> Edge(label="fetch article paragraph", style="invis")
        s3 >> Edge(label="store original + resized-512", style="invis")

    internet = Internet("Browser / HMD User")
    internet >> Edge("HTTPS", style="invis")
    internet >> Edge("voice mic input", style="invis") >> Edge("x", style="invis")
    internet >> Edge("click RingTags", style="invis") >> Edge("x", style="invis")

    github = Github("github.com (ImmerseVR)")
    github >> Edge("source code", style="invis")

    with Cluster("Environmental Configuration") as env:
        env_conf = React(".env (DB credentials, session secret, AWS keys)")
        env_conf >> Edge("loaded by Express + Sequelize", style="invis")

    internet >> Edge("uploads base64 photos")
    server_api >> Edge("s3 upload handling")
    database >> Edge("sequelize.sync()")
    utilities >> Edge("Wikipedia fetch + base64 decode", style="invis")
    wikipedia >> Edge("GET /getWikiArticleTitle", style="invis")