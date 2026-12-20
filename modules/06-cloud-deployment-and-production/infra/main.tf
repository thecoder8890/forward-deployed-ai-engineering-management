# Minimal AWS IaC blueprint for Meridian Dispute Assistant (optional; DO NOT provision paid resources)
terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "environment" {
  type    = string
  default = "pilot"
}

provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "policy_artifacts" {
  bucket = "meridian-fde-policy-artifacts-${var.environment}"
}

resource "aws_s3_bucket_versioning" "policy_artifacts" {
  bucket = aws_s3_bucket.policy_artifacts.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_cloudwatch_log_group" "assistant_logs" {
  name              = "/meridian/fde-dispute-assistant/${var.environment}"
  retention_in_days = 30
}

resource "aws_iam_role" "ecs_task_role" {
  name = "meridian-fde-assistant-task-${var.environment}"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "ecs-tasks.amazonaws.com" }
      Action    = "sts:AssumeRole"
    }]
  })
}
