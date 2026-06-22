'''
NOME: NICK
RA: 1139745

REALIZEI O TRABALHO SOZINHO
'''

import os
import time
import random
import platform



# NUMEROS PARA UTILIZAÇÃO DAS FASES 1 E 2:
numero_sorteado = random.randint (1,3)

numero1_sorteado_fase2 = random.randint (1,10)
numero2_sorteado_fase2 = random.randint (1,10)

resultado_potencia_fase2 = numero1_sorteado_fase2 ** numero2_sorteado_fase2
# NUMEROS PARA UTILIZAÇÃO DAS FASES 1 E 2



# FUNÇÕES PARA OTMIZAÇÃO DO CÓDIGO
def rosto_saw ():
    print ('''  
                                 -######################################################.  
                                 ########################################################.
                                -########################################################- 
                               .##########################################################+  
                              -############################################################   
                              #############################################################-  
                             ###############################################################          
                            ##########+++-++##################################+--++##########        
                            ######-     -------- -######################+ --------    .######        
                             ###+-     ----------  ###################+ ------------   .#####.        
                             #####-    ----------   -################   -----------   .######           
                            .####+-     ---------   -################   -----------   -######    
                            -#####+-     -------    #################    ---------   -#######     
                            ###++##+--            -###################-    -----  -+##########  
                           -#####----+##++---+############################+.---+######----#####     
                          +#########---#############################################---########   
                          #####----##+--+#########################################---####---####     
                         -#######+--###--########################################--+###---######           
                         ####--+###--+##--######################################--###---######### 
                         ######--##+--##+--####################################--+##---###-#####+    
                         ##-####--##--+##--####################################--###--+##-######-     
                         +###+###--##--##--####################################--###--###-######    
                          #######--##--##--####################################--###--##+-#####      
                           ####---##---#---####################################+-###--###+--##.   
                             #--###--##--+#####+########################+########-###---####-     
                                  ###--####----##############################+#####-+####  
                                    .#######---------+#####################----#######     
                                    #######-----------##########-----------########     
                                      -########-----------------------------########    
                                       ########+#+--------------------#############     
                                       ########+#######################-##########.    
                                        #######.#######################-#########          
                                        +######-#######################+#########     
                                         ######-#######################-#######  
                                         +#####-#######################-######.   
                                          #####-#######################-######   
                                            ###-#######################-## ''')

def processamento_resposta ():
    for i in range (1, 4):
        print (f"RESPOSTA EM PROCESSAMENTO{'.' * i}")
        time.sleep (1)
        limpar_tela ()

def piscar_tela ():
    time.sleep (0.05)
    limpar_tela ()
    time.sleep (0.05)

def erro_caractere ():
    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    print ("DIGITE NÚMEROS SOLDADO, NÚMEROSSS!!")
    time.sleep (3)
    limpar_tela ()

def limpar_tela ():
    if platform.system () == "Windows":
        os.system ("cls")
    else:
        os.system ("clear")

def espaço_invisivel ():
    print ()

def ascii_fase1 ():
    print ('''
███████╗ █████╗ ███████╗███████╗     ██╗
██╔════╝██╔══██╗██╔════╝██╔════╝    ███║
█████╗  ███████║███████╗█████╗      ╚██║
██╔══╝  ██╔══██║╚════██║██╔══╝       ██║
██║     ██║  ██║███████║███████╗     ██║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝     ╚═╝
             JOGO DO AZAR
''')
def ascii_fase2 ():
    print ('''
███████╗ █████╗ ███████╗███████╗    ██████╗ 
██╔════╝██╔══██╗██╔════╝██╔════╝    ╚════██╗
█████╗  ███████║███████╗█████╗       █████╔╝
██╔══╝  ██╔══██║╚════██║██╔══╝      ██╔═══╝ 
██║     ██║  ██║███████║███████╗    ███████╗
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚══════╝
           A POTÊNCIA MORTAL''')
