import boto3
import datetime

# AWS clients
ec2 = boto3.client('ec2')
cloudwatch = boto3.client('cloudwatch')
sns = boto3.client('sns')
s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

API_BASE_URL = "your-api-gateway-url"
SNS_TOPIC = "your-sns-topic-arn"
BUCKET_NAME = "your-s3-bucket-name"

SECRET_PASSWORD = "your-secure-password"

history_table = dynamodb.Table("ai-cost-history")

# ================= ENTRY =================

def lambda_handler(event, context):

    if event.get("queryStringParameters") is not None:
        return approval_mode(event)

    return analysis_mode()

# ================= APPROVAL MODE =================

def approval_mode(event):

    params = event.get("queryStringParameters") or {}

    action = params.get("action")
    resource = params.get("resource")
    password = params.get("password")

    if not password:
        return {
            "statusCode":200,
            "headers":{"Content-Type":"text/html"},
            "body":f"""
            <html>
            <body style="font-family:Arial;text-align:center;margin-top:100px;">
                <h2>🔐 Approval Required</h2>
                <form method="GET">
                    <input type="hidden" name="action" value="{action}">
                    <input type="hidden" name="resource" value="{resource}">
                    <input type="password" name="password" placeholder="Enter Password"/>
                    <br><br>
                    <button type="submit">Approve</button>
                </form>
            </body>
            </html>
            """
        }

    if password != SECRET_PASSWORD:
        return {"statusCode":403,"body":"❌ Wrong password"}

    try:

        if action == "stop_ec2":
            ec2.stop_instances(InstanceIds=[resource])

        elif action == "start_ec2":
            ec2.start_instances(InstanceIds=[resource])

        elif action == "terminate_ec2":
            ec2.terminate_instances(InstanceIds=[resource])

        elif action == "delete_volume":
            ec2.delete_volume(VolumeId=resource)

        elif action == "release_eip":
            ec2.release_address(AllocationId=resource)

        return {
            "statusCode":200,
            "headers":{"Content-Type":"text/html"},
            "body":"<h2>✅ Action executed successfully</h2>"
        }

    except Exception as e:
        return {"statusCode":500,"body":str(e)}

# ================= AI HELPERS =================

def predict_idle(cpu_history):
    if not cpu_history:
        return False
    return (sum(cpu_history)/len(cpu_history)) < 10

def get_last_week():
    last_week = (datetime.datetime.utcnow() - datetime.timedelta(days=7)).strftime("%Y-%m-%d")
    response = history_table.get_item(Key={"report_date":last_week})
    return response.get("Item")

# ================= ANALYSIS MODE =================

def analysis_mode():

    now = datetime.datetime.utcnow()
    idle_count = 0
    ebs_count = 0
    eip_count = 0

    report = "🚀 Autonomous FinOps AI Weekly Report\n\n"

    instances = ec2.describe_instances()

    for r in instances['Reservations']:
        for i in r['Instances']:

            instance_id = i['InstanceId']
            state = i['State']['Name']

            metrics = cloudwatch.get_metric_statistics(
                Namespace='AWS/EC2',
                MetricName='CPUUtilization',
                Dimensions=[{'Name':'InstanceId','Value':instance_id}],
                StartTime=now - datetime.timedelta(days=3),
                EndTime=now,
                Period=86400,
                Statistics=['Average']
            )

            cpu_history = [dp['Average'] for dp in metrics['Datapoints']]
            is_idle = predict_idle(cpu_history)

            # ================= Intelligent Lifecycle =================

            if state == "running" and is_idle:

                idle_count += 1
                stop_link = f"{API_BASE_URL}/approve?action=stop_ec2&resource={instance_id}"

                report += f"\nIdle Running EC2: {instance_id}\nStop:\n{stop_link}\n"

            elif state == "stopped":

                start_link = f"{API_BASE_URL}/approve?action=start_ec2&resource={instance_id}"
                terminate_link = f"{API_BASE_URL}/approve?action=terminate_ec2&resource={instance_id}"

                report += f"\nStopped EC2: {instance_id}\nStart:\n{start_link}\nTerminate:\n{terminate_link}\n"

    # ===== EBS =====
    volumes = ec2.describe_volumes()
    for v in volumes['Volumes']:
        if len(v['Attachments']) == 0:
            ebs_count += 1

    # ===== EIP =====
    addresses = ec2.describe_addresses()
    for a in addresses['Addresses']:
        if 'InstanceId' not in a:
            eip_count += 1

    # ===== SAVE HISTORY =====
    today = now.strftime("%Y-%m-%d")

    history_table.put_item(
        Item={
            "report_date":today,
            "idle_ec2":idle_count,
            "unattached_ebs":ebs_count,
            "unused_eip":eip_count
        }
    )

    previous = get_last_week()

    if previous:
        diff = previous["idle_ec2"] - idle_count
        if diff > 0:
            report += f"\nAI Insight: Idle EC2 reduced by {diff}\n"
        elif diff < 0:
            report += f"\nAI Insight: Idle EC2 increased by {abs(diff)}\n"

    key = f"ai-reports/report-{today}.txt"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=report
    )

    report += f"\nReport stored in S3:\ns3://{BUCKET_NAME}/{key}"

    sns.publish(
        TopicArn=SNS_TOPIC,
        Message=report,
        Subject=" Autonomous FinOps AI Weekly Report"
    )

    return {"status":"analysis completed"}