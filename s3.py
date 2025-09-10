import boto3

# Initialize S3 client
s3 = boto3.client('s3')

# Upload file
s3.upload_file(
    Filename="local_file.txt",    # file on your system
    Bucket="my-bucket-name",      # target S3 bucket
    Key="uploads/file.txt"        # S3 path (object key)
)

print("File uploaded successfully!")
