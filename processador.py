import csv
import os

def processar_vendas(caminho_arquivo):
    """
    Lê o arquivo CSV de vendas, calcula métricas e agrupa dados por categoria.
    """
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
        return

    faturamento_total = 0.0
    total_itens_vendidos = 0
    vendas_por_categoria = {}

    try:
        with open(caminho_arquivo, mode='r', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            
            for linha in leitor:
                categoria = linha['categoria']
                valor = float(linha['valor'])
                quantidade = int(linha['quantidade'])
                
                subtotal = valor * quantidade
                faturamento_total += subtotal
                total_itens_vendidos += quantidade
                
                # Agrupando por categoria usando dicionários (Estrutura de Dados)
                if categoria in vendas_por_categoria:
                    vendas_por_categoria[categoria] += subtotal
                else:
                    vendas_por_categoria[categoria] = subtotal

        # Gerar relatório automatizado em arquivo TXT
        gerar_relatorio(faturamento_total, total_itens_vendidos, vendas_por_categoria)

    except Exception as e:
        print(f"Ocorreu um erro ao processar os dados: {e}")


def gerar_relatorio(total, quantidade, categorias):
    """
    Gera um arquivo de texto com os resultados consolidados.
    """
    nome_relatorio = "relatorio_resumo.txt"
    
    with open(nome_relatorio, mode='w', encoding='utf-8') as relatorio:
        relatorio.write("=======================================\n")
        relatorio.write("   RELATÓRIO AUTOMATIZADO DE VENDAS    \n")
        relatorio.write("=======================================\n\n")
        relatorio.write(f"Faturamento Total: R$ {total:.2f}\n")
        relatorio.write(f"Total de Itens Vendidos: {quantidade}\n\n")
        relatorio.write("--- Faturamento por Categoria ---\n")
        
        for cat, valor_cat in categorias.items():
            relatorio.write(f"- {cat}: R$ {valor_cat:.2f}\n")
            
        relatorio.write("\nRelatório gerado com sucesso via automação Python.")

    print(f"Sucesso! Relatório gerado em '{nome_relatorio}'.")


if __name__ == "__main__":
    processar_vendas("dados.csv")
