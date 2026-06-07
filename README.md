Assignment 9: Archive Old Files from S3 to Glacier Using AWS Lambda and Boto3.
Github Code:  https://github.com/srikar2011/Archive-S3-to-Glacier-Lambda.git
Instructions to Setup: 
Step 1: Create an S3 Bucket.
•	Open Amazon S3 
•	Click Create Bucket 
•	Give it a unique name, for example: 
o	archive-assignment-bucket
•	Upload several files.
 
Step 2 Create IAM Role for Lambda
•	Open AWS Identity and Access Management 
•	Create Role 
•	Trusted Entity: Lambda 
•	Attach Policy: 
AmazonS3FullAccess
•	Name: 
LambdaS3ArchiveRole
•	Create Role
 
Step 3: Create Lambda Function 
•	 Open AWS Lambda 
•	Click Create Function 
•	Author From Scratch 
•	Function Name: 
ArchiveOldS3Objects
•	Runtime: 
Python 3.x
•	Assign: 
LambdaS3ArchiveRole

 

Step 4: Lamba Code 
Code is uploaded to Git hub: https://github.com/srikar2011/Archive-S3-to-Glacier-Lambda.git

Step 5 :  Deploy and Test
•	Click:
Deploy
•	Then create a test event:
{}
•	Click:
Test

Files uploaded to S3.

 

 

Verify in S3
1.	Open the bucket. 
2.	Select an archived file. 
3.	Check Properties. 
You should see:
Storage Class: Glacier
