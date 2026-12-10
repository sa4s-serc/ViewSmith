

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


main()