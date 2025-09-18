import customtkinter as ctk

#Codigo

print ("Insíra o nome de 5 frutas.")
vezes = 0
nomes = []
while vezes < 5:
    nome = input ("Digite: ")
    nomes.append (nome)
    vezes = vezes + 1

#Estrutura inicial do codigo
    
janela_principal = ctk.CTk ()
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")
janela_principal.title ("Frutas")
janela_principal.geometry ("300x320")
janela_principal.resizable (False, False)

label1 = ctk.CTkLabel (janela_principal, text = "Selecione uma das frutas abaixo :).")
label1.pack (pady = 8, padx = 5)

caixa = ctk.CTkComboBox (janela_principal, values = nomes)
caixa.pack (pady = 2, padx = 5)

janela_principal.mainloop () #Manter a janela aberta