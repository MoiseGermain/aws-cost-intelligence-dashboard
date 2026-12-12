
# IAM role assumed by AWS Glue
resource "aws_iam_role" "glue_crawler" {
  name = "AWSGlueServiceRole-cost-intelligence-crawler"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "glue.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })

  tags = local.common_tags
}

# Standard AWS Glue runtime permissions
resource "aws_iam_role_policy_attachment" "glue_service_role" {
  role = aws_iam_role.glue_crawler.name

  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
}

# Read-only access to the project's CUR dataset
resource "aws_iam_role_policy" "glue_crawler_s3" {
  name = "cost-intelligence-glue-crawler-s3-policy"
  role = aws_iam_role.glue_crawler.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid      = "GetCurBucketLocation"
        Effect   = "Allow"
        Action   = ["s3:GetBucketLocation"]
        Resource = "arn:aws:s3:::cost-intelligence-228710519853-4e39e256-cur-data"
      },
      {
        Sid      = "ListCurData"
        Effect   = "Allow"
        Action   = ["s3:ListBucket"]
        Resource = "arn:aws:s3:::cost-intelligence-228710519853-4e39e256-cur-data"
        Condition = {
          StringLike = {
            "s3:prefix" = [
              "customer_all",
              "customer_all/*"
            ]
          }
        }
      },
      {
        Sid      = "ReadCurObjects"
        Effect   = "Allow"
        Action   = ["s3:GetObject"]
        Resource = "arn:aws:s3:::cost-intelligence-228710519853-4e39e256-cur-data/customer_all/*"
      }
    ]
  })
}

# Glue crawler for the demonstration dataset
resource "aws_glue_crawler" "cost_intelligence" {
  name          = "Crawler-Demo"
  role          = aws_iam_role.glue_crawler.arn
  database_name = "customer_cur_data"

  s3_target {
    path = "s3://cost-intelligence-228710519853-4e39e256-cur-data/customer_all/"
  }

  schema_change_policy {
    update_behavior = "UPDATE_IN_DATABASE"
    delete_behavior = "LOG"
  }

  recrawl_policy {
    recrawl_behavior = "CRAWL_EVERYTHING"
  }

  tags = local.common_tags

  depends_on = [
    aws_iam_role_policy_attachment.glue_service_role,
    aws_iam_role_policy.glue_crawler_s3
  ]
}
