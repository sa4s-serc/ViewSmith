from diagrams.generic.blank import Blank
from diagrams.generic.device import Tablet
from diagrams.generic.network import Subnet
from diagrams.generic.os import LinuxGeneral
from diagrams.programming.framework import Django
from diagrams.gis.javascript import Maplibre
from diagrams.aws.storage import S3
from diagrams.aws.network import CloudFront


class RawDataSources:
    pass


class ETL:
    pass


class ScoringEngine:
    pass


class TileGenerator:
    pass


class S3Storage:
    pass


class CloudFrontCDN:
    pass


class GatsbyClient:
    pass


def main():
    raw_sources = RawDataSources("Raw Data Sources")
    raw_sources.add(ETL("ETL Pipeline"))
    raw_sources.add(Tablet("Census ACS"))
    raw_sources.add(Tablet("EJSCREEN"))
    raw_sources.add(Tablet("FEMA NRI"))
    raw_sources.add(Tablet("CDC PLACES"))
    raw_sources.add(Tablet("HUD"))
    raw_sources.add(Subnet("Island Areas Decennial Census"))
    raw_sources.add(LinuxGeneral("~20 ETL Sources"))

    etl = ETL("ETL Pipeline")
    scoring = ScoringEngine("Scoring Engine")
    tile_gen = TileGenerator("Tile Generator")
    storage = S3Storage("S3 Data Warehouse")

    raw_sources >> etl
    etl >> scoring
    scoring >> tile_gen
    scoring >> storage
    tile_gen >> storage
    storage >> CloudFrontCDN("CloudFront CDN")

    CloudFrontCDN("CloudFront CDN") >> GatsbyClient("Gatsby/React Client")
    GatsbyClient("Gatsby/React Client") << Maplibre("MapLibre GL JS")


if __name__ == "__main__":
    main()