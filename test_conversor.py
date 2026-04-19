# test_conversor.py
import unittest
from conversor import converter_moeda

class TestConversorMoedas(unittest.TestCase):

    def test_conversao_valida_usd_para_brl(self):
        # 100 USD * 5.0 BRL = 500.0 BRL
        self.assertEqual(converter_moeda(100, 'USD', 'BRL'), 500.0)

    def test_conversao_valida_brl_para_usd(self):
        # 500 BRL / 5.0 = 100.0 USD
        self.assertEqual(converter_moeda(500, 'BRL', 'USD'), 100.0)

    def test_arredondamento_duas_casas(self):
        # 100 BRL para EUR -> 100 / 5.0 = 20 USD. 20 * 0.9 = 18.0 EUR
        self.assertEqual(converter_moeda(100, 'BRL', 'EUR'), 18.0)

    def test_valor_negativo_gera_erro(self):
        # Cenário negativo: valor abaixo de zero
        with self.assertRaises(ValueError) as context:
            converter_moeda(-10, 'USD', 'BRL')
        self.assertTrue("O valor deve ser um número positivo" in str(context.exception))

    def test_moeda_invalida_gera_erro(self):
        # Cenário negativo: moeda fora do escopo (ex: JPY)
        with self.assertRaises(ValueError) as context:
            converter_moeda(100, 'USD', 'JPY')
        self.assertTrue("Moeda não suportada" in str(context.exception))

if __name__ == '__main__':
    unittest.main()