# Calculadora de eficiência energética

Aplicação web educativa feita com Python e Flask. Ela estima o consumo da casa a partir do tamanho do imóvel, da quantidade de lâmpadas e do número de aparelhos.

## Como executar

1. Instale o Python 3.
2. Crie um ambiente virtual:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Inicie a aplicação:

   ```powershell
   python main.py
   ```

5. Abra http://127.0.0.1:5000 no navegador.

## Estrutura

- `main.py`: rotas e cálculo.
- `templates/`: páginas HTML.
- `static/css/`: estilos.
- `static/img/`: imagens.

## Observação

Os coeficientes usados no cálculo são simplificados e servem apenas para demonstração. O resultado não substitui o consumo medido nem uma conta de energia.

Os dados enviados pelo formulário são gravados localmente em `instance/form.txt`. Essa pasta está no `.gitignore` para evitar publicar informações pessoais por engano.
