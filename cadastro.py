from PySimpleGUI import PySimpleGUI as sg; #type: ignore

# Layout
# Janela
# Eventos que ocorrem na janela

sg.theme('Dark')
layout = [[sg.Text("Usuário:"), sg.Input(key='usuario')],
          [sg.Text("Senha:"), sg.Input(key='senha', password_char='*')],
          [sg.Checkbox("Lembrar-me", key='lembrar')],
          [sg.Button("Entrar")]]

janela = sg.Window("Tela de Login", layout)

while True:
    eventos, valores = janela.read()
    if eventos == sg.WINDOW_CLOSED:
        break
    if eventos == "Entrar":
        if valores['usuario'] == "admin" and valores['senha'] == "1234":
            sg.popup("Login bem-sucedido!")
        else:
            sg.popup("Usuário ou senha incorretos!");