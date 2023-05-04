
**main.py**
```python
produtos = {'Caneta': 1.50, 'Caderno': 25.00, 'Mochila': 89.90, 'Livro': 55.00, 'Tablet': 350.00}

filtrados = {nome: preco for nome, preco in produtos.items() if 50 <= preco <= 200}

print('Produtos entre R$50 e R$200:')
for nome, preco in filtrados.items():
    print(f'{nome}: R${preco:.2f}')