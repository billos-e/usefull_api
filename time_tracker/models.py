from django.db import models

# Create your models here.

class Session(models.Model):

    session_id = models.BigAutoField(auto_created=True, primary_key=True)
    user = models.ForeignKey('api.User', on_delete=models.SET_NULL, null=True)
    task_name = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True)

    @property
    def total_duration(self, period="d"):

        delta = self.end_time - self.start_time

        if period == 'd':
            return delta.days
        
        elif period == 'm':
            return delta.days / 30  
        
        elif period == 'y':
            return delta.days / 365 
        else:
            raise ValueError("Invalid periode. Use 'd', 'm' or 'y'")
