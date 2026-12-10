import diagrams

from diagrams import Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamodbTable
from diagrams.aws.integration import Appsync, SNS
from diagrams.aws.ml import Translate
from diagrams.gcp.ml import AutoMLTranslation
from diagrams.aws.mobile import MobileApp
from diagrams.onprem.client import Client
from diagrams.generic.blank import Blank

with diagrams.HubGraph("reinvent2022-vote-app", filename="vote-app-architecture", direction="LR") as graph:

    client = Client("Next.js Client", "app/index.tsx")
    appsync = Appsync("AppSync GraphQL API", "src/schema.graphql")
    sns = SNS("SNS Topic", "voting-events")
    dynamo = DynamodbTable("VoteStore", "DynamoDB")
    translate = AutoMLTranslation("AWS Translate", "src/translate.ts")
    lambda_publish = Lambda("publishToSNS", "publishToSNS.ts")
    lambda_save = Lambda("saveToDynamoDB", "saveToDynamodb.ts")
    lambda_translate = Lambda("translateMessage", "translateMessage.ts")

    client >> Edge(label="HTTPS + GraphQL", color="blue") >> appsync

    appsync >> Edge(label="pipeline resolver", color="green") >> lambda_publish
    lambda_publish >> Edge(label="publish vote") >> sns
    lambda_publish >> Edge(label="fan-out") >> sns
    lambda_save >> Edge(label="conditional write", color="orange") >> dynamo
    lambda_translate >> Edge(label="translate message") >> translate

    lambda_publish >> Edge(color="gray") >> lambda_save
    lambda_save >> Edge(color="gray") >> lambda_translate

    appsync >> Edge(label="onPlusOne subscription", color="purple") >> lambda_publish

    graph.node("client", "Voting UI\n- BR / CM teams\n- Multilingual messages")

    graph.render()

print("Diagram rendered: vote-app-architecture")