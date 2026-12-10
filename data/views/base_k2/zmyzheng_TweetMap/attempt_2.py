from diagrams import Diagram, Edge

from diagrams.cloud.network import Internet
from diagrams.programming.framework import Angular
from diagrams.onprem.analytics import Elasticsearch
from diagrams.onprem.analytics import Flink
from diagrams.onprem.queue import Kafka
from diagrams.saas.social import Twitter


with Diagram("TweetMap Real-Time Streaming Architecture", direction="LR"):
    internet = Internet("Twitter Streaming API")

    collector = Flink("tweet-collector\nJava / Kafka\nHosebird client\nSinkable interface")
    processor = Flink("flink-processor\nJava / Flink\nKafkaEsProcessor\nTweetKafkaEsProcessor")
    api = Elasticsearch("rest-api-server\nJava / Spring Boot\nEsOperationRepository\nMapStruct")
    frontend = Angular("tweet-map-frontend\nSPA / Angular\nGoogle Maps")
    storage = Elasticsearch("Elasticsearch\nTweetRepository\nTerm/Date-Histogram Aggs")

    kafka = Kafka("Kafka\nMessage Bus")

    internet >> Edge(label="Streaming API") >> collector
    collector >> Edge(label="raw tweets") >> kafka
    kafka >> Edge(label="parsed/filtered tweets") >> processor
    processor >> Edge(label="indexed docs") >> storage
    frontend >> Edge(label="REST / geo + time queries") >> api
    api >> Edge(label="ES queries") >> storage