def ascii_fase3 ():
    print ('''
███████╗ █████╗ ███████╗███████╗    ██████╗ 
██╔════╝██╔══██╗██╔════╝██╔════╝    ╚════██╗
█████╗  ███████║███████╗█████╗       █████╔╝
██╔══╝  ██╔══██║╚════██║██╔══╝       ╚═══██╗
██║     ██║  ██║███████║███████╗    ██████╔╝
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═════╝ 
        FORMULA DO DESESPERO
''')
def ascii_fase4 ():
    print ('''
███████╗ █████╗ ███████╗███████╗    ██╗  ██╗
██╔════╝██╔══██╗██╔════╝██╔════╝    ██║  ██║
█████╗  ███████║███████╗█████╗      ███████║
██╔══╝  ██╔══██║╚════██║██╔══╝      ╚════██║
██║     ██║  ██║███████║███████╗         ██║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝         ╚═╝
          JOGO DA MEMÓRIA
''')
def ascii_fase5 ():
    print ('''
███████╗ █████╗ ███████╗███████╗    ███████╗
██╔════╝██╔══██╗██╔════╝██╔════╝    ██╔════╝
█████╗  ███████║███████╗█████╗      ███████╗
██╔══╝  ██╔══██║╚════██║██╔══╝      ╚════██║
██║     ██║  ██║███████║███████╗    ███████║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚══════╝
            O ENIGMA FINAL
''')
# FUNÇÕES PARA OTIMIZAÇÃO DO CÓDIGO


# INICIO DO JOGO
def rosto_com_piscada ():
    rosto_saw ()

    piscar_tela ()

    rosto_saw ()

    piscar_tela ()

    rosto_saw ()

def boas_vindas ():
    print ('''
                     BEM VINDO AO JOGO!
                 AGORA TUDO DEPENDE DE VOCÊ
          VOCÊ TEM APENAS UMA CHANCE DE SAIR VIVO
               BOA SORTE, VOCÊ VAI PRECISAR
       
                          █               ██                                 
                   ██              ██                                 
      █████████    ██              ██                                 
    █████████████  ██     ██████                                      
 █████████████████ ██    ██████████      ███ █████    ████            
 ████████  ██████  █     ██████████     █████  ████  █████            
  ███████     █    ██   ███████████     █████ ██████ ███████          
   █████████       ██   ████████████     ████████████████████         
    ████████████   ██  █████████████     ████████████████             
     ████████████  ██  ██████████████ ██ ████████████████             
           ██████  ██ ███████  █████████  ███████ ███████        █    
      ██    █████████ ████████████████    ██████   ██████             
    ████████████████  █████████████████   ██████   ███████            
    ███████████████   ██████████████████  █████     ███████           
     ███████████ ██  ███████    █████████              ███            
                     ██████     ████████████████████████              
████████████████████████████                                          
          ██████                                                      
          ██████  █                                                   
          █████   █                                                   
                  █ ''')

# FASE 1
def fase_1_jogo_do_azar():
    ascii_fase1 ()

    time.sleep (2)

    while True:
        try:
            tentativa_usuario_fase1 = int (input ("UM NÚMERO DE 1 A 3 FOI SORTEADO, DIGITE O NÚMERO CORRETO E SEGUIRÁ VIVO PARA A PRÓXIMA FASE:  "))
            break
        except ValueError:

            erro_caractere ()

            ascii_fase1 ()

    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    time.sleep (1)

    if tentativa_usuario_fase1 != numero_sorteado:
        print ("QUE IRÔNICO, PERDEU NO PRIMEIRO DESAFIO.")
        time.sleep (3)
        quit ()
  
    else:
        print ("PRIMEIRA FASE CONCLUIDA, PREPARE-SE PARA O PRÓXIMO DESAFIO!")
        time.sleep (3)

    limpar_tela ()

