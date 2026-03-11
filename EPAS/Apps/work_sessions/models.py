from django.db import models
from django.conf import settings
from datetime import timedelta

class WorkSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="work_sessions")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    total_duration = models.DurationField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def end_session(self, end_time):
        self.end_time = end_time
        self.total_duration = self.end_time - self.start_time
        self.save()
    
    def __str__(self):
        return f"{self.user.username} - {self.start_time}"
