from django.db import models

class Casa(models.Model):
    id = models.AutoField(primary_key=True) 
    ubicacion = models.CharField(max_length=100)  
    dormitorios = models.IntegerField()
    superficie = models.FloatField()
    cantidad = models.IntegerField()
    precio = models.IntegerField()

    def __str__(self) -> str:
        return f"{self.ubicacion} - {self.dormitorios} dormitorios - {self.precio} CLP"

    class Meta:
        db_table = 'info_casas'
