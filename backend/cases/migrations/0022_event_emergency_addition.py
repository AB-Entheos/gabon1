from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("cases", "0021_case_restore_metadata"),
    ]

    operations = [
        migrations.AlterField(
            model_name="event",
            name="event_type",
            field=models.CharField(
                choices=[
                    ("CREATED", "Created"),
                    ("SUBMITTED", "Submitted"),
                    ("VERIFIED", "Verified"),
                    ("ADVANCED", "Advanced"),
                    ("DEFERRED", "Deferred"),
                    ("REJECTED", "Rejected"),
                    ("AMOUNT_PROPOSED", "Amount proposed"),
                    ("AMOUNT_AUTHORIZED", "Amount authorized"),
                    ("EMERGENCY_ADDITION", "Emergency addition (authorized amount revised)"),
                    ("APPROVED", "Approved"),
                    ("DISBURSEMENT_RECORDED", "Disbursement recorded"),
                    ("DISBURSEMENT_UPDATED", "Disbursement updated"),
                    ("DISBURSEMENT_DELETED", "Disbursement deleted"),
                    ("PROOF_UPLOADED", "Proof of payment uploaded"),
                    ("FILE_DELETED", "File deleted"),
                    ("FILE_SOFT_DELETED", "File soft-deleted (retained for audit)"),
                    ("FILE_SUPERSEDED", "File replaced (old version retained for history)"),
                    ("CLOSED", "Closed"),
                    ("CASE_DELETED", "Case deleted"),
                    ("CASE_RESTORED", "Case restored"),
                    ("COMMENT", "Comment"),
                ],
                max_length=32,
            ),
        ),
    ]
