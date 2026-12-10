"""Infrastructure files: references belong to the block they are in; a CloudFormation logical id is the Type's parent."""
from viewsmith.indexing import config_facts as cf


def facts():
    return cf.Facts()


def test_output_block_reference_is_not_a_dependency():
    F = facts()
    cf.terraform('main.tf', 'resource "aws_lambda_function" "handler" {\n  role = "r"\n}\n'
                            'resource "aws_s3_bucket" "uploads" {\n  bucket = "x"\n}\n'
                            'output "lambda_arn" {\n  value = aws_lambda_function.handler.arn\n}\n', F)
    assert F.relations == []


def test_reference_inside_resource_still_counts():
    F = facts()
    cf.terraform('main.tf', 'resource "aws_s3_bucket" "uploads" {\n}\n'
                            'resource "aws_lambda_function" "handler" {\n  env = aws_s3_bucket.uploads.id\n}\n', F)
    assert len(F.relations) == 1


def test_cfn_dependson_is_not_the_logical_id():
    F = facts()
    cf.cfn('t.yaml', 'Resources:\n  OrdersTable:\n    DependsOn:\n      - Other\n    Type: AWS::DynamoDB::Table\n', F)
    assert [n for e in F.elements.values() for n in e['names']][:1] == ['OrdersTable']
