import diagrams
from diagrams import edges as edges
from diagrams import graph
from diagrams.render import render
from diagrams.aws.compute import EC2
from diagrams.aws.storage import S3
from diagrams.onprem.compute import Server
from diagrams.onprem.database import MariaDB
from diagrams.onprem.network import Nginx
from diagrams.onprem.vcs import Github
from diagrams.programming.framework import React
from diagrams.programming.language import JavaScript
from diagrams.onprem.network import Internet
from diagrams.onprem.groupware import Nextcloud
from diagrams.database import Database
from diagrams.onprem.identity import Dex
from diagrams.onprem.database import Redis

graph.LayoutGraph()
render("architecture", filename="architecture.png")