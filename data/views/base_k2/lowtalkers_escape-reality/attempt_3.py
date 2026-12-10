import os
import diagrams
from diagrams import Diagram, Cluster, Edge
from diagrams.aws.storage import S3
from diagrams.onprem.compute import Server
from diagrams.onprem.database import MariaDB
from diagrams.programming.framework import React
from diagrams.onprem.network import Internet
from diagrams.onprem.vcs import Github
from diagrams.aws.compute import EC2

# Helper to build a labeled edge with a single style
def link(a, b, label, style="solid"):
    return Edge(label=label, style=style)

with Diagram(
    name="ImmerseVR Architecture",
    filename=os.path.abspath("immersevr_architecture.png"),
    direction="TB",
    outformat="png",
) as diagram:
    with Cluster("Client Side (React 15 + A-Frame + A-Frame-React)") as client:
        app = React("App.js\nCentralized Mutable State")
        image = React("Image.js\n360° Viewing Plane")
        textplane = React("TextPlane.js\nInfo-Card Helpers")
        home = React("Home.js\nLobby Carousel")

        with Cluster("Scene Structure\n(SF.js, Berlin.js, Rome.js, Milan.js, Louvre.js)") as scenes:
            sf = React("SF.js")
            berlin = React("Berlin.js")
            rome = React("Rome.js")
            milan = React("Milan.js")
            louvre = React("Louvre.js")

        with Cluster("Comment Interaction\n(Voice + Typed)") as comments:
            voice = React("annyang\nSpeech Recognition")
            typed = React("prompt()\nText Input")
            observer = React("onRaycasterIntersected\nObserver / Listener Pattern")

        home >> link("carousel navigation", "solid")
        app >> link("centralizes state", "invis")
        app >> link("renders", "invis") >> link("x", "invis") >> image
        textplane >> link("info cards with math helpers", "invis")
        home >> link("connects scenes", "invis")

        for scene in [sf, berlin, rome, milan, louvre]:
            app >> link("renders", "invis") >> link("x", "invis") >> scene
            scene >> link("duplicated boilerplate:\nCamera/Sky/Light", "dashed")

        voice >> link("feeds comments", "invis") >> observer
        typed >> link("feeds comments", "invis") >> observer
        observer >> link("decouples interaction from persistence", "solid")

    with Cluster("Server Side (Express 4 + Sequelize 4)") as server:
        server_api = Server("server.js\nMain Express API")
        controllers = React("db/controllers/\nThin Sequelize Wrappers")
        models = React("db/models/index.js\nModel Registry")
        utilities = React("server/lib/\nutilities.js")

        server_api >> link("auth: bcrypt + cookie sessions", "invis")
        controllers >> link("wraps DB calls", "invis")
        models >> link("associations:\nUser<->Photo, User<->Like,\nUser<->Bookmark", "invis")
        server_api >> link("photo upload: base64 -> resized-512", "invis")
        controllers >> link("findOne/create callbacks", "invis")
        utilities >> link("Wikipedia fetch +\nbase64 decode", "invis")

    database = MariaDB("MariaDB\n(db/schema.sql)")
    s3 = S3("S3 vrpics bucket\n(original + resized-512)")
    wikipedia = Internet("Wikipedia API\nGET /getWikiArticleTitle")

    server_api >> link("comment/like/bookmark endpoints", "invis")
    server_api >> link("stores photos in S3", "invis")
    server_api >> link("persist via Sequelize", "invis") >> database

    with Cluster("External Services") as external:
        s3 >> link("photo storage", "invis")
        wikipedia >> link("article paragraph", "invis")

    internet = Internet("Browser / HMD User")
    internet >> link("HTTPS", "invis") >> server_api
    internet >> link("voice mic input", "invis") >> voice
    internet >> link("click RingTags", "invis") >> image

    github = Github("github.com\nImmerseVR")
    internet >> link("source control", "invis") >> github

    with Cluster("Environmental Configuration") as env:
        env_conf = React(".env\nDB creds, session secret, AWS keys")
        env_conf >> link("loaded by Express + Sequelize", "invis")

    with Cluster("Deployment (Webpack/Babel Build)") as deploy:
        ec2 = EC2("AWS EC2\n(Express server)")
        s3 >> link("hosted bucket", "invis") >> ec2
        internet >> link("HTTPS", "invis") >> ec2
        ec2 >> link("serves API", "invis") >> server_api
        database >> link("sequelize.sync()", "invis") >> ec2

diagram.render()