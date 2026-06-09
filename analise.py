import pandas as pd

# =============================================
# ETAPA 1 - IMPORTAÇÃO
# =============================================
df = pd.read_excel('barbearia_dados_brutos.xlsx')
print(f'Linhas importadas: {len(df)}')

# =============================================
# ETAPA 2 - TRATAMENTO
# =============================================

# Remover colunas que não têm utilidade analítica
df = df.drop(columns=['Cartão', 'Obs'])
print(f'Colunas após limpeza: {df.columns.tolist()}')

# Converter Data de texto para data de verdade
df['Data'] = pd.to_datetime(df['Data'], dayfirst=True)

# Converter Valor de texto para número
# (o replace troca a vírgula por ponto, que é o padrão do Python)
df['Valor'] = df['Valor'].astype(str).str.replace(',', '.').astype(float)

# Preencher células vazias
df['Cliente']      = df['Cliente'].fillna('Cliente Anônimo')
df['Profissional'] = df['Profissional'].fillna('Não informado')

# Verificar se ainda tem valores nulos
print('\n=== VALORES NULOS POR COLUNA ===')
print(df.isnull().sum())

# Verificar os tipos agora
print('\n=== TIPOS APÓS TRATAMENTO ===')
print(df.dtypes)

# Investigar linhas com Valor nulo
print('\n=== LINHAS COM VALOR NULO ===')
print(df[df['Valor'].isnull()][['Data', 'Valor', 'Cliente', 'Profissional']])

# Remover linhas sem valor (registros incompletos)
df = df.dropna(subset=['Valor'])
print(f'\nLinhas após remover nulos: {len(df)}')

# =============================================
# ETAPA 3 - ENRIQUECIMENTO
# Criar colunas novas a partir da Data
# =============================================
df['Ano']        = df['Data'].dt.year
df['Mes']        = df['Data'].dt.month
df['MesAno']     = df['Data'].dt.to_period('M').astype(str)
df['DiaSemana']  = df['Data'].dt.day_name()
df['Hora']       = df['Data'].dt.hour

print('\n=== AMOSTRA COM NOVAS COLUNAS ===')
print(df[['Data', 'Ano', 'Mes', 'MesAno', 'DiaSemana', 'Hora']].head(8))

# Traduzir dias da semana para português
traducao = {
    'Monday':    'Segunda',
    'Tuesday':   'Terça',
    'Wednesday': 'Quarta',
    'Thursday':  'Quinta',
    'Friday':    'Sexta',
    'Saturday':  'Sábado',
    'Sunday':    'Domingo'
}
# Por estas duas:
ordem_dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
df['DiaSemana'] = pd.Categorical(df['DiaSemana'].map(traducao), categories=ordem_dias, ordered=True)
df = df.sort_values('DiaSemana')
df['OrdemDia'] = df['DiaSemana'].cat.codes + 1
df['DiaSemana'] = df['DiaSemana'].astype(str)

# =============================================
# ETAPA 4 - EXPORTAR PARA EXCEL
# =============================================
df['MesAno'] = df['MesAno'].astype(str)
# Adicionar coluna de ordem dos dias
ordem_dias = {
    'Segunda': 1, 'Terça': 2, 'Quarta': 3,
    'Quinta': 4, 'Sexta': 5, 'Sábado': 6, 'Domingo': 7
}
df['OrdemDia'] = df['DiaSemana'].map(ordem_dias)
df.to_excel('barbearia_tratado.xlsx', index=False)
print('\nArquivo barbearia_tratado.xlsx salvo com sucesso!')
print(f'Total de registros: {len(df)}')
print(f'Colunas: {df.columns.tolist()}')