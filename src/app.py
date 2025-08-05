import json
import logging
from datetime import datetime

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Lambda function handler that gets triggered by EventBridge CRON rule every minute
    
    Args:
        event: EventBridge event data
        context: Lambda runtime context
    
    Returns:
        dict: Response with status code and message
    """
    
    # Log the current time
    current_time = datetime.now().isoformat()
    logger.info(f"CRON job executed at: {current_time}")
    
    # Log the event details
    logger.info(f"Event received: {json.dumps(event, indent=2)}")
    
    # Log context information
    logger.info(f"Function name: {context.function_name}")
    logger.info(f"Function version: {context.function_version}")
    logger.info(f"Request ID: {context.aws_request_id}")
    logger.info(f"Remaining time: {context.get_remaining_time_in_millis()}ms")
    
    # Perform your scheduled task here
    # This is where you would add your business logic
    result = perform_scheduled_task()
    
    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'CRON job executed successfully',
            'timestamp': current_time,
            'result': result
        })
    }

def perform_scheduled_task():
    """
    Example function that represents the actual work to be done
    Replace this with your actual business logic
    
    Returns:
        dict: Result of the scheduled task
    """
    
    logger.info("Performing scheduled task...")
    
    # Example: Process some data, send notifications, cleanup resources, etc.
    task_result = {
        'task': 'example_task',
        'status': 'completed',
        'processed_items': 42,
        'execution_time_ms': 150
    }
    
    logger.info(f"Task completed: {task_result}")
    
    return task_result
