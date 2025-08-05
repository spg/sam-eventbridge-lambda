# EventBridge Lambda CRON Job

This project demonstrates how to create a CRON job using Amazon EventBridge that triggers a Python Lambda function every minute using AWS SAM (Serverless Application Model).

## Architecture

- **EventBridge Rule**: Configured with a rate expression to trigger every minute
- **Lambda Function**: Python function that gets invoked by the EventBridge rule
- **CloudWatch Logs**: Automatic logging of function execution

## Project Structure

```
eventbridge-lambda/
├── template.yaml          # SAM template defining AWS resources
├── samconfig.toml         # SAM CLI configuration
├── README.md             # This file
└── src/
    ├── app.py            # Lambda function code
    └── requirements.txt  # Python dependencies
```

## Prerequisites

- AWS CLI configured with appropriate credentials
- AWS SAM CLI installed
- Python 3.11 or later

## Deployment

1. **Build the application:**
   ```bash
   sam build
   ```

2. **Deploy the application:**
   ```bash
   sam deploy --guided
   ```
   
   Follow the prompts to configure your deployment. For the first deployment, use `--guided` to set up the configuration.

3. **For subsequent deployments:**
   ```bash
   sam deploy
   ```

## Testing

After deployment, your Lambda function will automatically execute every minute. You can monitor the execution in several ways:

### CloudWatch Logs
1. Go to AWS CloudWatch Console
2. Navigate to Log Groups
3. Find the log group for your Lambda function (usually `/aws/lambda/eventbridge-lambda-cron-CronLambdaFunction-XXXXX`)
4. View the logs to see the function execution

### AWS CLI
Monitor recent log events:
```bash
aws logs describe-log-groups --log-group-name-prefix "/aws/lambda/eventbridge-lambda-cron"
```

## Configuration

### Changing the Schedule
To modify the execution frequency, update the `ScheduleExpression` property in `template.yaml`:

```yaml
ScheduleExpression: "rate(1 minute)"  # Every minute
ScheduleExpression: "rate(5 minutes)" # Every 5 minutes
ScheduleExpression: "rate(1 hour)"    # Every hour
ScheduleExpression: "cron(0 9 * * ? *)" # Every day at 9:00 AM UTC
```

### CRON Expression Examples
- `rate(1 minute)` - Every minute
- `rate(5 minutes)` - Every 5 minutes
- `rate(1 hour)` - Every hour
- `cron(0 12 * * ? *)` - Every day at noon UTC
- `cron(0 9 ? * MON-FRI *)` - Every weekday at 9:00 AM UTC

## Customization

### Adding Business Logic
Modify the `perform_scheduled_task()` function in `src/app.py` to implement your specific requirements:

```python
def perform_scheduled_task():
    # Add your business logic here
    # Examples:
    # - Process files from S3
    # - Send notifications
    # - Clean up resources
    # - Generate reports
    # - Call external APIs
    
    return {"status": "completed"}
```

### Adding Dependencies
Add Python packages to `src/requirements.txt`:

```
boto3==1.34.0
requests==2.31.0
pandas==2.0.0
```

## Monitoring and Troubleshooting

### CloudWatch Metrics
The Lambda function automatically publishes metrics to CloudWatch:
- Invocations
- Duration
- Errors
- Throttles

### Logs
All function output is automatically sent to CloudWatch Logs. The function includes structured logging for easy monitoring.

### Common Issues
1. **Function not triggering**: Check EventBridge rule status in AWS Console
2. **Permission errors**: Ensure the Lambda execution role has necessary permissions
3. **Timeout errors**: Increase the timeout value in `template.yaml`

## Cleanup

To delete all resources created by this stack:

```bash
sam delete
```

## Cost Considerations

- **Lambda**: Charged per invocation and execution time
- **EventBridge**: Charged per rule evaluation
- **CloudWatch Logs**: Charged for log storage and data ingestion

For a function running every minute:
- ~43,200 invocations per month
- Minimal cost for simple operations (typically under $1/month)

## Security Best Practices

- The Lambda function runs with minimal IAM permissions
- Consider adding VPC configuration if accessing private resources
- Use AWS Secrets Manager for sensitive configuration
- Enable AWS X-Ray for distributed tracing if needed

## Further Reading

- [AWS SAM Documentation](https://docs.aws.amazon.com/serverless-application-model/)
- [EventBridge Schedule Expressions](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-rule-schedule.html)
- [Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)
