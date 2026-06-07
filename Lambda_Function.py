import boto3
from datetime import datetime, timezone, timedelta

s3 = boto3.client('s3')

BUCKET_NAME = 'YOUR_BUCKET_NAME'

def lambda_handler(event, context):

    cutoff_date = datetime.now(timezone.utc) - timedelta(days=180)

    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    if 'Contents' not in response:
        print("Bucket is empty")
        return

    for obj in response['Contents']:

        key = obj['Key']
        last_modified = obj['LastModified']

        if last_modified < cutoff_date:

            print(f"Archiving: {key}")

            copy_source = {
                'Bucket': BUCKET_NAME,
                'Key': key
            }

            s3.copy_object(
                Bucket=BUCKET_NAME,
                Key=key,
                CopySource=copy_source,
                StorageClass='GLACIER',
                MetadataDirective='COPY'
            )

            print(f"Moved {key} to Glacier")

    return {
        'statusCode': 200,
        'body': 'Archive process completed'
    }