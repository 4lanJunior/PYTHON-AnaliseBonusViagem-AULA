# Lógica:
# 1. Acessar os arquivos do Excel/BaseDeDados
# Para cada arquivo:
# 2. Verificar se algum valor na coluna Vendas daquele arquivo é maior que 55.000
# 3. Se for maior do que 55.000 --> Enviar um SMS com o Nome, Mês e as Vendas do vendedor

import pandas as pd

from twilio.rest import Client

account_sid = "ACab8f22d4b7a41b83fe8462b4171fa622"
auth_token  = "9980e1e1a273047f5b7c91c3ce31366f"

client = Client(account_sid, auth_token)

#1

lista_meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho']

for mes in lista_meses:
    tabela_vendas = pd.read_excel(f'{mes}.xlsx')

#2

    if (tabela_vendas['Vendas'] > 55000).any():
        vendedor = tabela_vendas.loc[tabela_vendas['Vendas'] > 55000, 'Vendedor'].values[0]
        vendas = tabela_vendas.loc[tabela_vendas['Vendas'] > 55000, 'Vendas'].values[0]
        print(f'No mes {mes} alguem bateu a meta. Vendedor: {vendedor}, Vendas: {vendas}')
        message = client.messages.create(
            to="+5512991345979",
            from_="+15088767132",
            body=f'No mes {mes} alguem bateu a meta. Vendedor: {vendedor}, Vendas: {vendas}')
        print(message.sid)

#3

#from twilio.rest import Client

# Your Account SID and Auth Token from console.twilio.com
#account_sid = "ACab8f22d4b7a41b83fe8462b4171fa622"
#auth_token  = "9980e1e1a273047f5b7c91c3ce31366f"

#client = Client(account_sid, auth_token)

#   message = client.messages.create(
#            to="+5512991345979",
#            from_="+15088767132",
#            body=f'No mes {mes} alguem bateu a meta. Vendedor: {vendedor}, Vendas: {vendas}')
#        print(message.sid)