from django.db import models
from django.contrib.auth.models import User

class Carona(models.Model):
    motorista = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='ofertas',
        verbose_name="Motorista"
    )
    
    origem = models.CharField(max_length=100, verbose_name="Ponto de Partida")
    destino = models.CharField(max_length=100, verbose_name="Destino (Campus/Bairro)")
    data_saida = models.DateTimeField(verbose_name="Data e Hora da Saída")
    vagas_disponiveis = models.PositiveIntegerField(verbose_name="Quantidade de Vagas")
    valor_contribuicao = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0.00, 
        verbose_name="Valor da Contribuição (R$)"
    )
    
    class Meta:
        verbose_name = "Carona"
        verbose_name_plural = "Caronas"
        ordering = ['-data_saida']

    def __str__(self):
        return f"{self.origem} para {self.destino} - {self.data_saida.strftime('%d/%m %H:%M')}"