import boto3
from datetime import datetime, timezone, timedelta

ec2 = boto3.client('ec2')

VOLUMES = []
RETENTION_DAYS = 7

def lambda_handler(event, context):
    today = datetime.now(timezone.utc)
    
    for volume_id in VOLUMES:
        description = f"Daily Backup | Volume: {volume_id} | Date: {today.strftime('%Y-%m-%d')}"
        snapshot = ec2.create_snapshot(VolumeId=volume_id, Description=description)
        
        ec2.create_tags(
            Resources=[snapshot['SnapshotId']],
            Tags=[
                {'Key': 'Name', 'Value': f'DailyBackup-{volume_id}'},
                {'Key': 'Environment', 'Value': 'Production'},
                {'Key': 'BackupDate', 'Value': today.strftime('%Y-%m-%d')}
            ]
        )
        print(f"Snapshot created: {snapshot['SnapshotId']} for volume {volume_id}")

      # Delete old snapshots beyond retention
        snapshots = ec2.describe_snapshots(
            Filters=[{'Name': 'volume-id', 'Values':[volume_id]}]
        )['Snapshots']
        
        snapshots = sorted(snapshots, key=lambda x: x['StartTime'], reverse=True)
        for old_snap in snapshots[RETENTION_DAYS:]:
            ec2.delete_snapshot(SnapshotId=old_snap['SnapshotId'])
            print(f"Deleted old snapshot: {old_snap['SnapshotId']}")
