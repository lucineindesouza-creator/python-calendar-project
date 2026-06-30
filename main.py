# ============================================================
# Projeto: Calendário Anual em Python
# Autor: Lucinei Neris
#
# Descrição:
# Este programa utiliza o módulo 'calendar' da biblioteca padrão
# do Python para exibir todos os meses de um ano informado.
# ============================================================

# ------------------------------------------------------------
# Instalação da extensão 'watermark'
# (Necessário apenas em ambientes Jupyter Notebook ou Google Colab)
# ------------------------------------------------------------
# !pip install -q -U watermark

# ------------------------------------------------------------
# Importação das bibliotecas
# ------------------------------------------------------------
import calendar

# ------------------------------------------------------------
# Configuração da extensão Watermark
# (Somente para notebooks)
# ------------------------------------------------------------
# %reload_ext watermark

# %watermark -a "Lucinei Neris"

# ------------------------------------------------------------
# Função principal
# ------------------------------------------------------------
def months_of_year(year: int) -> None:
    """
    Exibe o calendário completo do ano informado.

    Args:
        year (int): Ano que será exibido.
    """

    print(f"\nCalendário para o ano: {year}\n")

    for month in range(1, 13):
        print(calendar.month(year, month))


# ------------------------------------------------------------
# Exemplo de uso
# ------------------------------------------------------------
chosen_year = 2026
months_of_year(chosen_year)

# ============================================================
# Melhorias futuras
# ============================================================
#
# - Permitir que o usuário informe o ano pelo teclado.
# - Validar a entrada do usuário.
# - Criar uma interface gráfica com Tkinter.
# - Exportar o calendário para PDF.
# - Exportar o calendário para HTML.
# - Exportar o calendário para arquivo TXT.
# - Permitir a escolha de um único mês.
# - Adicionar testes automatizados.
# - Modularizar o projeto em múltiplos arquivos.
#
# ============================================================