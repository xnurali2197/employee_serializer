class Employee(models.Model):
    name = models.CharField(max_length=100)
    salary = models.FloatField()
