from diagrams.generic.blank import Blank
from diagrams.generic.device import Tablet
from diagrams.generic.network import Subnet
from diagrams.generic.os import LinuxGeneral
from diagrams.programming.framework import Django
from diagrams.gis.javascript import Maplibre
from diagrams.aws.storage import S3
from diagrams.aws.network import CloudFront


class RawDataSources:
    def __init__(self):
        self.node = Blank("Raw Data Sources")


class ETL:
    def __init__(self):
        self.node = Django("ETL Pipeline")


class ScoringEngine:
    def __init__(self):
        self.node = LinuxGeneral("Scoring Engine")


class TileGenerator:
    def __init__(self):
        self.node = LinuxGeneral("Tile Generator")


class S3Storage:
    def __init__(self):
        self.node = S3("S3 Data Warehouse")


class CloudFrontCDN:
    def __init__(self):
        self.node = CloudFront("CloudFront CDN")


class GatsbyClient:
    def __init__(self):
        self.node = Maplibre("Gatsby/React Client")


def main():
    raw_sources = RawDataSources()
    etl = ETL()
    scoring = ScoringEngine()
    tile_gen = TileGenerator()
    storage = S3Storage()
    cdn = CloudFrontCDN()
    client = GatsbyClient()

    for comp in (
        Tablet("Census ACS"),
        Tablet("EJSCREEN"),
        Tablet("FEMA NRI"),
        Tablet("CDC PLACES"),
        Tablet("HUD"),
        Subnet("Island Areas Census"),
        LinuxGeneral("~20 ETL Sources"),
    ):
        raw_sources.node.add(comp)

    raw_sources.node >> etl.node
    etl.node >> scoring.node
    scoring.node >> tile_gen.node
    scoring.node >> storage.node
    tile_gen.node >> storage.node
    storage.node >> cdn.node
    cdn.node >> client.node
    client.node << Maplibre("MapLibre GL JS")


if __name__ == "__main__":
    main()