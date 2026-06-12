from odoo import  fields, models
class Task(models.Model):
      _name = 'task'

      name = fields.Char(required=True)
      state = fields.Selection([('done', 'Done'),('in_Progress','In Progress')],default='in Progress')
      assignment=fields.Char(required=True)
      active = fields.Boolean(default=True)