from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class Score(models.Model):
    _name = 'library.score'
    _description = 'Library Score'

    code = fields.Char(string='Mã phiếu điểm', required=True)
    mathematics = fields.Float(string='Môn toán')
    literature = fields.Float(string='Môn văn')
    english = fields.Float(string='Môn tiếng Anh')
    display_result = fields.Char(
        string='Display Result',
        compute='_compute_average_score',
        #inverse='_inverse_average_score',
        store=False
    )

    _sql_constraints = [
        (
            'unique_score_code',
            'UNIQUE(code)',
            'Mã phiếu điểm không được trùng.'
        ),
        (
            'check_mathematics_range',
            'CHECK(mathematics >= 0 AND mathematics <= 10)',
            'Điểm Toán phải nằm trong khoảng từ 0 đến 10.'
        ),
        (
            'check_literature_range',
            'CHECK(literature >= 0 AND literature <= 10)',
            'Điểm Văn phải nằm trong khoảng từ 0 đến 10.'
        ),
        (
            'check_english_range',
            'CHECK(english >= 0 AND english <= 10)',
            'Điểm Tiếng Anh phải nằm trong khoảng từ 0 đến 10.'
        ),
    ]


    @api.constrains('mathematics', 'literature', 'english')
    def _check_score_range(self):
        for record in self:
            if record.mathematics is not None and (record.mathematics < 0 or record.mathematics > 10):
                raise ValueError('Điểm toán phải từ 0 đến 10')
            if record.literature is not None and (record.literature < 0 or record.literature > 10):
                raise ValueError('Điểm văn phải từ 0 đến 10')
            if record.english is not None and (record.english < 0 or record.english > 10):
                raise ValueError('Điểm tiếng Anh phải từ 0 đến 10')
            
    @api.depends('mathematics', 'literature', 'english')
    def _compute_average_score(self):
        for record in self:
            _logger.info("recordxxxxxxxxxxxxxxxxxxxxxxxxxxxx: %s", record.id)
            _logger.info("recordyyyId: %s", record.mathematics)

            total_score = 0
            count = 0
            if record.mathematics:
                total_score += record.mathematics
                count += 1
            if record.literature:
                total_score += record.literature
                count += 1
            if record.english:
                total_score += record.english
                count += 1
            record.display_result = str(round(total_score / count, 2)) if count > 0 else '0'

    # def _inverse_average_score(self):
    #     for record in self:
    #         # === DEBUG ===
    #         _logger.info("========== DEBUG INVERSE ==========")
    #         _logger.info("record: %s", record)
    #         _logger.info("record.id: %s", record.id)
    #         _logger.info("display_result: %s", record.display_result)
    #         _logger.info("mathematics BEFORE: %s", record.mathematics)
    #         _logger.info("====================================")
            
    #         # Parse display_result (string) thành float và gán cho 3 môn
    #         try:
    #             avg = float(record.display_result) if record.display_result else 0
    #             record.mathematics = avg
    #             record.literature = avg
    #             record.english = avg
    #         except ValueError:
    #             pass  # Nếu không parse được thì bỏ qua

    #         _logger.info("mathematics AFTER inverse: %s", record.mathematics)
    #         _logger.info("literature AFTER inverse: %s", record.literature)
    #         _logger.info("english AFTER inverse: %s", record.english)

    @api.onchange('mathematics')
    def onchange_display_result(self):
        if self.mathematics is not None and self.mathematics > 10:
            self.display_result = 'Điểm toán không hợp lệ'