# FASE 2
def fase_2_a_potencia_mortal ():
    ascii_fase2 ()

    time.sleep (2)

    print (f'''

FORAM SORTEADOS OS SEGUINTES NÚMEROS: 
       
PRIMEIRO NÚMERO = {numero1_sorteado_fase2}

SEGUNDO NÚMERO = {numero2_sorteado_fase2}
       ''')

    espaço_invisivel ()

    time.sleep (2)
    
    while True:
        try:
            tentativa_usuario_fase2 = int (input ("QUAL O RESULTADO DO PRIMEIRO NÚMERO NA POTÊNCIA DO SEGUNDO NÚMERO?: "))
            break
        except ValueError:

            erro_caractere ()

            ascii_fase2 ()
        
            time.sleep (2)

            print (f'''

FORAM SORTEADOS OS SEGUINTES NÚMEROS: 
       
PRIMEIRO NÚMERO = {numero1_sorteado_fase2}

SEGUNDO NÚMERO = {numero2_sorteado_fase2}
''')
        

    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    time.sleep (1)

    if tentativa_usuario_fase2 != resultado_potencia_fase2:
        print ("QUE PENA! O JOGO MAL TINHA COMEÇADO. RESPOSTA ERRADA.")
        time.sleep (3)
        quit()

    else:
        print ("SEGUNDO DESAFIO COMPLETO, PREPARE-SE PARA O PRÓXIMO...")
        time.sleep (3)

    limpar_tela ()
    time.sleep (1)

# MENSAGEM "AGUARDE" POR 5 SEGUNDOS NA TELA
def mensagem_aguarde ():
    print ('''
 █████╗  ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ ███████╗   
██╔══██╗██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗██╔════╝   
███████║██║  ███╗██║   ██║███████║██████╔╝██║  ██║█████╗     
██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║██╔══╝     
██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗██╗
╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝''')

    time.sleep (1.66)
    limpar_tela ()

    print ('''
 █████╗  ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ ███████╗      
██╔══██╗██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗██╔════╝      
███████║██║  ███╗██║   ██║███████║██████╔╝██║  ██║█████╗        
██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║██╔══╝        
██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗██╗██╗
╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝╚═╝
''')

    time.sleep (1.66)
    limpar_tela ()

    print ('''
 █████╗  ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ ███████╗         
██╔══██╗██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗██╔════╝         
███████║██║  ███╗██║   ██║███████║██████╔╝██║  ██║█████╗           
██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║██╔══╝           
██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗██╗██╗██╗
╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝╚═╝╚═╝
''')

    time.sleep (1.66)
    limpar_tela ()

    time.sleep (1)

# FASE 3
def fase_3_formula_do_desespero ():
    ascii_fase3 ()

    time.sleep (2)

    resultado_fase3 = (numero_sorteado + resultado_potencia_fase2) ** numero_sorteado - resultado_potencia_fase2

    while True:

        try:
            tentativa_usuario_fase3 = int (input ('''(RESPOSTA DA FASE 1 + RESPOSTA DA FASE 2) ** RESPOSTA DA FASE 1 - RESPOSTA DA FASE 2

QUAL A RESPOSTA DA FORMULA ACIMA? '''))
            break
        except ValueError:
        
            erro_caractere ()

            ascii_fase3 ()


    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    time.sleep (1)

    if tentativa_usuario_fase3 != resultado_fase3:
        print ("ATÉ QUE CHEGOU LONGE, MAS NADA ESPECIAL. BOA TENTATIVA, VOCÊ MORREU! ")
        time.sleep (3)
        quit()

    else:
        print ("TERCEIRO DESAFIO COMPLETO, SÓ FALTAM TODOS...")
        time.sleep (3)
                   
    limpar_tela ()

