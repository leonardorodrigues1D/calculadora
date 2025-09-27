# calculadora_gui.py

import tkinter as tk

# --- Classe Principal da Calculadora ---
# Usar uma classe é uma ótima forma de organizar tudo relacionado à nossa janela.
class Calculadora:
    def __init__(self, root):
        """Construtor da nossa classe. É aqui que a janela e os botões são criados."""
        
        # Configurações da janela principal
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("300x400") # Define o tamanho da janela (largura x altura)
        self.root.resizable(False, False) # Impede que o usuário mude o tamanho da janela
        self.root.configure(bg="#2E2E2E") # Cor de fundo escura

        # Variável que vai guardar a expressão matemática (ex: "12+8/2")
        self.expression = ""

        # --- O Display (Tela da Calculadora) ---
        # Usamos um widget 'Entry' para mostrar os números.
        # 'textvariable' faz com que o texto do Entry mude automaticamente quando a variável mudar.
        self.display_var = tk.StringVar()
        display = tk.Entry(
            self.root, 
            textvariable=self.display_var, 
            font=('Arial', 24, 'bold'),
            fg="white",            # Cor do texto
            bg="#3C3C3C",           # Cor do fundo do display
            justify='right',        # Alinha o texto à direita
            bd=0                    # Remove a borda
        )
        # 'pack' é um jeito de posicionar o widget. 'ipadx' e 'ipady' criam um preenchimento interno.
        display.pack(padx=10, pady=20, ipady=10, fill='x')

        # --- Frame para os Botões ---
        # Um Frame é um container para organizar outros widgets.
        button_frame = tk.Frame(self.root, bg="#2E2E2E")
        button_frame.pack()

        # --- Lista de botões a serem criados ---
        # Organizar em uma lista de listas facilita a criação da grade (grid).
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        # --- Criação dos Botões em um Loop ---
        for (text, row, col) in buttons:
            # Define uma ação diferente para cada tipo de botão
            if text == 'C':
                action = self.clear
            elif text == '=':
                action = self.calculate
            else:
                # Usamos 'lambda' para passar o texto do botão para a função 'press'
                action = lambda t=text: self.press(t)

            # Estilo do botão
            btn_color = "#5F5F5F" # Cinza escuro para números/operadores
            if text in ['/', '*', '-', '+', '=']:
                btn_color = "#FF9500" # Laranja para operadores
            if text == 'C':
                btn_color = "#D4D4D2" # Cinza claro para 'Clear'
            
            # Cria o botão
            button = tk.Button(
                button_frame, 
                text=text, 
                font=('Arial', 18),
                fg= "black" if text == 'C' else "white",
                bg=btn_color,
                bd=0, # Borda
                command=action,
                height=2, # Altura
                width=4  # Largura
            )
            # Posiciona o botão na grade (grid) dentro do frame
            button.grid(row=row, column=col, padx=5, pady=5)

    def press(self, key):
        """Chamada quando um número ou operador é pressionado."""
        self.expression += str(key)
        self.display_var.set(self.expression)

    def clear(self):
        """Limpa o display e a expressão."""
        self.expression = ""
        self.display_var.set("")

    def calculate(self):
        """Calcula a expressão final quando '=' é pressionado."""
        try:
            # A função 'eval' interpreta uma string como código Python.
            # É uma forma simples de calcular a expressão.
            # ATENÇÃO: 'eval' é poderosa, mas pode ser insegura em programas maiores
            # que lidam com entradas de fontes desconhecidas. Para nossa calculadora, é seguro.
            result = str(eval(self.expression))
            self.display_var.set(result)
            self.expression = result # O resultado vira o início da próxima conta
        except (SyntaxError, ZeroDivisionError):
            # Se a conta estiver errada (ex: "5++2") ou for uma divisão por zero, mostra "Erro".
            self.display_var.set("Erro")
            self.expression = ""

# --- Ponto de Entrada do Programa ---
if __name__ == "__main__":
    root = tk.Tk()           # Cria a janela principal
    app = Calculadora(root)  # Cria a nossa aplicação de calculadora dentro da janela
    root.mainloop()          # Inicia o loop de eventos da janela (fica esperando cliques e ações)