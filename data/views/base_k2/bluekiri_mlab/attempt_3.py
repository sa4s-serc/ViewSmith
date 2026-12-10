from diagrams import Diagram, Edge
from diagrams.onprem.network.Haproxy import Haproxy
from diagrams.onprem.compute.Server import Server
from diagrams.onprem.database.MongoDB import MongoDB
from diagrams.onprem.queue.Zookeeper import Zookeeper
from diagrams.generic.blank.Blank import Blank
from diagrams.saas.Saas import Saas


with Diagram("bluekiri_mlab ML Model Management Platform", show=False) as diag:
    client = Blank("Client / Browser", direction="left")
    smtp = Saas("SMTP Email")
    zk = Zookeeper("ZooKeeper\n(3 replicas)")
    mongo = MongoDB("MongoDB\n(mongoengine)")
    nginx = Haproxy("nginx\n(reverse proxy)")
    dashboard = Server("Dashboard\nFlask + Flask-Admin\n+ React UI")
    worker = Server("Worker\nFalcon + gunicorn")
    model_artifact = Blank("Pickled ML Model\n(dill / picklelize_model/model.p)")
    worker_registry = Blank("Worker Registry\n/mlab/workers/<host>/model")

    client >> Edge(label="HTTP/HTTPS", color="blue") >> nginx
    nginx >> Edge(label="proxy", color="blue") >> dashboard
    nginx >> Edge(label="proxy", color="blue") >> worker
    dashboard >> Edge(label="CRUD / orchestration", color="green") >> mongo
    dashboard >> Edge(label="watch / heartbeat", color="green") >> zk
    worker >> Edge(label="register / model-change fanout", color="green") >> zk
    worker >> Edge(label="read/write state", color="green") >> mongo
    worker << Edge(label="inference / model serving", color="red", dashed=True) << nginx
    dashboard >> Edge(label="upload model", color="purple") >> model_artifact
    zk >> Edge(label="model change", color="orange") >> worker
    worker << Edge(label="load model", color="orange", dashed=True) << model_artifact
    worker >> Edge(label="error / log", color="red") >> mongo
    mongo << Edge(label="error notification", color="red", dashed=True) << smtp
    worker >> Edge(label="registry", color="gray", style="invis", penwidth=0) >> worker_registry