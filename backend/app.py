from flask import Flask, request, jsonify
import boto3

app = Flask(__name__)

s3 = boto3.client('s3')
rekognition = boto3.client('rekognition')
BUCKET = "cloud-demo-banashankari"  # change to your bucket name

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']

    # Upload file to S3 with content type
    s3.upload_fileobj(
        file,
        BUCKET,
        file.filename,
        ExtraArgs={"ContentType": file.content_type}
    )

    # Call Rekognition
    response = rekognition.detect_labels(
        Image={'S3Object': {'Bucket': BUCKET, 'Name': file.filename}},
        MaxLabels=5
    )

    labels = [label['Name'] for label in response['Labels']]
    return jsonify({"labels": labels})

@app.route('/')
def home():
    return "✅ Cloud Demo API running!"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
