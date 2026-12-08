"""Backfill: send the emergency-addition email for audit-trail events
that predate the notification feature.

Usage:
    python manage.py notify_emergency_additions            # all events
    python manage.py notify_emergency_additions --event-id 123

The email content is reconstructed from the immutable EMERGENCY_ADDITION
event notes ("Emergency addition by ROLE: authorized amount revised
1,000 -> 2,000 XAF. Comment: ..."), so the backfill matches exactly what
the live endpoint would have sent.
"""
import re

from django.core.management.base import BaseCommand

from cases.models import Event
from notifications.service import send_emergency_addition

NOTES_RE = re.compile(
    r"Emergency addition by (?P<role>\w+): authorized amount revised "
    r"(?P<prev>[\d,]+) -> (?P<new>[\d,]+) XAF\. Comment: (?P<comment>.*)",
    re.DOTALL,
)


class Command(BaseCommand):
    help = "Send emergency-addition emails for audit events that predate the notification feature."

    def add_arguments(self, parser):
        parser.add_argument("--event-id", type=int, default=None, help="Only notify this event id.")

    def handle(self, *args, **options):
        qs = Event.objects.filter(event_type=Event.Type.EMERGENCY_ADDITION).select_related("case", "actor")
        if options["event_id"]:
            qs = qs.filter(id=options["event_id"])

        sent = skipped = 0
        for ev in qs:
            m = NOTES_RE.search(ev.notes or "")
            if not m:
                self.stdout.write(self.style.WARNING(f"event {ev.id}: could not parse notes — skipped"))
                skipped += 1
                continue
            previous_amount = int(m.group("prev").replace(",", ""))
            comment = m.group("comment").strip()
            send_emergency_addition(
                case=ev.case,
                actor=ev.actor,
                previous_amount=previous_amount,
                comment=comment,
            )
            sent += 1
            self.stdout.write(f"event {ev.id}: notified teams for case {ev.case.uid}")

        self.stdout.write(self.style.SUCCESS(f"done: {sent} notified, {skipped} skipped"))
