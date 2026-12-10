"""Retweet Leaderboard - AWS Serverless Architecture View.

This diagram models the event-driven, stateless serverless architecture described
in the consolidated analysis report. Components are grouped by architectural
concern (Tweet Ingestion, State Storage, API & UI), and edges show the data
flow between them.
"""

from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.database import DynamoDB, DynamoDBTable
from diagrams.aws.mobile import APIGateway
from diagrams.onprem.client import Internet, User
from diagrams.generic.blank import Blank
from diagrams.generic.device import Mobile


def build_diagram():
    with Diagram(
        "Retweet Leaderboard - Real-Time Serverless Architecture",
        direction="LR",
        out="/tmp/retweet_leaderboard_diagram.png",
        graph_attr={"label": "Stateless, Event-Driven, Serverless", "labelloc": "t"},
    ):
        # ---- Architectural clusters / concern groups ----
        with Cluster("Event Ingestion (Twitter Stream -> Lambda)"):
            twitter = Twitter()
            tweet_processor = TweetProcessor()
        with Cluster("State Storage (DynamoDB Single-Record Table)"):
            leaderboard = Leaderboard()
        with Cluster("API & UI (REST + Browser Polling)"):
            api_gateway = APIGateway()
            get_leaderboard = GetLeaderboard()
            user = User()
            browser = Browser()

        # ---- Data flow edges ----
        twitter >> tweet_processor
        tweet_processor >> leaderboard  # optimistic locking on version attr
        leaderboard << get_leaderboard  # read state
        get_leaderboard >> api_gateway
        api_gateway >> user
        user >> browser
        browser << get_leaderboard  # polls every 3s


class Twitter:
    pass

class TweetProcessor:
    pass

class Leaderboard:
    pass

class GetLeaderboard:
    pass

class User:
    pass

class Browser:
    pass


if __name__ == "__main__":
    build_diagram()