# FASE 4
def fase_4_jogo_da_memoria ():
    ascii_fase4 ()

    time.sleep (2)

    numero1_sorteado_fase4 = random.randint(0,9)
    numero2_sorteado_fase4 = random.randint(0,9)
    numero3_sorteado_fase4 = random.randint(0,9)
    numero4_sorteado_fase4 = random.randint(0,9)
    numero5_sorteado_fase4 = random.randint(0,9)

    numeros_sorteados_fase4 = ( numero1_sorteado_fase4, numero2_sorteado_fase4, numero3_sorteado_fase4, numero4_sorteado_fase4, numero5_sorteado_fase4 ) 


    print (numeros_sorteados_fase4)

    time.sleep (2)
    limpar_tela ()

    while True:
        try:

            tentativa_usuario_fase4_primeiro_numero = int (input ("DIGITE O PRIMEIRO NÚMERO: "))
            espaço_invisivel ()
            tentativa_usuario_fase4_segundo_numero = int (input ("DIGITE O SEGUNDO NÚMERO: "))
            espaço_invisivel ()
            tentativa_usuario_fase4_terceiro_numero = int (input ("DIGITE O TERCEIRO NÚMERO: "))
            espaço_invisivel ()
            tentativa_usuario_fase4_quarto_numero = int (input ("DIGITE O QUARTO NÚMERO: "))
            espaço_invisivel ()
            tentativa_usuario_fase4_quinto_numero = int (input ("DIGITE O QUINTO NÚMERO: "))

            break
        except ValueError:
        
            erro_caractere ()

            ascii_fase4 ()
        
    juncao_de_numeros_tentativa_usuario_fase4 = (tentativa_usuario_fase4_primeiro_numero, tentativa_usuario_fase4_segundo_numero, 
    tentativa_usuario_fase4_terceiro_numero, tentativa_usuario_fase4_quarto_numero, tentativa_usuario_fase4_quinto_numero)

    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    time.sleep (1)

    if juncao_de_numeros_tentativa_usuario_fase4 != numeros_sorteados_fase4:
        print ("POR POUCO, TENTE NOVAMENTE NA PRÓXIMA VIDA.")
        time.sleep (3)
        quit()
    
    else:
        print ("QUARTO DESAFIO CONCLUIDO, AGUARDE...")
        time.sleep (3)

    limpar_tela ()

# FASE 5
def fase_5_o_enigma_final ():
    ascii_fase5 ()

    time.sleep (2)

    while True:
        try:
            tentativa_usuario_fase5 = int (input ('''VOCÊ ENCONTROU UM  NANO COMPUTADOR QUE TRABALHA APENAS COM BITS.
O COMPUTADOR TEM EXATAMENTE 41.943.040 BITS DE MEMÓRIA. QUANTOS MEGABYTES ISSO REPRESENTA? '''))
            break
        except ValueError:
        
            erro_caractere ()

            ascii_fase5 ()


    espaço_invisivel ()


    time.sleep (1)
    limpar_tela ()
    time.sleep (1)

    processamento_resposta ()

    time.sleep (1)

    if tentativa_usuario_fase5 != 5:
        for i in range (0, 31):
            print (f'''
ERRO FATAL!
           
                   
PARA REALIZAR ESSE CALCULO, VOCÊ DEVE CONSIDERAR QUE 1 BYTE É IGUAL A 8 BITS, 1024 BYTES É IGUAL A 1 KB, 1024 KB É IGUAL A 1MB.
                   

SABENDO ISSO, PRIMEIRO DESCUBRA QUANTOS BYTES TEM EM 41.943.040 BITS DE MEMÓRIA ( 41.943.040 BITS / 8 BITS = 5.242.880 BYTES )

APÓS ISSO, CONVERTA OS 5.242.880 BYTES PARA KB ( 5.242.880 BYTES / 1024 KB = 5.120 KB )

POR ÚLTIMO, CONVERTA OS 5.120 KB PARA MB ( 5.120 KB / 1024 KB )
           
E ASSIM, VOCÊ TERÁ O RESULTADO CORRETO ( 5MB ) 

                   

COMPUTADOR FORMATADO EM {30 - i}''')
            time.sleep (1)
            limpar_tela ()
        time.sleep (1)
        quit()

    else:
        print ("VOCÊ SAIU VIVO DO DESAFIO, MAS LEMBRE=SE, ESTÁ APENAS COMEÇANDO. ATÉ A PRÓXIMA")
        time.sleep (5)
        quit ()



# INICIO DO JOGO

limpar_tela ()
os.system ("color a")
time.sleep (1)

rosto_com_piscada ()

time.sleep (2)
limpar_tela ()
time.sleep (1)

boas_vindas ()

time.sleep (5)
limpar_tela ()
os.system ("color 4")
time.sleep (3)

fase_1_jogo_do_azar ()

time.sleep (1)

fase_2_a_potencia_mortal ()

time.sleep (1)

mensagem_aguarde ()

time.sleep (1)

fase_3_formula_do_desespero ()

time.sleep (1)

fase_4_jogo_da_memoria ()

time.sleep (1)

fase_5_o_enigma_final ()