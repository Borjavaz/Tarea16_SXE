# -*- CODING: UTF-8 -*-

from odoo import models, fields, api
from datetime import date

class partner_chinese_stats(models.Model):
    _inherit = 'res.partner'

    #Fecha nacimiento
    f_nac = fields.Date(
        string='Fecha de Nacimiento'
    )

    #Edad del contacto
    edad = fields.Integer(
        string='Edad',
        compute='_calcular_edad',
        store=True,
        readonly=True
    )

    #Signo chino de cada contacto
    signo_chino = fields.Char(
        string='Signo Chino',
        compute='_calcular_chinada',
        store=True,
        readonly=True
    )

    #Codigo de Socio
    codigo_socio = fields.Char(
        string='Codigo de Socio'
    )

    #N_Fidelidad
    nivel_fidelidad = fields.Char(
        string='Nnivel de Fidelidad',
        compute='_calcular_nivel_fidelidad',
        store=True,
        readonly=True
    )
    #Edad
    @api.depends('f_nac')
    def _calcular_edad(self):
        for record in self:
            if record.f_nac:
                actual = date.today()
                record.edad = actual.year - record.f_nac.year - ((actual.month, actual.day) < (record.f_nac.month, record.f_nac.day))
            else:
                record.edad = 0

    # Calculo el signo chino
    @api.depends('f_nac')
    def _calcular_chinada(self):
        animales = ['Rata', 'Buey', 'Tigre', 'Conejo', 'Dragon', 'Serpiente',
                    'Caballo', 'Cabra', 'Mono', 'Gallo', 'Perro', 'Cerdo']

        for record in self:
            if record.f_nac:
                ano = record.f_nac.year
                indice = (ano - 1900) % 12
                record.signo_chino = animales[indice]
            else:
                record.signo_chino = "Sin Signo"

    # Calculo la fidelidad de cada cliente
    @api.depends('codigo_socio')
    def _calcular_nivel_fidelidad(self):
        for record in self:
            if not record.codigo_socio:
                record.nivel_fidelidad = "Estandar"

            elif record.codigo_socio.startswith(('G','g')):
                record.nivel_fidelidad = "Gold"

            else:
                record.nivel_fidelidad = "Premiun"
