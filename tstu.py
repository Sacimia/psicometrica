#Corrigir depois a criação de excel

#importações
import math
import json # criação de database em json ou javascript
import csv # criação de um novo Excel (database - desconfigurado)
from datetime import datetime
import matplotlib.pyplot as plt

def calcular_pressao_tetens(temperatura_c):
    """Equação"""
    return 6.1078 * (10** ((7.5 * temperatura_c)/(237.3 + temperatura_c)))

def calcular_umidade_relativa_psicometrica(t_bs, t_bu, pressao_mb):
    """Fórmula psicométrica de Ferrel ou Carrier"""
    A = 0.00066 * pressao_mb
    e_s_bu = calcular_pressao_saturacao_tetens(t_bu)
    fator_pressao = 1 + 0.00115 * t_bs #multiplicando pela temperatura do bulbo seco
    e_real = e_s_bu - A * fator_pressao * (t_bs-t_bu)
    e_s_bs = calcular_pressao_saturacao_tetens(t_bs)
    #umidade relativa
    ur = (e_real/e_s_bs) *100
    return max(0, min(100, ur))
# o return dele vai variar desde o 100 até a váriavel ur
