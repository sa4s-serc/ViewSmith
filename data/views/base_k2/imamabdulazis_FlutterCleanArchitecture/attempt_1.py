import diagrams
from diagrams import Diagram, Edge
from diagrams.generic.client import Client
from diagrams.generic.server import Server
from diagrams.onprem.client import Browser
from diagrams.onprem.network import Internet
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.analytics import DataDog
from diagrams.onprem.logging import Loki
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Sentry
from diagrams.onprem.network import Nginx
from diagrams.saas.logging import NewRelic
from diagrams.saas.monitoring import Grafana
from diagrams.k8s.compute import Pod
from diagrams.k8s.controlplane import API
from diagrams.k8s.network import Service
from diagrams.k8s.storage import PersistentVolume
from diagrams.onprem.cluster import Kubernetes
from diagrams.firebase.grow import FCM
from diagrams.firebase.develop import Firestore
from diagrams.firebase.quality import Crashlytics
from diagrams.generics import Generic


with Diagram("FlutterCleanArchitecture - Educational Clean Architecture App", show=False, direction="LR"):

    # Client-side Flutter Application
    app = Client("Flutter App\n(Presentation Layer)")
    app.setattr("shape", "ellipse")

    # Presentation / BLoC layer
    login = Pod("Login\n(flutter_bloc)")
    home = Pod("Home\n(Post/Story widgets)")
    account = Pod("Account\n(Profile, Dark Mode)")
    menu = Pod("Menu\n(Locale, Language)")
    crypto = Pod("Crypto\n(Firebase Auth)")
    errors = Pod("Error\n(Sentry)")
    network = Pod("Network\n(Dio interceptors)")

    # Domain layer
    use_case = Pod("Use Cases\n(Either-based)")
    entity = Pod("Entities")

    # Data layer
    repository = Pod("Repository\n(SharedPreferences, Dio)")

    # External backend
    backend = Server("REST Backend\n(Express JS)")
    db = PostgreSQL("PostgreSQL\n(Backend DB)")
    fcm = FCM("Firebase\nCloud Messaging")
    firestore = Firestore("Firestore\n(Stored Tokens)")
    crash = Crashlytics("Crashlytics")

    # External infrastructure
    internet = Internet("Internet")
    nginx = Nginx("Nginx\n(API Gateway)")
    grafana = Grafana("Grafana\n(Monitoring)")
    datadog = DataDog("DataDog\n(Metrics)")
    loki = Loki("Loki\n(Logs)")
    newrelic = NewRelic("New Relic\n(Alarms)")

    # Routing
    browser = Browser("User\n(Browser/App)")

    # Containers
    api = API("GetX Router\n(Routes)")
    api_pod = Pod("GetIt\n(DI Container)")

    # Flows
    browser >> Edge(label="navigates to") >> app
    app >> Edge(label="renders") >> login
    app >> Edge(label="renders") >> home
    app >> Edge(label="renders") >> account
    app >> Edge(label="renders") >> menu
    app >> Edge(label="auth") >> crypto
    app >> Edge(label="errors") >> errors
    app >> Edge(label="network") >> network
    login >> Edge(label="calls") >> use_case
    home >> Edge(label="fetches") >> use_case
    account >> Edge(label="fetches") >> use_case
    use_case >> Edge(label="uses") >> entity
    use_case >> Edge(label="invokes") >> repository
    repository >> Edge(label="remote") >> backend
    repository >> Edge(label="local") >> app.setattr("shape", "none") or app
    backend >> Edge(label="serves") >> db
    backend >> Edge(label="pushes") >> fcm
    backend >> Edge(label="logs") >> loki
    backend >> Edge(label="metrics") >> datadog
    crypto >> Edge(label="stores") >> firestore
    errors >> Edge(label="reports") >> crash
    app >> Edge(label="observes") >> grafana
    app >> Edge(label="alarms") >> newrelic
    api >> Edge(label="routes") >> login
    api >> Edge(label="routes") >> home
    api >> Edge(label="routes") >> account
    api >> Edge(label="routes") >> menu
    api_pod >> Edge(label="resolves") >> login
    api_pod >> Edge(label="resolves") >> repository
    nginx >> Edge(label="proxies") >> backend
    internet >> Edge(label="reaches") >> nginx
    app >> Edge(label="deploys to") >> Kubernetes
    Kubernetes >> Edge(label="runs") >> Pod("Bloc Workers")
    Pod("Bloc Workers") >> Edge(label="publishes") >> RabbitMQ("RabbitMQ\n(Messages)")
    RabbitMQ >> Edge(label="consumed by") >> Pod("Consumers")