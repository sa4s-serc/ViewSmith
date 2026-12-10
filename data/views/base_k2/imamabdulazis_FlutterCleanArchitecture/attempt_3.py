import diagrams
from diagrams import Diagram, Edge
from diagrams.onprem.client import Browser
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.security import Sentry
from diagrams.onprem.network import Internet, Nginx
from diagrams.saas.logging import NewRelic
from diagrams.saas.monitoring import Grafana
from diagrams.firebase.grow import FCM
from diagrams.firebase.develop import Firestore
from diagrams.firebase.quality import Crashlytics
from diagrams.generic import Generic


with Diagram("FlutterCleanArchitecture - Educational Clean Architecture App", show=False, direction="TB"):
    # Client-side Flutter Application
    app = Generic("Flutter App\n(Presentation Layer)", shape="ellipse")

    # Presentation / BLoC layer
    login = Generic("Login\n(flutter_bloc, GetX)")
    home = Generic("Home\n(Post/Story widgets)")
    account = Generic("Account\n(Profile, Dark Mode)")
    menu = Generic("Menu\n(Locale, Language)")
    crypto = Generic("Crypto\n(Firebase Auth)")
    errors = Generic("Error\n(Sentry)")
    network = Generic("Network\n(Dio interceptors)")

    # Domain layer
    use_case = Generic("Use Cases\n(Either-based)")
    entity = Generic("Entities")

    # Data layer
    repository = Generic("Repository\n(SharedPreferences, Dio)")

    # External backend
    backend = Generic("REST Backend\n(Express JS)")
    db = PostgreSQL("PostgreSQL\n(Backend DB)")
    fcm = FCM("Firebase\nCloud Messaging")
    firestore = Firestore("Firestore\n(Stored Tokens)")
    crash = Crashlytics("Crashlytics")

    # External infrastructure
    internet = Internet("Internet")
    nginx = Nginx("Nginx\n(API Gateway)")
    grafana = Grafana("Grafana\n(Monitoring)")
    newrelic = NewRelic("New Relic\n(Alarms)")

    # Routing
    browser = Browser("User\n(Browser/App)")
    api = Generic("GetX Router\n(Routes)")
    api_pod = Generic("GetIt\n(DI Container)")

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
    repository >> Edge(label="local") >> app
    backend >> Edge(label="serves") >> db
    backend >> Edge(label="pushes") >> fcm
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