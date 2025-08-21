#! /usr/bin/env python
import time
#import rospy
import subprocess

from flask import Flask, render_template, request, url_for
import threading

#from std_msgs.msg import Float64
#from std_msgs.msg import StringP
#from std_msgs.msg import Bool

######################################
################ ROS #################
######################################
#threading.Thread(target=lambda: rospy.init_node('mainMenuHTML', disable_signals=True)).start()
######################################
############# PUBLISHERS #############
######################################
##pubEmotions = rospy.Publisher('/emotions', String, queue_size = 10)
##pubSpeaker = rospy.Publisher('/speaker', String, queue_size = 10)
###pubSpeakerAction = rospy.Publisher('/speakerAction', String, queue_size = 15)
##pubMovements = rospy.Publisher('/movements', String, queue_size = 5)
##pubCastorSystem = rospy.Publisher('/castor_system', String, queue_size = 5)
######################################
############# MAIN MENU ##############
######################################
app = Flask(__name__)
@app.route("/")
def mainMenu():
	templateData = {
		'title' : 'Main Menu',
	}
	return render_template('mainMenu.html', **templateData)

@app.route("/<action>")
def actionMainMenu(action):
	template = "mainMenu.html"
	if action == "greet":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("hola")
	
	elif action =="grupal":
		print(action)
		return render_template("grupal/grupal.html")

	elif action =="stop":
		print(action)
		##pubSpeakerAction.publish("stop")

        
	elif action =="pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action =="play":
		print(action)
		##pubSpeakerAction.publish("play")


	
	elif action =="largo_plazo":
		print(action)
		return render_template("largo_plazo/largo_plazo.html")
#####L1_FA
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_n1_af")
	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion2_n1_af")
	elif action == "traer":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Traelo")
	elif action == "songBattle":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_batalla_del_calentamiento")
	
	#NOMBRES
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2a":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")
####
	if action == "cow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_vaca")
	elif action == "horse":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_caballo")
	elif action == "table":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_mesa")
	elif action == "chair":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_silla")

#Saludar por nombre

	elif action == "bye":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("chao_amigo")

	elif action == "bye2":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("chao_amiga")
	
	elif action == "final":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("eso_es_todo_por_hoy")
	
	elif action == "thanks":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("gracias_por_jugar_conmigo")

	elif action == "likeplay":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_gusto_jugar_contigo")


	elif action == "byeNP":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Nos_vemos_pronto")
		
	elif action == "happyday":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Ten_un_lindo_dia")

	elif action == "lets_go":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_jugar")

	elif action == "AC":
		print(action)
		template = "largo_plazo/mainActivities.html"

	elif action == "hifiveinstruction":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("choca_los_cinco")
		
	elif action == "highfive":
		print(action)
		#pubEmotions.publish("talk")
		#pubMovements.publish("highfive")
		
	elif action == "bajar_brazo":
		print(action)
		#pubMovements.publish("neutral")
	elif action == "individual":
		print(action)
		template = "individual/individual_Menu.html"
	
	elif action == "kinesiologia":
		print(action)
		template = "kine/kine_Menu.html"
##KineMENU
	elif action == "hola_c":
		print(action)
		#pubSpeaker.publish("sounds_kine/hola_c")
	elif action == "chao_c":
		print(action)
		#pubSpeaker.publish("sounds_kine/chao_c")
	elif action == "cansada":
		print(action)
		#pubSpeaker.publish("sounds_kine/cansada")
	elif action == "facil":
		print(action)
		#pubSpeaker.publish("sounds_kine/facil")
	elif action == "dificil":
		print(action)
		#pubSpeaker.publish("sounds_kine/dificil")  
	elif action == "ejercicio_c":
		print(action)
		#pubSpeaker.publish("sounds_kine/ejercicio_c")
	elif action == "vamos":
		print(action)
		#pubSpeaker.publish("sounds_kine/vamos")  
	elif action == "intenta":
		print(action)
		#pubSpeaker.publish("sounds_kine/intenta")  
	elif action == "gj5":
		print(action)
		#pubSpeaker.publish("sounds_kine/hiciste")     
	elif action == "excelente":
		print(action)
		#pubSpeaker.publish("sounds_kine/excelente")     
	elif action == "colchoneta":
		print(action)
		#pubSpeaker.publish("sounds_kine/colchoneta")  
	elif action == "rollo":
		print(action)
		#pubSpeaker.publish("sounds_kine/rollo")  
	elif action == "pelota":
		print(action)
		#pubSpeaker.publish("sounds_kine/pelota") 
	elif action == "torre_cubos":
		print(action)
		#pubSpeaker.publish("sounds_kine/torre_cubos") 
	elif action == "b_amarillo":
		print(action)
		#pubSpeaker.publish("sounds_kine/b_amarillo") 
	elif action == "b_rojo":
		print(action)
		#pubSpeaker.publish("sounds_kine/b_rojo") 
	elif action == "b_verde":
		print(action)
		#pubSpeaker.publish("sounds_kine/b_verde") 
	elif action == "b_azul":
		print(action)
		#pubSpeaker.publish("sounds_kine/b_azul") 
	elif action == "t_amarillo":
		print(action)
		#pubSpeaker.publish("sounds_kine/t_amarillo") 
	elif action == "t_rojo":
		print(action)
		#pubSpeaker.publish("sounds_kine/t_rojo") 
	elif action == "t_verde":
		print(action)
		#pubSpeaker.publish("sounds_kine/t_verde") 
	elif action == "t_azul":
		print(action)
		#pubSpeaker.publish("sounds_kine/t_azul")
	elif action == "circuito_motor":
		print(action)
		#pubSpeaker.publish("sounds_kine/circuito_motor")
	elif action == "presta_atencion":
		print(action)
		#pubSpeaker.publish("sounds_kine/presta_atencion")
	elif action == "cangrejo_2":
		print(action)
		#pubSpeaker.publish("sounds_kine/cangrejo")
	elif action == "puente":
		print(action)
		#pubSpeaker.publish("sounds_kine/puente")
	elif action == "cajon":
		print(action)
		#pubSpeaker.publish("sounds_kine/cajon")   
	elif action == "abdominales":
		print(action)
		#pubSpeaker.publish("sounds_kine/abdominales") 
	elif action == "bicicleta":
		print(action)
		#pubSpeaker.publish("sounds_kine/bicicleta") 
	elif action == "pies":
		print(action)
		#pubSpeaker.publish("sounds_kine/pies") 
	elif action == "parar":
		print(action)
		#pubSpeaker.publish("sounds_kine/parar") 
	elif action == "caminar":
		print(action)
		#pubSpeaker.publish("sounds_kine/caminar")

#FONO 1

######## FONO MENU ###################
	elif action =="fonoaudiologia":
		print(action)
		return render_template("Fono1/fono_menu.html")
	elif action =="TO2":
		print(action)
		return render_template("TO2/teo_menu.html")
	elif action == "hola_i":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Hola_Italo")
	elif action == "chao_i":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Chao_Italo")
	elif action == "terminamos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Terminamos")
	elif action == "zapatillas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Las_Zapatillas")
	elif action == "vamos_sala":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Volvamos_a_la_sala")
	elif action == "italo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Italo")			
	elif action == "buscar_pelotas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Vamos_a_buscar")
	elif action == "pelota_r":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pelota_roja")		
	elif action == "pelota_v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pelota_verde")	
	elif action == "pelota_a":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pelota_amarilla")
	elif action == "pelota_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pelota_morada")
	elif action == "pelota_az":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pelota_azul")
	elif action == "jugar_burbujas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Quieres_burbujas")
	elif action == "mas_burbujas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Quieres_mas_burbujas")
	elif action == "camila_mas_burbujas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_fono/Pidele_a_Camila")							

#####TEO 2 MENU########

	elif action == "hola_seb":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Hola_Sebastian")
	elif action == "chao_seb":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Chao_Sebastian")
	elif action == "sebastian":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Sebastian")		
	elif action == "atencion_selena":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Presta_atencion")
	elif action == "no_distraer":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/No_te_distraigas")
	elif action == "mirar":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Mirame")
	elif action == "intentar_otra":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Intentalo_de_nuevo")
	elif action == "busca_objeto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_el_objeto")
	elif action == "busca_pinguino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_el_pinguino")
	elif action == "busca_zapato":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_el_zapato")
	elif action == "busca_bicicleta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_la_bicicleta")
	elif action == "busca_cisne":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_el_cisne")
	elif action == "busca_casa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_la_casa")
	elif action == "busca_iglu":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_teo/Busca_el_iglu")

#### TO 1
	elif action == "TO1":
		print(action)
		template = "TO1/TO1_Menu.html"
	elif action == "Fono2":
		print(action)
		template = "Fono2/Fono2_Menu.html"

#### Experiencia
	elif action == "EX":
		print(action)
		template = "experiencia.html"
        
#Ingreso
	elif action == "hola_dylan":
		print(action)
		#pubSpeaker.publish("sounds_TO1/hola_dylan")
	elif action == "chao_dylan":
		print(action)
		#pubSpeaker.publish("sounds_TO1/chao_dylan")
	elif action == "dylan":
		print(action)
		#pubSpeaker.publish("sounds_TO1/dylan")
	elif action == "antes_zapatillas":
		print(action)
		#pubSpeaker.publish("sounds_TO1/antes_zapatillas")
	elif action == "sacate_zapatillas":
		print(action)
		#pubSpeaker.publish("sounds_TO1/sacate_zapatillas")
	elif action == "instrucciones":
		print(action)
		#pubSpeaker.publish("sounds_TO1/instrucciones")
        
    #Actividad    
        
	elif action == "lanzar_pelotas":
		print(action)
		#pubSpeaker.publish("sounds_TO1/lanzar_pelotas")
	elif action == "atento_instrucciones":
		print(action)
		#pubSpeaker.publish("sounds_TO1/atento_instrucciones")
	elif action == "pelota_color":
		print(action)
		#pubSpeaker.publish("sounds_TO1/pelota_color")
	elif action == "lanzar_canasta":
		print(action)
		#pubSpeaker.publish("sounds_TO1/lanzar_canasta")
	elif action == "pelota_verde":
		print(action)
		#pubSpeaker.publish("sounds_TO1/pelotas_verde")
	elif action == "pelota_morado":
		print(action)
		#pubSpeaker.publish("sounds_TO1/pelotas_morado")
	elif action == "pelota_amarillo":
		print(action)
		#pubSpeaker.publish("sounds_TO1/pelotas_amarillo")
	elif action == "pelota_rojo":
		print(action)
		#pubSpeaker.publish("sounds_TO1/pelotas_rojo")
	elif action == "123_lanzamos":
		print(action)
		#pubSpeaker.publish("sounds_TO1/123_lanzamos")
	elif action == "eso_es_todo":
		print(action)
		#pubSpeaker.publish("sounds_TO1/eso_es_todo")
	elif action == "acabo_tiempo":
		print(action)
		#pubSpeaker.publish("sounds_TO1/acabo_tiempo")
	elif action == "zapatillas":
		print(action)
		#pubSpeaker.publish("sounds_TO1/zapatillas")
	elif action == "me_gusto_jugar":
		print(action)
		#pubSpeaker.publish("sounds_TO1/me_gusto_jugar")
	elif action == "hasta_proxima":
		print(action)
		#pubSpeaker.publish("sounds_TO1/hasta_proxima")
        
        
        
        
        
        
        
###FONO2
        
        
        
    #Ingreso
    
	elif action == "hola_luis":
		print(action)
		#pubSpeaker.publish("sounds_fono2/hola_luis")
	elif action == "chao_luis":
		print(action)
		#pubSpeaker.publish("sounds_fono2/chao_luis")
	elif action == "luis":
		print(action)
		#pubSpeaker.publish("sounds_fono2/luis")
	elif action == "escucha_atento":
		print(action)
		#pubSpeaker.publish("sounds_fono2/escucha_atento")
	elif action == "aire_nariz_boca":
		print(action)
		#pubSpeaker.publish("sounds_fono2/aire_nariz_boca")
	elif action == "ejercicios_lengua":
		print(action)
		#pubSpeaker.publish("sounds_fono2/ejercicios_lengua")
        
    #Actividad    
        
	elif action == "paladar":
		print(action)
		#pubSpeaker.publish("sounds_fono2/paladar")
	elif action == "vocales":
		print(action)
		#pubSpeaker.publish("sounds_fono2/vocales")
	elif action == "a":
		print(action)
		#pubSpeaker.publish("sounds_fono2/a")
	elif action == "e":
		print(action)
		#pubSpeaker.publish("sounds_fono2/e")
	elif action == "i":
		print(action)
		#pubSpeaker.publish("sounds_fono2/i")
	elif action == "o":
		print(action)
		#pubSpeaker.publish("sounds_fono2/o")
	elif action == "u":
		print(action)
		#pubSpeaker.publish("sounds_fono2/u")
	elif action == "las_vocales_son":
		print(action)
		#pubSpeaker.publish("sounds_fono2/las_vocales_son")
	elif action == "atencion":
		print(action)
		#pubSpeaker.publish("sounds_fono2/atencion")
	elif action == "busca_letra_D":
		print(action)
		#pubSpeaker.publish("sounds_fono2/busca_letra_D")
	elif action == "silabas_vocales":
		print(action)
		#pubSpeaker.publish("sounds_fono2/silabas_vocales")
	elif action == "imagen_da":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_da")
	elif action == "imagen_de":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_de")
	elif action == "imagen_di":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_di")
	elif action == "imagen_do":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_do")
	elif action == "imagen_du":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_du")
	elif action == "busca_letra_T":
		print(action)
		#pubSpeaker.publish("sounds_fono2/busca_letra_T")
	elif action == "imagen_ta":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_ta")
	elif action == "imagen_te":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_te")
	elif action == "imagen_ti":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_ti")
	elif action == "imagen_to":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_to")
	elif action == "imagen_tu":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_tu")
        
	elif action == "busca_letra_L":
		print(action)
		#pubSpeaker.publish("sounds_fono2/busca_letra_L")
	elif action == "imagen_la":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_la")
	elif action == "imagen_le":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_le")
	elif action == "imagen_li":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_li")
	elif action == "imagen_lo":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_lo")
	elif action == "imagen_lu":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_lu")
        
	elif action == "busca_letra_B":
		print(action)
		#pubSpeaker.publish("sounds_fono2/busca_letra_B")
	elif action == "imagen_ba":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_ba")
	elif action == "imagen_be":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_be")
	elif action == "imagen_bi":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_bi")
	elif action == "imagen_bo":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_bo")
	elif action == "imagen_bu":
		print(action)
		#pubSpeaker.publish("sounds_fono2/imagen_bu")




## SALUDOS MENU INDIVIDUAL
	elif action == "hola_cedrick":
		print(action)
		#print(f"Frase: {'Hola_Cedrick'}")  
		#pubSpeaker.publish("sounds_individual/hola_cedrick")
	elif action == "hola_santy":
		print(action)
		#print(f"Frase: {'Hola_Santy'}")  
		#pubSpeaker.publish("sounds_individual/hola_santy")
	elif action == "hola_emily":
		print(action)
		#print(f"Frase: {'Hola_Emily'}")  
		#pubSpeaker.publish("sounds_individual/hola_emily")
	elif action == "hola_leon":
		print(action)
		#print(f"Frase: {'Hola_Leon'}")  
		#pubSpeaker.publish("sounds_individual/hola_leon")
	elif action == "hola_matheo":
		print(action)
		#print(f"Frase: {'Hola_Matheo'}")  
		#pubSpeaker.publish("sounds_individual/hola_matheo")
	elif action == "hola_dylan":
		print(action)
		#print(f"Frase: {'Hola_Dylan'}")  
		#pubSpeaker.publish("sounds_individual/hola_dylan")
	elif action == "chao_cedrick":
		print(action)
		#print(f"Frase: {'Chao_Cedrick'}")  
		#pubSpeaker.publish("sounds_individual/chao_cedrick")
	elif action == "chao_santy":
		print(action)
		#print(f"Frase: {'Chao_Santy'}")  
		#pubSpeaker.publish("sounds_individual/chao_santy")
	elif action == "chao_emily":
		print(action)
		#print(f"Frase: {'Chao_Emily'}")  
		#pubSpeaker.publish("sounds_individual/chao_emily")
	elif action == "chao_leon":
		print(action)
		#print(f"Frase: {'Chao_Leon'}")  
		#pubSpeaker.publish("sounds_individual/chao_leon")
	elif action == "chao_matheo":
		print(action)
		#print(f"Frase: {'Chao_Matheo'}")  
		#pubSpeaker.publish("sounds_individual/chao_matheo")
	elif action == "chao_dylan":
		print(action)
		#print(f"Frase: {'Chao_Dylan'}")  
		#pubSpeaker.publish("sounds_individual/chao_dylan")


## Conversation MENU INDIVIDUAL
	elif action == "howRU":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_estas")
	elif action == "dad":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_papa")
	elif action == "mom":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_mama")
	elif action == "como_te_llamas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_te_llamas")
	elif action == "recuerdas_nombre":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("recuerdas_nombre")
	elif action == "dotoday":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("que_has_hecho")
	elif action == "breakfast":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("que_desayunaste")
	elif action == "como_mellamo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_me_llamo")
	elif action == "color":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Que_color_te_gusta")
	elif action == "animalFav":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal") 
	elif action == "cancionFav":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_cancion_fav") 
	elif action == "edad":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cuantos_anos_tienes")
	elif action == "imGood":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yo_muy_bien")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_nombre")
	elif action == "liketoplay":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("gusta_jugar")
	elif action == "fav_meal":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fav_comida")
	elif action == "cookies":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("galletas_regalo")
	elif action == "cookiesFav":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_galleta_fav")
	elif action == "cookiesFavCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_probar_oreo")
	elif action == "who":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("quien")
	elif action == "cumple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cumple")
	elif action == "te_espero_jueves":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("te_espero_el_jueves")

	elif action == "entrev_saludo":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saludo y Presentacion")
	elif action == "entrev_saludoEspecial":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saludo Especial")
	elif action == "entrev_pais":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pais Origen")
	elif action == "entrev_universidad":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Universidad Origen")
	elif action == "entrev_funcion":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Funcion")
	elif action == "entrev_trabajo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Trabajo Actual")
	elif action == "entrev_despedida":
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Despedida")







	elif action == "yourwelcome":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("de_nada")
	elif action == "age":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("10_anos")
	elif action == "ilove":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("te_quiero")
	elif action == "Metoo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yo_tambien")
	elif action == "Likewise":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_mio_tambien")
	elif action == "Likewise2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_mia_tambien")
	elif action == "lo_tendre_en_cuenta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("lo_tendre_en_cuenta")
	elif action == "ColorGreen":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_color_favorito")
	elif action == "MianimalFav":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_animal_favorito")
	elif action == "MigalletaFav":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mi_galleta_favorita_oreo")
	elif action == "DogSound":
		time.sleep(0.5)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_perro_hace")
	elif action == "Cookiesgift":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("galletas_regalo2")
	elif action == "Hearthat":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action == "Favthings":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Me_gusta_jugar_contigo")
	elif action == "si":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action == "no":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action == "thanks":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action == "deli":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("delicioso")
	elif action == "deli2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("rta_son_deliciosas")
	elif action == "aloneplay":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("solo_sin_jugar")
	elif action == "likeit":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("te_gusta")
	elif action == "pawsong":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("tengo_cancion_paw_patrol")
	elif action == "sonicsong":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("tengo_cancion_sonic")
	elif action == "dulce":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Dulce")
	elif action == "nose":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_papa")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_te_escucho")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action == "gj10":
		print(action)
		#pubEmotions.publish("angry")
		#pubSpeaker.publish("eso_no_se_hace")
	elif action == "gj11":
		print(action)
		#pubEmotions.publish("angry")
		#pubSpeaker.publish("no_hagas_eso")
	elif action == "gj12":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("tu_puedes")
#LA BATALLA DEL CALENTAMIENTO
	elif action == "explain_indicaciones_sargento":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Seguir_indicaciones_sargento")
	elif action == "indication2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dame_la_mano")
	elif action == "indication3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("salta")
	elif action == "indication4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_mi_cabeza")
	elif action == "indication5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_mis_pies")
	elif action == "indication6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_el_carro")
	elif action == "indication7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_la_oveja")
	elif action == "indication8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_la_vaca")
	elif action == "indication14a":
		print(action)
		#pubMovements.publish("talk_")
		#pubSpeaker.publish("choca_los_cinco")
	elif action == "indication13a":
		print(action)
		#pubMovements.publish("neutral")


	elif action == "indication9":
		print(action)
		#pubMovements.publish("highfive")
	elif action == "indication10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Aplaude_2")
	elif action == "indication11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Una_vuelta")
	elif action == "indication12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tocar_botones")
	elif action == "indication13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("agachar")
	elif action == "indication14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_asombro")
	elif action == "indication15":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_enojo")
	elif action == "indication16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_felicidad")
	elif action == "indication17":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_miedo")
	elif action == "indication18":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_tristeza")
	elif action == "indication19":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_boca")
	elif action == "indication20":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_codos")
	elif action == "indication21":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_cola")
	elif action == "indication22":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_nariz")
	elif action == "indication23":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_pies")
	elif action == "indication24":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avion_izquierda")
	elif action == "indication25":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mano_derecha")
	elif action == "indication26":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mano_izquierda")
	elif action == "indication27":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("manzana_derecha")
	elif action == "indication28":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nariz_derecha")
	elif action == "indication29":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nariz_izquierda")
	elif action == "indication30":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pie_derecho_robot")
	elif action == "indication31":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pie_izquierdo_robot")
	elif action == "indication33":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("vaca_izquierda")

	elif action == "indication34":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_rojo")
	elif action == "indication35":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_verde")
	elif action == "indication36":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_amarillo")
	elif action == "indication37":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_blanco")
	elif action == "indication38":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_rosado")
	elif action == "indication39":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_carapapa")
	elif action == "indication40":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_gatobotas")
	elif action == "indication41":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_auto")
	elif action == "indication42":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_caballo")
	elif action == "indication43":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_elefante")
	elif action == "indication44":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_tres_lapices")
	elif action == "indication45":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_dos_objetos_redondos")
	elif action == "indication46":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_un_objeto_rectangular")
	elif action == "indication47":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_rojo")
	elif action == "indication48":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("corre_puerta_vuelve")
	elif action == "indication49":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("aplaude_cinco")
	elif action == "indication50":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("choca_cinco_Priscilla")
	elif action == "indication51":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("da_dos_vueltas")
	elif action == "indication52":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("salta_en_un_pie")
	elif action == "indication53":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("saca_la_lengua")
	elif action == "indication54":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("di_tu_nombre_lengua_afuera")

##### CANCIONES DEL NIVEL 2
	elif action == "round1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cabeza_hombros_rodillas_pies")
	elif action == "round2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("partes_del_cuerpo")
	elif action == "round3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si_estas_feliz_y_lo_sabes")
	elif action == "round4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Chuchuwa")
	elif action == "round5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Brinca_y_para")
	elif action == "round6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baile_animales")
	elif action == "round7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mueve_cuerpo_corto")
	elif action == "round8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baile_gorila")
	elif action == "round9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Soy_una_taza")
	elif action == "round10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Josefina_la_gallina")
	elif action == "round11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saco_la_manita")
	elif action == "round12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_osito_esta_enojado")
	elif action == "round13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_baile_del_sapito")
	elif action == "round14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Congelao_Cachureos")


	elif action == "vocales":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vocales")
	elif action == "los_colores":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_colores_voy_a_decir")
	elif action == "medios_transporte":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_medios_de_transporte")
	elif action == "un_elefante":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Un_elefante")
	
	elif action == "a_mi_burro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("A_mi_burro")
	elif action == "la_vaca_lola":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("La_vaca_Lola")
	elif action == "dias_semana":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Dias_semana")
	elif action == "colores_2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Colores_2")
	elif action == "numeros":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Numeros")
	elif action == "sammy_hel":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sammy_heladero")
	elif action == "figuras_geo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Figuras_Geometricas_Perro_Chocolo")
	elif action == "hipopotamo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_Hipopotamo")
	elif action == "pin_pon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pin_Pon")
	elif action == "el_auto_papa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_auto_de_papa")
	elif action == "colores":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Colores") 
	elif action == "sentimientos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sentimientos")	

	elif action == "song1":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_pop")
	elif action == "happy_birthday_song":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("cumpleanos_feliz")
	elif action == "song2":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_electronica")
	elif action == "song3":
		print(action)
		#pubMovements.publish("dance2")
		#pubSpeaker.publish("pista_mapale")
	elif action == "song4":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("pista_de_salsa")
	elif action == "song5":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("pista_de_merengue")
	elif action == "song6":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_Reggaeton_1")
	elif action == "song7":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_llanera")
	elif action == "song8":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_aerobicos")
	elif action == "song9":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Cancion_paw_patrol")
	elif action == "song10":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Cancion_sonic")
	elif action == "song11":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_cumbia_monstruo_laguna")
	elif action == "song12":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_bate_con_la_cucharita")
	elif action == "song13":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_Cumbia")
	elif action == "song14":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("El_baile_de_Chocolo")
	elif action == "song15":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Medios_de_transporte_Joy")
	elif action == "song16":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_echa_pa_alla")
	elif action == "song17":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Soy_una_taza")

	elif action == "marcha_clementina":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_marcha_de_mi_tia_clementina")
	elif action == "el_sonido_de_los_animales":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_sonido_de_los_animales")
	elif action == "los_pollitos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Los_pollitos")
	elif action == "Pollito_pio":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pollito_pio")
	elif action == "Las_ruedas_del_autobus":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Las_ruedas_del_autobus")
	elif action == "La_risa_de_las_vocales":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("La_risa_de_las_vocales")
	elif action == "Mi_cuerpo_hace_musica":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_cuerpo_hace_musica")
	elif action == "Viaja_por_el_mundo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Viaja_por_el_mundo")

### NOMBRES
	elif action == "Cedrick":
		print(action)
		#pubSpeaker.publish("sounds_individual/Cedrick")
	elif action == "Santy":
		print(action)
		#pubSpeaker.publish("sounds_individual/Santy")	
	elif action == "Emily":
		print(action)
		#pubSpeaker.publish("sounds_individual/Emily")
	elif action == "Leon_n":
		print(action)
		#pubSpeaker.publish("sounds_individual/Leon_n")
	elif action == "Matheo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Matheo")
	elif action == "Dylan":
		print(action)
		#pubSpeaker.publish("sounds_individual/Dylan")

#### ANIMALES DE GRANJA 
	elif action == "gallo":
		print(action)
		#print(f"Frase: {'El gallo'}")  
		#pubSpeaker.publish("sounds_individual/gallo") 
	elif action == "vaca":
		print(action)
		#print(f"Frase: {'La vaca'}")  
		#pubSpeaker.publish("sounds_individual/vaca") 
	elif action == "pato":
		print(action)
		#print(f"Frase: {'El pato'}")  
		#pubSpeaker.publish("sounds_individual/pato") 
	elif action == "cabra":
		print(action)
		#print(f"Frase: {'La cabra'}")  
		#pubSpeaker.publish("sounds_individual/cabra")
	elif action == "toro":
		print(action)
		#print(f"Frase: {'El toro'}")  
		#pubSpeaker.publish("sounds_individual/toro")
	elif action == "burro":
		print(action)
		#print(f"Frase: {'El burro'}")  
		#pubSpeaker.publish("sounds_individual/burro")
	elif action == "gato":
		print(action)
		#print(f"Frase: {'El gato'}")  
		#pubSpeaker.publish("sounds_individual/gato")
	elif action == "ternero":
		print(action)
		#print(f"Frase: {'El ternero'}")  
		#pubSpeaker.publish("sounds_individual/ternero")
	elif action == "oveja":
		print(action)
		#print(f"Frase: {'La oveja'}")  
		#pubSpeaker.publish("sounds_individual/oveja")
	elif action == "perro":
		print(action)
		#print(f"Frase: {'El perro'}")  
		#pubSpeaker.publish("sounds_individual/perro")
	elif action == "caballo":
		print(action)
		#print(f"Frase: {'El caballo'}")  
		#pubSpeaker.publish("sounds_individual/caballo")
	elif action == "conejo":
		print(action)
		#print(f"Frase: {'El conejo'}")  
		#pubSpeaker.publish("sounds_individual/conejo")
	elif action == "pollo":
		print(action)
		#print(f"Frase: {'El pollo'}")  
		#pubSpeaker.publish("sounds_individual/pollo")
	elif action == "chancho":
		print(action)
		#print(f"Frase: {'El chancho'}")  
		#pubSpeaker.publish("sounds_individual/chancho")

	elif action == "jugar_conburro":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_burro")	
	elif action == "jugar_concaballo":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_caballo")		
	elif action == "jugar_conchancho":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_chancho")	
	elif action == "jugar_conconejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_conejo")	
	elif action == "jugar_congallo":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_gallo")	
	elif action == "jugar_congato":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_gato")	
	elif action == "jugar_conpato":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_pato")	
	elif action == "jugar_conperro":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_perro")	
	elif action == "jugar_conpollito":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_pollito")	
	elif action == "jugar_conternero":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_ternero")	
	elif action == "jugar_contoro":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_toro")	
	elif action == "jugar_concabra":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_cabra")	
	elif action == "jugar_conoveja":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_oveja")	
	elif action == "jugar_convaca":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_vaca")	

	elif action == "busca_burro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_burro")
	elif action == "busca_caballo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_caballo")
	elif action == "busca_chancho":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_chancho")
	elif action == "busca_conejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_conejo")
	elif action == "busca_gallo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_gallo")
	elif action == "busca_gato":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_gato")
	elif action == "busca_pato":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_pato")
	elif action == "busca_perro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_perro")
	elif action == "busca_pollito":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_pollito")
	elif action == "busca_ternero":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_ternero")
	elif action == "busca_toro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_toro")
	elif action == "busca_cabra":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_cabra")
	elif action == "busca_oveja":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_oveja")
	elif action == "busca_vaca":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_vaca")



	elif action == "encuentra_burro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_burro")
	elif action == "encuentra_caballo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_caballo")
	elif action == "encuentra_chancho":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_chancho")
	elif action == "encuentra_conejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_conejo")
	elif action == "encuentra_gallo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_gallo")
	elif action == "encuentra_gato":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_gato")
	elif action == "encuentra_pato":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_pato")
	elif action == "encuentra_perro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_perro")
	elif action == "encuentra_pollito":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_pollito")
	elif action == "encuentra_ternero":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_ternero")
	elif action == "encuentra_toro":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_toro")
	elif action == "encuentra_cabra":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_cabra")
	elif action == "encuentra_oveja":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_oveja")
	elif action == "encuentra_vaca":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_vaca")

### ANIMALES DEL MAR
	elif action == "delfin":
		print(action)
		#print(f"Frase: {'El delfin'}")  
		#pubSpeaker.publish("sounds_individual/delfin")
	elif action == "foca":
		print(action)
		#print(f"Frase: {'La foca'}")  
		#pubSpeaker.publish("sounds_individual/foca")
	elif action == "lobo_marino":
		print(action)
		#print(f"Frase: {'El lobo marino'}")  
		#pubSpeaker.publish("sounds_individual/lobo_marino")
	elif action == "ballena":
		print(action)
		#print(f"Frase: {'La ballena'}")  
		#pubSpeaker.publish("sounds_individual/ballena")
	elif action == "tiburon":
		print(action)
		#print(f"Frase: {'El tiburon'}")  
		#pubSpeaker.publish("sounds_individual/tiburon")
	elif action == "pez_espada":
		print(action)
		#print(f"Frase: {'El pez espada'}")  
		#pubSpeaker.publish("sounds_individual/pez_espada")
	elif action == "estrella_mar":
		print(action)
		#print(f"Frase: {'La estrella de mar'}")  
		#pubSpeaker.publish("sounds_individual/estrella_mar")
	elif action == "langosta":
		print(action)
		#print(f"Frase: {'La langosta'}")  
		#pubSpeaker.publish("sounds_individual/langosta")
	elif action == "cangrejo":
		print(action)
		#print(f"Frase: {'El cangrejo'}")  
		#pubSpeaker.publish("sounds_individual/cangrejo")
	elif action == "pulpo":
		print(action)
		#print(f"Frase: {'El pulpo'}")  
		#pubSpeaker.publish("sounds_individual/pulpo")

	elif action == "jugar_condelfin":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_delfin")	
	elif action == "jugar_confoca":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_foca")		
	elif action == "jugar_conlobo_marino":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_lobo_marino")	
	elif action == "jugar_conballena":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_ballena")	
	elif action == "jugar_contiburon":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_tiburon")	
	elif action == "jugar_conpez_espada":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_pez_espada")	
	elif action == "jugar_conestrella_mar":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_estrella_mar")	
	elif action == "jugar_conlangosta":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_la_langosta")	
	elif action == "jugar_concangrejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_cangrejo")	
	elif action == "jugar_conpulpo":
		print(action)
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_el_pulpo")	


	elif action == "busca_delfin":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_delfin")
	elif action == "busca_foca":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_foca")
	elif action == "busca_chancho":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_chancho")
	elif action == "busca_lobo_marino":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_lobo_marino")
	elif action == "busca_ballena":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_ballena")
	elif action == "busca_tiburon":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_tiburon")
	elif action == "busca_pez_espada":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_pez_espada")
	elif action == "busca_estrella_mar":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_estrella_mar")
	elif action == "busca_langosta":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_la_langosta")
	elif action == "busca_cangrejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_cangrejo")
	elif action == "busca_pulpo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Busca_el_pulpo")


	elif action == "encuentra_delfin":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_delfin")
	elif action == "encuentra_foca":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_foca")
	elif action == "encuentra_chancho":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_chancho")
	elif action == "encuentra_lobo_marino":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_lobo_marino")
	elif action == "encuentra_ballena":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_ballena")
	elif action == "encuentra_tiburon":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_tiburon")
	elif action == "encuentra_pez_espada":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_pez_espada")
	elif action == "encuentra_estrella_mar":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_estrella_mar")
	elif action == "encuentra_langosta":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_la_langosta")
	elif action == "encuentra_cangrejo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_cangrejo")
	elif action == "encuentra_pulpo":
		print(action)
		#pubSpeaker.publish("sounds_individual/Encuentra_el_pulpo")

	elif action == "pantalon":
		print(action)
		#print(f"Frase: {'El pantalon'}")  
		#pubSpeaker.publish("sounds_individual/pantalon")     
	elif action == "calzon":
		print(action)
		#print(f"Frase: {'El calzon'}")  
		#pubSpeaker.publish("sounds_individual/calzon")     
	elif action == "calcetines":
		print(action)
		#print(f"Frase: {'Los calcetines'}")  
		#pubSpeaker.publish("sounds_individual/calcetines")  
	elif action == "polera":
		print(action)
		#print(f"Frase: {'La Polera'}")  
		#pubSpeaker.publish("sounds_individual/polera")  
	elif action == "poleron":
		print(action)
		#print(f"Frase: {'El poleron'}")  
		#pubSpeaker.publish("sounds_individual/poleron") 
	elif action == "vestido":
		print(action)
		#print(f"Frase: {'El vestido'}")  
		#pubSpeaker.publish("sounds_individual/vestido") 
	elif action == "falda":
		print(action)
		#print(f"Frase: {'La falda'}")  
		#pubSpeaker.publish("sounds_individual/falda") 
	elif action == "a_rojo":
		print(action)
		#print(f"Frase: {'El auto rojo'}")  
		#pubSpeaker.publish("sounds_individual/a_rojo") 
	elif action == "a_verde":
		print(action)
		#print(f"Frase: {'El auto verde'}")  
		#pubSpeaker.publish("sounds_individual/a_verde") 
	elif action == "a_azul":
		print(action)
		#print(f"Frase: {'El auto azul'}")  
		#pubSpeaker.publish("sounds_individual/a_azul") 
	elif action == "a_amarillo":
		print(action)
		#print(f"Frase: {'El auto amarillo'}")  
		#pubSpeaker.publish("sounds_individual/a_amarillo") 
	elif action == "helado":
		print(action)
		#print(f"Frase: {'El helado'}")  
		#pubSpeaker.publish("sounds_individual/helado") 
	elif action == "donas":
		print(action)
		#print(f"Frase: {'Las Donas'}")  
		#pubSpeaker.publish("sounds_individual/donas") 
	elif action == "paletas":
		print(action)
		#print(f"Frase: {'Las paletas'}")  
		#pubSpeaker.publish("sounds_individual/paletas")
	elif action == "dulces":
		print(action)
		#print(f"Frase: {'Los dulces'}")  
		#pubSpeaker.publish("sounds_individual/dulces")
	elif action == "argolla_verde":
		print(action)
		#print(f"Frase: {'La argolla verde'}")  
		#pubSpeaker.publish("sounds_individual/argolla_verde")
	elif action == "argolla_amarillo":
		print(action)
		#print(f"Frase: {'La argolla amarilla'}")  
		#pubSpeaker.publish("sounds_individual/argolla_amarillo")
	elif action == "argolla_rosada":
		print(action)
		#print(f"Frase: {'La argolla rosada'}")  
		#pubSpeaker.publish("sounds_individual/argolla_rosada")
	elif action == "argolla_azul":
		print(action)
		#print(f"Frase: {'La argolla azul'}")  
		#pubSpeaker.publish("sounds_individual/argolla_azul")   
	elif action == "pato_amarillo":
		print(action)
		#print(f"Frase: {'El patito amarillo'}")  
		#pubSpeaker.publish("sounds_individual/pato_amarillo") 
	elif action == "pato_rosado":
		print(action)
		#print(f"Frase: {'El patito rosado'}")  
		#pubSpeaker.publish("sounds_individual/pato_rosado") 
	elif action == "pato_verde":
		print(action)
		#print(f"Frase: {'El patito verde'}")  
		#pubSpeaker.publish("sounds_individual/pato_verde") 
	elif action == "pato_naranja":
		print(action)
		#print(f"Frase: {'El patito naranja'}")  
		#pubSpeaker.publish("sounds_individual/pato_naranja") 
	elif action == "pato_morado":
		print(action)
		#print(f"Frase: {'El patito morado'}")  
		#pubSpeaker.publish("sounds_individual/pato_morado") 
	elif action == "leopardo":
		print(action)
		#print(f"Frase: {'El leopardo'}")  
		#pubSpeaker.publish("sounds_individual/leopardo")
	elif action == "canguro":
		print(action)
		#print(f"Frase: {'El canguro'}")  
		#pubSpeaker.publish("sounds_individual/canguro")
	elif action == "elefante":
		print(action)
		#print(f"Frase: {'El elefante'}")  
		#pubSpeaker.publish("sounds_individual/elefante")
	elif action == "jirafa":
		print(action)
		#print(f"Frase: {'La jirafa'}")  
		#pubSpeaker.publish("sounds_individual/jirafa")
	elif action == "oso_polar":
		print(action)
		#print(f"Frase: {'El oso polar'}")  
		#pubSpeaker.publish("sounds_individual/oso_polar")
	elif action == "tigre":
		print(action)
		#print(f"Frase: {'El tigre'}")  
		#pubSpeaker.publish("sounds_individual/tigre")
	elif action == "leon":
		print(action)
		#print(f"Frase: {'El leon'}")  
		#pubSpeaker.publish("sounds_individual/leon")
	elif action == "rinoceronte":
		print(action)
		#print(f"Frase: {'El rinoceronte'}")  
		#pubSpeaker.publish("sounds_individual/rinoceronte")
	elif action == "camello":
		print(action)
		#print(f"Frase: {'El camello'}")  
		#pubSpeaker.publish("sounds_individual/camello")
	elif action == "alce":
		print(action)
		#print(f"Frase: {'El alce'}")  
		#pubSpeaker.publish("sounds_individual/alce")
	elif action == "ciervo":
		print(action)
		#print(f"Frase: {'El ciervo'}")  
		#pubSpeaker.publish("sounds_individual/ciervo")
	elif action == "berenjena":
		print(action)
		#print(f"Frase: {'La berenjena'}")  
		#pubSpeaker.publish("sounds_individual/berenjena")
	elif action == "papa":
		print(action)
		#print(f"Frase: {'La papa'}")  
		#pubSpeaker.publish("sounds_individual/papa")
	elif action == "lechuga":
		print(action)
		#print(f"Frase: {'La lechuga'}")  
		#pubSpeaker.publish("sounds_individual/lechuga")
	elif action == "brocoli":
		print(action)
		#print(f"Frase: {'El brocoli'}")  
		#pubSpeaker.publish("sounds_individual/brocoli")
	elif action == "choclo":
		print(action)
		#print(f"Frase: {'El choclo'}")  
		#pubSpeaker.publish("sounds_individual/choclo")
	elif action == "ajo":
		print(action)
		#print(f"Frase: {'El ajo'}")  
		#pubSpeaker.publish("sounds_individual/ajo")
	elif action == "huevos":
		print(action)
		#print(f"Frase: {'Los huevos'}")  
		#pubSpeaker.publish("sounds_individual/huevos")
	elif action == "pepino":
		print(action)
		#print(f"Frase: {'El pepino'}")  
		#pubSpeaker.publish("sounds_individual/pepino")
	elif action == "zanahoria":
		print(action)
		#print(f"Frase: {'La zanahoria'}")  
		#pubSpeaker.publish("sounds_individual/zanahoria")
	elif action == "tiranosaurio":
		print(action)
		#print(f"Frase: {'El tiranosaurio rex'}")  
		#pubSpeaker.publish("sounds_individual/tiranosaurio")
	elif action == "velociraptor":
		print(action)
		#print(f"Frase: {'El velociraptor'}")  
		#pubSpeaker.publish("sounds_individual/velociraptor")
	elif action == "ankylosaurios":
		print(action)
		#print(f"Frase: {'El ankylosaurios'}")  
		#pubSpeaker.publish("sounds_individual/ankylosaurios")
	elif action == "triceratops":
		print(action)
		#print(f"Frase: {'El triceratops'}")  
		#pubSpeaker.publish("sounds_individual/triceratops")
	elif action == "pterosaurios":
		print(action)
		#print(f"Frase: {'El pterosaurios'}")  
		#pubSpeaker.publish("sounds_individual/pterosaurios")

###
	elif action == "juega_conpantalon":
		print(action)
		#print(f"Frase: {'El pantalon'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pantalon")     
	elif action == "juega_concalzon":
		print(action)
		#print(f"Frase: {'El calzon'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_calzon")     
	elif action == "juega_concalcetines":
		print(action)
		#print(f"Frase: {'Los calcetines'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_calcetines")  
	elif action == "juega_conpolera":
		print(action)
		#print(f"Frase: {'La Polera'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_polera")  
	elif action == "juega_conpoleron":
		print(action)
		#print(f"Frase: {'El poleron'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_poleron") 
	elif action == "juega_convestido":
		print(action)
		#print(f"Frase: {'El vestido'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_vestido") 
	elif action == "juega_confalda":
		print(action)
		#print(f"Frase: {'La falda'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_falda") 
	elif action == "juega_cona_rojo":
		print(action)
		#print(f"Frase: {'El auto rojo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_a_rojo") 
	elif action == "juega_cona_verde":
		print(action)
		#print(f"Frase: {'El auto verde'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_a_verde") 
	elif action == "juega_cona_azul":
		print(action)
		#print(f"Frase: {'El auto azul'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_a_azul") 
	elif action == "juega_cona_amarillo":
		print(action)
		#print(f"Frase: {'El auto amarillo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_a_amarillo") 
	elif action == "juega_conhelado":
		print(action)
		#print(f"Frase: {'El helado'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_helado") 
	elif action == "juega_condonas":
		print(action)
		#print(f"Frase: {'Las Donas'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_donas") 
	elif action == "juega_conpaletas":
		print(action)
		#print(f"Frase: {'Las paletas'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_paletas")
	elif action == "juega_condulces":
		print(action)
		#print(f"Frase: {'Los dulces'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_dulces")
	elif action == "juega_conargolla_verde":
		print(action)
		#print(f"Frase: {'La argolla verde'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_argolla_verde")
	elif action == "juega_conargolla_amarillo":
		print(action)
		#print(f"Frase: {'La argolla amarilla'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_argolla_amarillo")
	elif action == "juega_conargolla_rosada":
		print(action)
		#print(f"Frase: {'La argolla rosada'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_argolla_rosada")
	elif action == "juega_conargolla_azul":
		print(action)
		#print(f"Frase: {'La argolla azul'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_argolla_azul")   
	elif action == "juega_conpato_amarillo":
		print(action)
		#print(f"Frase: {'El patito amarillo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pato_amarillo") 
	elif action == "juega_conpato_rosado":
		print(action)
		#print(f"Frase: {'El patito rosado'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pato_rosado") 
	elif action == "juega_conpato_verde":
		print(action)
		#print(f"Frase: {'El patito verde'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pato_verde") 
	elif action == "juega_conpato_naranja":
		print(action)
		#print(f"Frase: {'El patito naranja'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pato_naranja") 
	elif action == "juega_conpato_morado":
		print(action)
		#print(f"Frase: {'El patito morado'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pato_morado") 
	elif action == "juega_conleopardo":
		print(action)
		#print(f"Frase: {'El leopardo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_leopardo")
	elif action == "juega_concanguro":
		print(action)
		#print(f"Frase: {'El canguro'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_canguro")
	elif action == "juega_conelefante":
		print(action)
		#print(f"Frase: {'El elefante'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_elefante")
	elif action == "juega_conjirafa":
		print(action)
		#print(f"Frase: {'La jirafa'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_jirafa")
	elif action == "juega_conoso_polar":
		print(action)
		#print(f"Frase: {'El oso polar'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_oso_polar")
	elif action == "juega_contigre":
		print(action)
		#print(f"Frase: {'El tigre'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_tigre")
	elif action == "juega_conleon":
		print(action)
		#print(f"Frase: {'El leon'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_leon")
	elif action == "juega_conrinoceronte":
		print(action)
		#print(f"Frase: {'El rinoceronte'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_rinoceronte")
	elif action == "juega_concamello":
		print(action)
		#print(f"Frase: {'El camello'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_camello")
	elif action == "juega_conalce":
		print(action)
		#print(f"Frase: {'El alce'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_alce")
	elif action == "juega_conciervo":
		print(action)
		#print(f"Frase: {'El ciervo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_ciervo")
	elif action == "juega_conberenjena":
		print(action)
		#print(f"Frase: {'La berenjena'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_berenjena")
	elif action == "juega_conpapa":
		print(action)
		#print(f"Frase: {'La papa'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_papa")
	elif action == "juega_conlechuga":
		print(action)
		#print(f"Frase: {'La lechuga'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_lechuga")
	elif action == "juega_conbrocoli":
		print(action)
		#print(f"Frase: {'El brocoli'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_brocoli")
	elif action == "juega_conchoclo":
		print(action)
		#print(f"Frase: {'El choclo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_choclo")
	elif action == "juega_conajo":
		print(action)
		#print(f"Frase: {'El ajo'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_ajo")
	elif action == "juega_conhuevos":
		print(action)
		#print(f"Frase: {'Los huevos'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_huevos")
	elif action == "juega_conpepino":
		print(action)
		#print(f"Frase: {'El pepino'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pepino")
	elif action == "juega_conzanahoria":
		print(action)
		#print(f"Frase: {'La zanahoria'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_zanahoria")
	elif action == "juega_contiranosaurio":
		print(action)
		#print(f"Frase: {'El tiranosaurio rex'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_tiranosaurio")
	elif action == "juega_convelociraptor":
		print(action)
		#print(f"Frase: {'El velociraptor'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_velociraptor")
	elif action == "juega_conankylosaurios":
		print(action)
		#print(f"Frase: {'El ankylosaurios'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_ankylosaurios")
	elif action == "juega_contriceratops":
		print(action)
		#print(f"Frase: {'El triceratops'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_triceratops")
	elif action == "juega_conpterosaurios":
		print(action)
		#print(f"Frase: {'El pterosaurios'}")  
		#pubSpeaker.publish("sounds_individual/vamos_a_jugar_con_pterosaurios")


	elif action == "busca_pantalon":
		pass
		#print(f"Frase: {'El pantalon'}")  
		#pubSpeaker.publish("sounds_individual/busca_pantalon")     
	elif action == "busca_calzon":
		print(action)
		#print(f"Frase: {'El calzon'}")  
		#pubSpeaker.publish("sounds_individual/busca_calzon")     
	elif action == "busca_calcetines":
		print(action)
		#print(f"Frase: {'Los calcetines'}")  
		#pubSpeaker.publish("sounds_individual/busca_calcetines")  
	elif action == "busca_polera":
		print(action)
		#print(f"Frase: {'La Polera'}")  
		#pubSpeaker.publish("sounds_individual/busca_polera")  
	elif action == "busca_poleron":
		print(action)
		#print(f"Frase: {'El poleron'}")  
		#pubSpeaker.publish("sounds_individual/busca_poleron") 
	elif action == "busca_vestido":
		print(action)
		#print(f"Frase: {'El vestido'}")  
		#pubSpeaker.publish("sounds_individual/busca_vestido") 
	elif action == "busca_falda":
		print(action)
		#print(f"Frase: {'La falda'}")  
		#pubSpeaker.publish("sounds_individual/busca_falda") 
	elif action == "busca_a_rojo":
		print(action)
		#print(f"Frase: {'El auto rojo'}")  
		#pubSpeaker.publish("sounds_individual/busca_a_rojo") 
	elif action == "busca_a_verde":
		print(action)
		#print(f"Frase: {'El auto verde'}")  
		#pubSpeaker.publish("sounds_individual/busca_a_verde") 
	elif action == "busca_a_azul":
		print(action)
		#print(f"Frase: {'El auto azul'}")  
		#pubSpeaker.publish("sounds_individual/busca_a_azul") 
	elif action == "busca_a_amarillo":
		print(action)
		#print(f"Frase: {'El auto amarillo'}")  
		#pubSpeaker.publish("sounds_individual/busca_a_amarillo") 
	elif action == "busca_helado":
		print(action)
		#print(f"Frase: {'El helado'}")  
		#pubSpeaker.publish("sounds_individual/busca_helado") 
	elif action == "busca_donas":
		print(action)
		#print(f"Frase: {'Las Donas'}")  
		#pubSpeaker.publish("sounds_individual/busca_donas") 
	elif action == "busca_paletas":
		print(action)
		#print(f"Frase: {'Las paletas'}")  
		#pubSpeaker.publish("sounds_individual/busca_paletas")
	elif action == "busca_dulces":
			print(action)
			#print(f"Frase: {'Los dulces'}")  
			#pubSpeaker.publish("sounds_individual/busca_dulces")
	elif action == "busca_argolla_verde":
			print(action)
			#print(f"Frase: {'La argolla verde'}")  
			#pubSpeaker.publish("sounds_individual/busca_argolla_verde")
	elif action == "busca_argolla_amarillo":
			print(action)
			#print(f"Frase: {'La argolla amarilla'}")  
			#pubSpeaker.publish("sounds_individual/busca_argolla_amarillo")
	elif action == "busca_argolla_rosada":
			print(action)
			#print(f"Frase: {'La argolla rosada'}")  
			#pubSpeaker.publish("sounds_individual/busca_argolla_rosada")
	elif action == "busca_argolla_azul":
		print(action)
		#print(f"Frase: {'La argolla azul'}")  
		#pubSpeaker.publish("sounds_individual/busca_argolla_azul")  

	elif action == "busca_pato_amarillo":
		print(action)
		#print(f"Frase: {'El patito amarillo'}")  
		#pubSpeaker.publish("sounds_individual/busca_pato_amarillo")

	elif action == "busca_pato_rosado":
		print(action)
		#print(f"Frase: {'El patito rosado'}")  
		#pubSpeaker.publish("sounds_individual/busca_pato_rosado")

	elif action == "busca_pato_verde":
		print(action)
		#print(f"Frase: {'El patito verde'}")  
		#pubSpeaker.publish("sounds_individual/busca_pato_verde")

	elif action == "busca_pato_naranja":
		print(action)
		#print(f"Frase: {'El patito naranja'}")  
		#pubSpeaker.publish("sounds_individual/busca_pato_naranja")

	elif action == "busca_pato_morado":
		print(action)
		#print(f"Frase: {'El patito morado'}")  
		#pubSpeaker.publish("sounds_individual/busca_pato_morado")

	elif action == "busca_leopardo":
		print(action)
		#print(f"Frase: {'El leopardo'}")  
		#pubSpeaker.publish("sounds_individual/busca_leopardo")

	elif action == "busca_canguro":
		print(action)
		#print(f"Frase: {'El canguro'}")  
		#pubSpeaker.publish("sounds_individual/busca_canguro")

	elif action == "busca_elefante":
		print(action)
		#print(f"Frase: {'El elefante'}")  
		#pubSpeaker.publish("sounds_individual/busca_elefante")

	elif action == "busca_jirafa":
		print(action)
		#print(f"Frase: {'La jirafa'}")  
		#pubSpeaker.publish("sounds_individual/busca_jirafa")

	elif action == "busca_oso_polar":
		print(action)
		#print(f"Frase: {'El oso polar'}")  
		#pubSpeaker.publish("sounds_individual/busca_oso_polar")

	elif action == "busca_tigre":
		print(action)
		#print(f"Frase: {'El tigre'}")  
		#pubSpeaker.publish("sounds_individual/busca_tigre")

	elif action == "busca_leon":
		print(action)
		#print(f"Frase: {'El leon'}")  
		#pubSpeaker.publish("sounds_individual/busca_leon")

	elif action == "busca_rinoceronte":
		print(action)
		#print(f"Frase: {'El rinoceronte'}")  
		#pubSpeaker.publish("sounds_individual/busca_rinoceronte")

	elif action == "busca_camello":
		print(action)
		#print(f"Frase: {'El camello'}")  
		#pubSpeaker.publish("sounds_individual/busca_camello")
	elif action == "busca_alce":
		print(action)
		#print(f"Frase: {'El alce'}")  
		#pubSpeaker.publish("sounds_individual/busca_alce")
	elif action == "busca_ciervo":
		print(action)
		#print(f"Frase: {'El ciervo'}")  
		#pubSpeaker.publish("sounds_individual/busca_ciervo")
	elif action == "busca_berenjena":
		print(action)
		#print(f"Frase: {'La berenjena'}")  
		#pubSpeaker.publish("sounds_individual/busca_berenjena")
	elif action == "busca_papa":
		#print(f"Frase: {'La papa'}")  
		#pubSpeaker.publish("sounds_individual/busca_papa")
		print(action)
	elif action == "busca_lechuga":
		#print(f"Frase: {'La lechuga'}")  
		#pubSpeaker.publish("sounds_individual/busca_lechuga")
		print(action)
	elif action == "busca_brocoli":
		#print(f"Frase: {'El brocoli'}")  
		#pubSpeaker.publish("sounds_individual/busca_brocoli")
		print(action)
	elif action == "busca_choclo":
		#print(f"Frase: {'El choclo'}")  
		#pubSpeaker.publish("sounds_individual/busca_choclo")
		print(action)
	elif action == "busca_ajo":
		#print(f"Frase: {'El ajo'}")  
		#pubSpeaker.publish("sounds_individual/busca_ajo")
		print(action)
	elif action == "busca_huevos":
		#print(f"Frase: {'Los huevos'}")  
		#pubSpeaker.publish("sounds_individual/busca_huevos")
		print(action)
	elif action == "busca_pepino":
		#print(f"Frase: {'El pepino'}")  
		#pubSpeaker.publish("sounds_individual/busca_pepino")
		print(action)
	elif action == "busca_zanahoria":
		#print(f"Frase: {'La zanahoria'}")  
		#pubSpeaker.publish("sounds_individual/busca_zanahoria")
		print(action)
	elif action == "busca_tiranosaurio":
		#print(f"Frase: {'El tiranosaurio rex'}")  
		#pubSpeaker.publish("sounds_individual/busca_tiranosaurio")
		print(action)
	elif action == "busca_velociraptor":
		#print(f"Frase: {'El velociraptor'}")  
		#pubSpeaker.publish("sounds_individual/busca_velociraptor")
		print(action)
	elif action == "busca_ankylosaurios":
		#print(f"Frase: {'El ankylosaurios'}")  
		#pubSpeaker.publish("sounds_individual/busca_ankylosaurios")
		print(action)
	elif action == "busca_triceratops":
		#print(f"Frase: {'El triceratops'}")  
		#pubSpeaker.publish("sounds_individual/busca_triceratops")
		print(action)
	elif action == "busca_pterosaurios":
		#print(f"Frase: {'El pterosaurios'}")  
		#pubSpeaker.publish("sounds_individual/Busca_el_pterosaurios")
		print(action)

	elif action == "encuentra_pantalon":
		#print(f"Frase: {'El pantalon'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pantalon")     
		print(action)
	elif action == "encuentra_calzon":
		#print(f"Frase: {'El calzon'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_calzon")     
		print(action)
	elif action == "encuentra_calcetines":
		#print(f"Frase: {'Los calcetines'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_calcetines")  
		print(action)
	elif action == "encuentra_polera":
		#print(f"Frase: {'La Polera'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_polera")  
		print(action)
	elif action == "encuentra_poleron":
		#print(f"Frase: {'El poleron'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_poleron") 
		print(action)
	elif action == "encuentra_vestido":
		#print(f"Frase: {'El vestido'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_vestido") 
		print(action)
	elif action == "encuentra_falda":
		#print(f"Frase: {'La falda'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_falda") 
		print(action)
	elif action == "encuentra_a_rojo":
		#print(f"Frase: {'El auto rojo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_a_rojo") 
		print(action)
	elif action == "encuentra_a_verde":
		#print(f"Frase: {'El auto verde'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_a_verde") 
		print(action)
	elif action == "encuentra_a_azul":
		#print(f"Frase: {'El auto azul'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_a_azul") 
		print(action)
	elif action == "encuentra_a_amarillo":
		#print(f"Frase: {'El auto amarillo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_a_amarillo") 
		print(action)
	elif action == "encuentra_helado":
		#print(f"Frase: {'El helado'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_helado") 
		print(action)
	elif action == "encuentra_donas":
		#print(f"Frase: {'Las Donas'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_donas") 
		print(action)
	elif action == "encuentra_paletas":
		#print(f"Frase: {'Las paletas'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_paletas")
		print(action)
	elif action == "encuentra_dulces":
		#print(f"Frase: {'Los dulces'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_dulces")
		print(action)
	elif action == "encuentra_argolla_verde":
		#print(f"Frase: {'La argolla verde'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_argolla_verde")
		print(action)
	elif action == "encuentra_argolla_amarillo":
		#print(f"Frase: {'La argolla amarilla'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_argolla_amarillo")
		print(action)
	elif action == "encuentra_argolla_rosada":
		#print(f"Frase: {'La argolla rosada'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_argolla_rosada")
		print(action)
	elif action == "encuentra_argolla_azul":
		#print(f"Frase: {'La argolla azul'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_argolla_azul")   
		print(action)
	elif action == "encuentra_pato_amarillo":
		#print(f"Frase: {'El patito amarillo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pato_amarillo") 
		print(action)
	elif action == "encuentra_pato_rosado":
		#print(f"Frase: {'El patito rosado'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pato_rosado") 
		print(action)
	elif action == "encuentra_pato_verde":
		#print(f"Frase: {'El patito verde'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pato_verde") 
		print(action)
	elif action == "encuentra_pato_naranja":
		#print(f"Frase: {'El patito naranja'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pato_naranja") 
		print(action)
	elif action == "encuentra_pato_morado":
		#print(f"Frase: {'El patito morado'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pato_morado") 
		print(action)
	elif action == "encuentra_leopardo":
		#print(f"Frase: {'El leopardo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_leopardo")
		print(action)
	elif action == "encuentra_canguro":
		#print(f"Frase: {'El canguro'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_canguro")
		print(action)
	elif action == "encuentra_elefante":
		#print(f"Frase: {'El elefante'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_elefante")
		print(action)
	elif action == "encuentra_jirafa":
		#print(f"Frase: {'La jirafa'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_jirafa")
		print(action)
	elif action == "encuentra_oso_polar":
		#print(f"Frase: {'El oso polar'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_oso_polar")
		print(action)
	elif action == "encuentra_tigre":
		#print(f"Frase: {'El tigre'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_tigre")
		print(action)
	elif action == "encuentra_leon":
		#print(f"Frase: {'El leon'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_leon")
		print(action)
	elif action == "encuentra_rinoceronte":
		#print(f"Frase: {'El rinoceronte'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_rinoceronte")
		print(action)
	elif action == "encuentra_camello":
		#print(f"Frase: {'El camello'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_camello")
		print(action)
	elif action == "encuentra_alce":
		#print(f"Frase: {'El alce'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_alce")
		print(action)
	elif action == "encuentra_ciervo":
		#print(f"Frase: {'El ciervo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_ciervo")
		print(action)
	elif action == "encuentra_berenjena":
		#print(f"Frase: {'La berenjena'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_berenjena")
		print(action)
	elif action == "encuentra_papa":
		#print(f"Frase: {'La papa'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_papa")
		print(action)
	elif action == "encuentra_lechuga":
		#print(f"Frase: {'La lechuga'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_lechuga")
		print(action)
	elif action == "encuentra_brocoli":
		#print(f"Frase: {'El brocoli'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_brocoli")
		print(action)
	elif action == "encuentra_choclo":
		#print(f"Frase: {'El choclo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_choclo")
		print(action)
	elif action == "encuentra_ajo":
		#print(f"Frase: {'El ajo'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_ajo")
		print(action)
	elif action == "encuentra_huevos":
		#print(f"Frase: {'Los huevos'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_huevos")
		print(action)
	elif action == "encuentra_pepino":
		#print(f"Frase: {'El pepino'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pepino")
		print(action)
	elif action == "encuentra_zanahoria":
		#print(f"Frase: {'La zanahoria'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_zanahoria")
		print(action)
	elif action == "encuentra_tiranosaurio":
		#print(f"Frase: {'El tiranosaurio rex'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_tiranosaurio")
		print(action)
	elif action == "encuentra_velociraptor":
		#print(f"Frase: {'El velociraptor'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_velociraptor")
		print(action)
	elif action == "encuentra_ankylosaurios":
		#print(f"Frase: {'El ankylosaurios'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_ankylosaurios")
		print(action)
	elif action == "encuentra_triceratops":
		#print(f"Frase: {'El triceratops'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_triceratops")
		print(action)
	elif action == "encuentra_pterosaurios":
		#print(f"Frase: {'El pterosaurios'}")  
		#pubSpeaker.publish("sounds_individual/encuentra_pterosaurios")
		print(action)
		
		


###############################################################################################
###################################### GRUPAL #################################################
###############################################################################################

	elif action == "stop_grupal":
		##pubSpeakerAction.publish("stop")
		print(action)
                

	elif action == "pause_grupal":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/la_batalla_del_calentamiento")

	elif action == "play_grupal":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/la_batalla_del_calentamiento")

	elif action == "songBattle_grupal":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/la_batalla_del_calentamiento")
	
	elif action == "greet_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/hola")
		print(action)
		
	elif action == "hi10":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holabastian")
		print(action)
		
	elif action == "hi11":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holacristobal")
		print(action)
		
	elif action == "hi12":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holaoliver")
		print(action)
		
	elif action == "hi13":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holadamarys")
		print(action)
		
	elif action == "hi14":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holagiselle")
		print(action)
		
	elif action == "hi15":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holaavril")
		print(action)
		
	elif action == "hi16":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holaantonella")
		print(action)
		
	elif action == "hi17":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holaainhoa")
		print(action)
		
	elif action == "hi18":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holapaula")
		print(action)
		
	elif action == "hi19":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holapatti")
		print(action)
		
	elif action == "hi20":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/holapriscilla")
		print(action)
		
	elif action == "lets_go":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/Vamos_a_jugar")
		print(action)
	elif action == "bye_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaoamigos")
		print(action)
	elif action == "bye2_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaoamigas")
		print(action)
	elif action == "final":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/eso_es_todo_por_hoy")
		print(action)
		
	elif action == "chao10":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaobastian")
		print(action)
		
	elif action == "chao11":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaocristobal")
		print(action)
		
	elif action == "chao12":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaooliver")
		print(action)
		
	elif action == "chao13":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaodamarys")
		print(action)
		
	elif action == "chao14":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaogiselle")
		print(action)
		
	elif action == "chao15":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaoavril")
		print(action)
		
	elif action == "chao16":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaoantonella")
		print(action)
		
	elif action == "chao17":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaoainhoa")
		print(action)
		
	elif action == "chao18":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaopaula")
		print(action)
		
	elif action == "chao19":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaopatti")
		print(action)
		
	elif action == "chao20":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaopriscilla")
		print(action)
		
	elif action == "happyday_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/Tengan_un_lindo_dia")
		print(action)

		

		
################# Session 1 ####################

	elif action == "explain_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/busquen_objeto")
		print(action)
		
	elif action == "explain2_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/mostrar_objeto")
		print(action)
		
	elif action == "name10":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/bastian")
		print(action)
		
	elif action == "name11":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cristobal")
		print(action)
		
	elif action == "name12":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/oliver")
		print(action)
		
	elif action == "name13":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/damarys")
		print(action)
		
	elif action == "name14":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/giselle")
		print(action)
		
	elif action == "name15":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/avril")
		print(action)
		
	elif action == "name16":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/antonella")
		print(action)
		
	elif action == "name17":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ainhoa")
		print(action)
		
	elif action == "name18":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/paula")
		print(action)
		
	elif action == "name19":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/patti")
		print(action)
		
	elif action == "name20":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/priscilla")
		print(action)
		
	elif action == "buscala":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/busca_la")
		print(action)
		
	elif action == "buscael":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/busca_el")
		print(action)
		
	elif action == "cow_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/vaca")
		print(action)
		
	elif action == "horse_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/caballo")
		print(action)
		
	elif action == "chancho_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chancho")
		print(action)
		
	elif action == "oveja_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/oveja")
		print(action)
		
	elif action == "pollito_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/pollito")
		print(action)
		
	elif action == "perro_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/perro")
		print(action)
		
	elif action == "gato_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/gato")
		print(action)
		
	elif action == "gallo_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/gallo")
		print(action)
		
	elif action == "show_vaca":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_vaca")
		print(action)
		
	elif action == "show_horse":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_caballo")
		print(action)
		
	elif action == "show_chancho":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_chancho")
		print(action)
		
	elif action == "show_oveja":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_oveja")
		print(action)
		
	elif action == "show_pollito":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_pollito")
		print(action)
		
	elif action == "show_perro":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_perro")
		print(action)
		
	elif action == "show_gato":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_gato")
		print(action)
		
	elif action == "show_gallo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_gallo")
		print(action)
		
	elif action == "sonido_vaca_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_vaca")
		print(action)
		
	elif action == "sonido_caballo_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_caballo")
		print(action)
		
	elif action == "sonido_chancho_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_chancho")
		print(action)
		
	elif action == "sonido_oveja_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_oveja")
		print(action)
		
	elif action == "sonido_pollito_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_pollito")
		print(action)
		
	elif action == "sonido_perro_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_perro")
		print(action)
		
	elif action == "sonido_gato_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_gato")
		print(action)
		
	elif action == "sonido_gallo_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_gallo")
		print(action)
		
################# Session 2 ####################
		
	elif action == "leopardo_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/leopardo")
		print(action)
		
	elif action == "canguro_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/canguro")
		print(action)
		
	elif action == "elefante_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/elefante")
		print(action)
		
	elif action == "jirafa_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/jirafa")
		print(action)
		
	elif action == "oso_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/oso")
		print(action)
		
	elif action == "tigre_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/tigre")
		print(action)
		
	elif action == "leon_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/leon")
		print(action)
		
	elif action == "rinoceronte_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/rinoceronte")
		print(action)
		
	elif action == "camello_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/camello")
		print(action)
		
	elif action == "alce_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/alce")
		print(action)
		
	elif action == "ciervo_g":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ciervo")
		print(action)
		
	elif action == "show_leopardo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_leopardo")
		print(action)
		
	elif action == "show_canguro":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_canguro")
		print(action)
		
	elif action == "show_elefante":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_elefante")
		print(action)
		
	elif action == "show_jirafa":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_jirafa")
		print(action)
		
	elif action == "show_oso":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_oso")
		print(action)
		
	elif action == "show_tigre":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_tigre")
		print(action)
		
	elif action == "show_leon":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_leon")
		print(action)
		
	elif action == "show_rinoceronte":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_rinoceronte")
		print(action)
		
	elif action == "show_camello":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_camello")
		print(action)
		
	elif action == "show_alce":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_alce")
		print(action)
		
	elif action == "show_ciervo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_ciervo")
		print(action)
		
	elif action == "sonido_leopardo_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_leopardo")
		print(action)
		
	elif action == "sonido_canguro_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_canguro")
		print(action)
		
	elif action == "sonido_elefante_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_elefante")
		print(action)
		
	elif action == "sonido_jirafa_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_jirafa")
		print(action)
		
	elif action == "sonido_oso_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_oso")
		print(action)
		
	elif action == "sonido_tigre_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_tigre")
		print(action)
		
	elif action == "sonido_leon_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_leon")
		print(action)
		
	elif action == "sonido_rinoceronte_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_rinoceronte")
		print(action)
		
	elif action == "sonido_camello_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_camello")
		print(action)
		
	elif action == "sonido_alce_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_alce")
		print(action)
		
	elif action == "sonido_ciervo_af":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_ciervo")
		print(action)
		
################# Session 3 ####################
		
	elif action == "car":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/auto")
		print(action)
		
	elif action == "moto":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/moto")
		print(action)
		
	elif action == "tren":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/tren")
		print(action)
		
	elif action == "bicicleta":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/bicicleta")
		print(action)
		
	elif action == "ambulancia":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ambulancia")
		print(action)
		
	elif action == "where_auto":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_auto")
		print(action)
		
	elif action == "where_moto":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_moto")
		print(action)
		
	elif action == "where_tren":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_tren")
		print(action)
		
	elif action == "where_bicicleta":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_bicicleta")
		print(action)
		
	elif action == "where_ambulancia":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/showme_ambulancia")
		print(action)
		
	elif action == "sonido_auto":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_auto")
		print(action)
		
	elif action == "sonido_moto":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_moto")
		print(action)
		
	elif action == "sonido_tren":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_tren")
		print(action)
		
	elif action == "sonido_bicicleta":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_bicicleta")
		print(action)
		
	elif action == "sonido_ambulancia":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_ambulancia")
		print(action)
		
################# Session 4 ####################
		
	elif action == "plane":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/avion")
		print(action)
		
	elif action == "helicopter":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/helicoptero")
		print(action)
		
	elif action == "parapente":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/parapente")
		print(action)
		
	elif action == "globo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/globo")
		print(action)
		
	elif action == "where_helicoptero":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_helicoptero")
		print(action)
		
	elif action == "where_avion":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_avion")
		print(action)
		
	elif action == "where_parapente":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_parapente")
		print(action)
		
	elif action == "where_globo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_globo")
		print(action)
		
	elif action == "sonido_helicoptero":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_helicoptero")
		print(action)
		
	elif action == "sonido_avion":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_avion")
		print(action)
		
	elif action == "sonido_parapente":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_parapente")
		print(action)
		
	elif action == "sonido_globo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_globo")
		print(action)
		
################# Session 5 ####################
		
	elif action == "refrigerador":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/refrigerador")
		print(action)
		
	elif action == "olla":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/olla")
		print(action)
		
	elif action == "cuchara":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuchara")
		print(action)
		
	elif action == "vaso":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/vaso")
		print(action)
		
	elif action == "cuchillo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuchillo")
		print(action)
		
	elif action == "show_refrigerador":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_refrigerador")
		print(action)
		
	elif action == "show_olla":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_olla")
		print(action)
		
	elif action == "show_cuchara":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_cuchara")
		print(action)
		
	elif action == "show_vaso":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_vaso")
		print(action)
		
	elif action == "show_cuchillo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_cuchillo")
		print(action)
		
	elif action == "sonido_refrigerador":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_refrigerador")
		print(action)
		
	elif action == "sonido_estufa":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_estufa")
		print(action)
		
	elif action == "sonido_cuchara":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_cuchara")
		print(action)
		
	elif action == "sonido_vaso":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_vaso")
		print(action)
		
	elif action == "sonido_cuchillo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_cuchillo")
		print(action)
		
################# Session 6 ####################
		
	elif action == "cepillo_dientes":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cepillo_dientes")
		print(action)
		
	elif action == "ducha":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ducha")
		print(action)
		
	elif action == "secador_pelo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/secador_pelo")
		print(action)
		
	elif action == "lavamanos":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/lavamanos")
		print(action)
		
	elif action == "toalla":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/toalla")
		print(action)
		
	elif action == "taza_bano":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/taza_bano")
		print(action)
		
	elif action == "show_cepillo_dientes":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_cepillo_diente")
		print(action)
		
	elif action == "show_ducha":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_ducha")
		print(action)
		
	elif action == "show_secador_pelo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_secador_pelo")
		print(action)
		
	elif action == "show_lavamanos":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_lavamanos")
		print(action)
		
	elif action == "show_toalla":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_toalla")
		print(action)
		
	elif action == "show_taza_bano":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_taza_bano")
		print(action)
		
	elif action == "sonido_cepillo_dientes":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_cepillo_dientes")
		print(action)
		
	elif action == "sonido_ducha":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_ducha")
		print(action)
		
	elif action == "sonido_secador_pelo":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_secador_pelo")
		print(action)
		
	elif action == "sonido_jabon_manos":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_jabon_manos")
		print(action)
		
	elif action == "sonido_taza_bano":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sonido_taza_bano")
		print(action)
		
################# Session 7 ####################
		
	elif action == "busca_grupos":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/busca")
		print(action)
	
	elif action == "cabeza_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cabeza_nino")
		print(action)
		
	elif action == "brazos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/brazos_nino")
		print(action)
		
	elif action == "piernas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/piernas_nino")
		print(action)
		
	elif action == "manos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/manos_nino")
		print(action)
		
	elif action == "pies_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/pies_nino")
		print(action)
		
	elif action == "ojos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ojos_nino")
		print(action)
		
	elif action == "boca_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/boca_nino")
		print(action)
		
	elif action == "nariz_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/nariz_nino")
		print(action)
		
	elif action == "orejas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/orejas_nino")
		print(action)
		
	elif action == "cejas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cejas_nino")
		print(action)
		
	elif action == "show_cabeza_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_cabeza_nino")
		print(action)
		
	elif action == "show_brazos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_brazos_nino")
		print(action)
		
	elif action == "show_piernas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_piernas_nino")
		print(action)
		
	elif action == "show_manos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_manos_nino")
		print(action)
		
	elif action == "show_pies_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_pies_nino")
		print(action)
		
	elif action == "show_ojos_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_ojos_nino")
		print(action)
		
	elif action == "show_boca_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_boca_nino")
		print(action)
		
	elif action == "show_nariz_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_nariz_nino")
		print(action)
		
	elif action == "show_orejas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_orejas_nino")
		print(action)
		
	elif action == "show_cejas_nino":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/show_cejas_nino")
		print(action)
		
################# Session 8 ####################
		
	elif action == "count_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/contar")
		print(action)
		
	elif action == "explain3_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuenta_conmigo")    
		print(action)
		
	elif action == "one_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/uno")
		print(action)
		
	elif action == "two_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/dos")
		print(action)
		
	elif action == "tree_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/tres")
		print(action)
		
	elif action == "four_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuatro")
		print(action)
		
	elif action == "five_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cinco")
		print(action)
		
	elif action == "six_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/seis")
		print(action)
		
	elif action == "seven_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/siete")
		print(action)
		
	elif action == "eight_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ocho")
		print(action)
		
	elif action == "nine_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/nueve")
		print(action)
		
	elif action == "ten_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/diez")
		print(action)
		
	elif action == "sum_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sabes_sumar")
		print(action)
		
	elif action == "substraction_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sabes_restar")
		print(action)
		
	elif action == "howmuch_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuanto_es")
		print(action)
		
	elif action == "plus_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/mas")
		print(action)
		
	elif action == "less_grupal":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/menos")
		print(action)
		
################# Session 10 ####################
		
	elif action == "explain_grupal2":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/repite_despues_de_mi")
		print(action)
	
	elif action == "phrase8":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/mama")
		print(action)
	elif action == "phrase9":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/papa")
		print(action)
	elif action == "phrase10":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/casa")
		print(action)
	elif action == "phrase11":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/libro")
		print(action)
	elif action == "phrase12":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/lapiz")
		print(action)
	elif action == "phrase13":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/plato")
		print(action)
	elif action == "phrase14":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/avion")
		print(action)
	elif action == "phrase15":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/tren")
		print(action)
	elif action == "phrase16":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/auto")
		print(action)
	elif action == "phrase17":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/agua")
		print(action)
	elif action == "phrase18":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/camisa")
		print(action)
	elif action == "phrase19":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cepillo")
		print(action)
	elif action == "phrase20":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chaqueta")
		print(action)
	elif action == "phrase21":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/elefante")
		print(action)
	elif action == "phrase22":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/galleta")
		print(action)
	elif action == "phrase23":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/jabon")
		print(action)
	elif action == "phrase24":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/limon")
		print(action)
	elif action == "phrase25":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/mango")
		print(action)
	elif action == "phrase26":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/pantalon")
		print(action)
	elif action == "phrase27":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/pescado")
		print(action)
	elif action == "phrase28":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/shampoo")
		print(action)
	elif action == "phrase29":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/sopa")
		print(action)


	elif action == "vaca_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/vaca")
		print(action)
	elif action == "caballo_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/caballo")
		print(action)
	elif action == "chancho_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/chancho")
		print(action)
	elif action == "oveja_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/oveja")
		print(action)
	elif action == "pollito_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/pollito")
		print(action)

	elif action == "el_leon_vi":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/leon")
		print(action)
	elif action == "el_mono_vi":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_mono")
		print(action)
	elif action == "el_elefante_vi":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/elefante")
		print(action)
	elif action == "la_serpiente_vi":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_serpiente")
		print(action)
	elif action == "el_sapo_vi":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_sapo")
		print(action)
	
	elif action == "cabeza_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_cabeza")
		print(action)
	elif action == "brazos_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_brazos")
		print(action)
	elif action == "piernas_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_piernas")
		print(action)
	elif action == "manos_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_manos")
		print(action)
	elif action == "pies_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_pies")
		print(action)

	elif action == "ojos_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_ojos")
		print(action)
	elif action == "boca_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_boca")
		print(action)
	elif action == "nariz_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_nariz")
		print(action)
	elif action == "orejas_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_orejas")
		print(action)
	elif action == "cejas_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_cejas")
		print(action)

	elif action == "cepillo_dientes_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cepillo_dientes")
		print(action)
	elif action == "ducha_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/ducha")
		print(action)
	elif action == "secador_pelo_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/secador_pelo")
		print(action)
	elif action == "jabon_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_jabon")
		print(action)
	elif action == "lavamanos_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/lavamanos")
		print(action)
	elif action == "toalla_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/toalla")
		print(action)
	elif action == "taza_bano_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/taza_bano")
		print(action)

	elif action == "refrigerador_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/refrigerador")
		print(action)
	elif action == "olla_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/olla")
		print(action)
	elif action == "cuchara_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuchara")
		print(action)
	elif action == "vaso_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/vaso")
		print(action)
	elif action == "cuchillo_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/cuchillo")
		print(action)

	elif action == "amarillo_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_amarillo")
		print(action)
	elif action == "azul_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_azul")
		print(action)
	elif action == "rojo_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_rojo")
		print(action)
	elif action == "negro_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_negro")
		print(action)
	elif action == "blanco_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_blanco")
		print(action)
	elif action == "verde_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_verde")
		print(action)
	elif action == "morado_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_morado")
		print(action)
	elif action == "naranja_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_naranjo")
		print(action)
	elif action == "cafe_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_cafe")
		print(action)
	elif action == "rosado_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/palabra_rosado")
		print(action)

	elif action == "auto_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/auto")
		print(action)
	elif action == "moto_l1v":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/moto")
		print(action)
		
################# frases objetivos ####################
		
	elif action == "gj1":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/muy_bien")
		print(action)
	elif action == "gj2":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/los_felicito")
		print(action)
	elif action == "gj3":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/que_bien")
		print(action)
	elif action == "gj4":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/lo_lograron")
		print(action)
	elif action == "gj5":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/lo_hicieron_bien")
		print(action)
	elif action == "gj6":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/felicitaciones")
		print(action)
	elif action == "gj7":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/excelente")
		print(action)
	elif action == "gj8_grupal":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/Sigamos_jugando")
		print(action)
	elif action == "nt1":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/intenten_otra_vez")
		print(action)
	elif action == "nt2":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/estuvo_cerca")
		print(action)
	elif action == "nt3":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/casi_lo_logran")
		print(action)
	elif action == "nt4":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/sigan_asi")
		print(action)
	elif action == "nt5":
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sounds_grupal/asi_es")
		print(action)
	elif action=="nt6":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/pueden_hablar_suave")
		print(action)
	elif action=="nt7":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/no_escucho")
		print(action)
	elif action=="nt8":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/pueden_hablar_fuerte")
		print(action)
	elif action=="nt9":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/de_nada")
		print(action)
	elif action=="nt10":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/sientense")
		print(action)
	elif action=="nt11":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/vengan")
		print(action)
	elif action=="nt12":
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sounds_grupal/pongan_atencion")
		print(action)
	elif action == "me_duele":
		#pubSpeaker.publish("sounds_grupal/Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		#pubSpeaker.publish("sounds_grupal/No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		#pubSpeaker.publish("sounds_grupal/Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")
	elif action=="t1":
    #pubEmotions.publish("talk")
    #pubSpeaker.publish("sounds_grupal/todo_esta_bien")
		print(action)

	elif action=="t2":
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sounds_grupal/no_pasa_nada")
		print(action)
	elif action == "happy":
		#pubEmotions.publish("happy")
		print(action)

	elif action == "sad":
		#pubEmotions.publish("sad")
		print(action)

	elif action == "angry":
		#pubEmotions.publish("angry")
		print(action)

	elif action == "surprise":
		#pubEmotions.publish("surprise")
		print(action)

	elif action == "neutral":
		#pubEmotions.publish("neutral")
		print(action)

###########################################
################ FIN GRUPAL ###############
###########################################












##SISTEMA

	elif action == "shutdown":
		print(action)
		template = "shutdown.html"
		
	elif action == "reboot":
		print(action)
		template="reboot.html"
		
	templateData = {
		'title' : 'Main Menu',
	}
	return render_template(template, **templateData)

#########################################
################ Shutdown ###############
#########################################
@app.route("/shutdown/<action>")
def action1(action):
	if action == "yes":
		print(action)
		print(action)
		#pubCastorSystem.publish("shutdown")
		time.sleep(0.5)
		subprocess.call(['sudo', 'shutdown', 'now'], shell=False)
		template = "shutdown.html"

	elif action == "no":
		print(action)
		print(action)
		print("no")
		template = "mainMenu.html"

	templateData = {
		'title' : 'Shutdown',
	}
	return render_template(template, **templateData)

#########################################
################ Reboot #################
#########################################
@app.route("/reboot/<action>")
def action2(action):
	if action == "yes":
		print(action)
		#pubCastorSystem.publish("reboot")
		time.sleep(0.5)
		subprocess.call(['sudo', 'reboot', 'now'], shell=False)
		template = "reboot.html"
	elif action == "no":
		print(action)
		template = "mainMenu.html"
	templateData = {
		'title' : 'Reboot',
	}
	return render_template(template, **templateData)


######################################
############### Aditionals Activities ################
######################################

##############################################
################ Actions ###############
##############################################
@app.route("/AC/<action>")
def AC(action):
	
	if action == "hug":
		print(action)
		print(action)
		template = 'largo_plazo/ActivitiesHug.html'
	elif action == "Conversation":
		print(action)
		print(action)
		template = 'largo_plazo/mainConversation.html'
	elif action == "BodyParts":
		print(action)
		print(action)
		template = 'largo_plazo/Bodyparts.html' 
	elif action == "emotions":
		print(action)
		print(action)
		template = 'largo_plazo/mainEmotions.html' 
	elif action == "maths":
		print(action)
		print(action)
		template = 'largo_plazo/mainMaths.html' 

	templateData = {
		'title' : 'Actividades Adicionales',
	}
	return render_template(template, **templateData)

##############################################
################ Grupal ######################
##############################################
@app.route("/grupos_main")
def grupos_main():
	return render_template("grupal/sesiones_main.html")

@app.route("/conversation_grupal")
def conversation_grupal():
	return render_template("grupal/mainConversation.html")

@app.route("/activities")
def activities():
	return render_template("grupal/sesiones_main.html")

################# Sesiones #####################  
@app.route("/sesion1")
def sesion1():
	return render_template("grupal/sesion1.html")

@app.route("/sesion2")
def sesion2():
	return render_template("grupal/sesion2.html")

@app.route("/sesion3")
def sesion3():
	return render_template("grupal/sesion3.html")

@app.route("/sesion4")
def sesion4():
	return render_template("grupal/sesion4.html")

@app.route("/sesion5")
def sesion5():
	return render_template("grupal/sesion5.html")

@app.route("/sesion6")
def sesion6():
	return render_template("grupal/sesion6.html")

@app.route("/sesion7")
def sesion7():
	return render_template("grupal/sesion7.html")

@app.route("/sesion8")
def sesion8():
	return render_template("grupal/sesion8.html")

@app.route("/sesion10")
def sesion10():
	return render_template("grupal/sesion10.html")

##############################################
################ Individual ##################
##############################################
@app.route("/animales_granja")
def animales_granja():
	return render_template("individual/animales_granja.html")

@app.route("/animales_mar")
def animales_mar():
	return render_template("individual/animales_mar.html")

@app.route("/animales_selva")
def animales_selva():
	return render_template("individual/animales_selva.html")

@app.route("/banera")
def banera():
	return render_template("individual/banera.html")

@app.route("/comida_basura")
def comida_basura():
	return render_template("individual/comida_basura.html")

@app.route("/dinosaurios")
def dinosaurios():
	return render_template("individual/dinosaurios.html")

@app.route("/prendas_vestir")
def prendas_vestir():
	return render_template("individual/prendas_vestir.html")

@app.route("/torre_argollas")
def torre_argollas():
	return render_template("individual/torre_argollas.html")

@app.route("/tunel_autos")
def tunel_autos():
	return render_template("individual/tunel_autos.html")

@app.route("/alimentos")
def alimentos():
	return render_template("individual/tunel_autos.html")

###########################################
################ Action_Hug ###############
###########################################
@app.route("/AC/hug/<action>")
def Hug(action):
	template = "largo_plazo/ActivitiesHug.html"
	if action == "sayHug":
		print(action)
		print(action)		  #Abrazos
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Dame_un_abrazo")
	elif action == "hugOpen":
		print(action)
		print(action)
		#pubMovements.publish("hugOpen1")
	elif action == "hugClose":
		print(action)
		print(action)
		#pubMovements.publish("hugClose")
	elif action == "hugEnd":
		print(action)
		print(action)
		#pubMovements.publish("neutral")
	elif action == "thanks":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Gracias")


	templateData = {
		'title' : 'Abrazos',
	}
	return render_template(template, **templateData)

#############################################
################ Conversation ###############
#############################################
@app.route("/AC/conv/<action>")
def Conversation(action):
	template = "largo_plazo/mainConversation.html"
	if action == "howRU":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_estas")
	elif action == "dad":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_papa")
	elif action == "mom":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_mama")
	elif action == "name_castor3":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_te_llamas")
	elif action == "name_castor4":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("recuerdas_nombre")
	elif action == "dotoday":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("que_has_hecho")
	elif action == "breakfast":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("que_desayunaste")
	elif action == "name_castor1":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_me_llamo")
	elif action == "color":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Que_color_te_gusta")
	elif action == "animalFav":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal") 
	elif action == "cancionFav":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_cancion_fav") 
	elif action == "edad":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cuantos_anos_tienes")
	elif action == "imGood":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yo_muy_bien")
	elif action == "name_castor2":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_nombre")
	elif action == "liketoplay":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("gusta_jugar")
	elif action == "fav_meal":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fav_comida")
	elif action == "cookies":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("galletas_regalo")
	elif action == "cookiesFav":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_galleta_fav")
	elif action == "cookiesFavCASTOR":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_probar_oreo")
	elif action == "who":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("quien")
	elif action == "cumple":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cumple")
	elif action == "te_espero_jueves":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("te_espero_el_jueves")

	elif action == "entrev_saludo":
		print(action)
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saludo y Presentacion")
	elif action == "entrev_saludoEspecial":
		print(action)
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saludo Especial")
	elif action == "entrev_pais":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pais Origen")
	elif action == "entrev_universidad":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Universidad Origen")
	elif action == "entrev_funcion":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Funcion")
	elif action == "entrev_trabajo":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Trabajo Actual")
	elif action == "entrev_despedida":
		print(action)
		print(action)
		#pubMovements.publish("wave")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Despedida")







	elif action == "yourwelcome":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("de_nada")
	elif action == "age":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("10_anos")
	elif action == "ilove":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("te_quiero")
	elif action == "Metoo":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yo_tambien")
	elif action == "Likewise":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_mio_tambien")
	elif action == "Likewise2":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_mia_tambien")
	elif action == "lo_tendre_en_cuenta":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("lo_tendre_en_cuenta")
	elif action == "ColorGreen":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_color_favorito")
	elif action == "MianimalFav":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_animal_favorito")
	elif action == "MigalletaFav":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mi_galleta_favorita_oreo")
	elif action == "DogSound":
		print(action)
		print(action)
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_perro_hace")
	elif action == "Cookiesgift":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("galletas_regalo2")
	elif action == "Hearthat":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action == "Favthings":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Me_gusta_jugar_contigo")
	elif action == "si":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action == "no":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action == "thanks":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action == "deli":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("delicioso")
	elif action == "deli2":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("rta_son_deliciosas")
	elif action == "aloneplay":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("solo_sin_jugar")
	elif action == "likeit":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("te_gusta")
	elif action == "pawsong":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("tengo_cancion_paw_patrol")
	elif action == "sonicsong":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("tengo_cancion_sonic")
	elif action == "dulce":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dulce")
	elif action == "no_se":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_se")






	elif action == "gj1":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj3":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj7":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_te_escucho")
	elif action == "gj9":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action == "gj10":
		print(action)
		print(action)
		#pubEmotions.publish("angry")
		#pubSpeaker.publish("eso_no_se_hace")
	elif action == "gj11":
		print(action)
		print(action)
		#pubEmotions.publish("angry")
		#pubSpeaker.publish("no_hagas_eso")
	elif action == "gj12":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("tu_puedes")




	templateData = {
		'title' : 'Conversation Menu',
	}
	return render_template(template, **templateData)

##############################################
################ Emotions ###############
##############################################
@app.route("/AC/emotions/<action>")
def emotions(action):
	template = "largo_plazo/mainEmotions.html"
	if action == "howifeel":
		print(action)
		print(action)		#Abrazos
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_me_siento")
	elif action == "emotion":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("emociones")
	elif action == "andnow":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ahora_como_me_siento")
	elif action == "happy":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "ifeel_happy":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_siento_feliz")
	elif action == "ifeel_sad":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_siento_triste")
	elif action == "ifeel_angry":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_siento_enojado")
	elif action == "ifeel_surprise":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_siento_sorprendido")


	elif action == "gj1":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")
	elif action=="t1":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")






	templateData = {
		'title' : 'Emociones',
	}
	return render_template(template, **templateData)

##############################################
################ Operaciones ###############
##############################################
@app.route("/AC/maths/<action>")
def maths(action):
	template = "largo_plazo/mainMaths.html"
	if action == "count":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("contar")
	elif action == "explain":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cuenta_conmigo")
	elif action == "one":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("uno")
	elif action == "two":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dos")
	elif action == "tree":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("tres")
	elif action == "four":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cuatro")
	elif action == "five":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cinco")
	elif action == "six":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("seis")
	elif action == "seven":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("siete")
	elif action == "eight":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ocho")
	elif action == "nine":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nueve")
	elif action == "ten":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("diez")
	elif action == "sum":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sabes_sumar")
	elif action == "substraction":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sabes_restar")
	elif action == "howmuch":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cuanto_es")
	elif action == "plus":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mas")
	elif action == "less":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("menos")



	elif action == "happy":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		print(action)
		#pubEmotions.publish("neutral")


	elif action == "gj1":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")
	elif action=="t1":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")





	templateData = {
		'title' : 'Operaciones',
	}
	return render_template(template, **templateData)

##############################################
################ BodyParts ###############
###############################################
@app.route("/AC/BodyParts/<action>")
def Body(action):
	template = "largo_plazo/Bodyparts.html"

	if action == "sayBody":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Actividad_Partes_del_Cuerpo")
	elif action == "pointHead":
		print(action)
		print(action)
		#pubMovements.publish("pointHead")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_cabeza")
	elif action == "pointEyes":
		print(action)
		print(action)
		#pubMovements.publish("pointEyes")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mis_ojos")
	elif action == "pointNose":
		print(action)
		print(action)
		#pubMovements.publish("pointNose")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_nariz")
	elif action == "pointMouth":
		print(action)
		print(action)
		#pubMovements.publish("pointMouth")
		time.sleep(0.5)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_boca")

	elif action == "askHead":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_cabeza")
	elif action == "askEyes":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_ojos")
	elif action == "askNose":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_nariz")
	elif action == "askMouth":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_boca")
	elif action == "askFeet":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_pies")
	elif action == "askArms":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_brazos")
	elif action == "askStomatch":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_barriga")
	elif action == "askShoulders":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_hombros")

	elif action == "asktheirHead":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_cabeza")
	elif action == "asktheirEyes":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_ojos")
	elif action == "asktheirNose":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_nariz")
	elif action == "asktheirMouth":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_boca")
	elif action == "asktheirFeet":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_pies")
	elif action == "asktheirArms":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_brazos")
	elif action == "asktheirStomatch":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_barriga")
	elif action == "asktheirShoulders":
		print(action)
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_hombros")
	elif action == "asktheirKnees":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_tu_rodillas")
	elif action == "asktheireyebrows":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cejas")
	elif action == "asktheirhair":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cabello")
	elif action == "asktheirneck":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cuello")
	elif action == "asktheirfingers":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dedos")
	elif action == "asktheirback":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("espalda")
	elif action == "asktheirears":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("orejas")


##NAMES
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Daniel")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Dayana")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Julian_Camilo")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Juan_Esteban")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Martin")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Oscar")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Santiago")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Valery")
	elif action == "name10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yovan")
	elif action == "name11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Nicolas")
	elif action == "name12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Juliana")


	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")

	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")


	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")


	templateData = {
		'title' : 'BodyParts Menu',
	}
	return render_template(template, **templateData)


######################################
############### Atención Menu ################
######################################

@app.route("/L1")
def L1():
	templateData = {
		'title' : 'Nivel 1',
	}
	return render_template('largo_plazo/AttentionMenu.html', **templateData)

######################################
############### Imitación Física ################
######################################
@app.route("/ImitacionFisica")
def L5():
	templateData = {
		'title' : 'Nivel 1',
	}
	return render_template('largo_plazo/ImitacionFisica.html', **templateData)


#	

##############################################
################ LVL 1 Actions ###############
##############################################
@app.route("/L1/<action>")
def actionL1(action):
	if action == "FA":
		print(action)
		template = 'largo_plazo/level1Attention.html'
	elif action == "FI":
		print(action)
		template = 'largo_plazo/level1Instructions.html'
	elif action == "WMP":
		print(action)
		template = 'largo_plazo/level1Memory.html'
	elif action == "PI":
		print(action)
		template = 'largo_plazo/level1Physical.html'
	elif action == "VI":
		print(action)
		template = 'largo_plazo/level1Verbal.html'
	#elif action == "pinpon":
		#print(action)
		##pubSpeaker.publish("Pinpon")
		#template = 'level1.html'

	templateData = {
		'title' : 'Nivel 1',
	}
	return render_template(template, **templateData)

######################################################
################ LVL 1 Focal Attention ###############
######################################################
@app.route("/L1/FA/<action>")
def actionL1_FA(action):
	template = 'largo_plazo/level1Attention.html'

	if action == "plane":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_avion")
	elif action == "helicopter":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_helicoptero")
	elif action == "car":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_carro")
	elif action == "ball":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_pelota")
	elif action == "apple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_manzana")
	elif action == "sombrero":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sombrero")
	elif action == "banana":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_banano")

	elif action == "pera":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_pera")
	elif action == "frutilla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_frutilla")
	elif action == "limon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_limon")
	elif action == "naranja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_naranja")
	elif action == "zanahoria":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_zanahoria")
	elif action == "perro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_perro")
	elif action == "conejo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_conejo")
	elif action == "mono":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_mono")
	elif action == "tigre":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_tigre")
	elif action == "jirafa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_jirafa")
	elif action == "leon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_leon")
	elif action == "canguro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_canguro")
	elif action == "gato":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_gato")
	elif action == "oso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_oso")

	elif action == "vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vaso")
	elif action == "cepillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cepillo")
	elif action == "cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cepillo_dientes")
	elif action == "plato":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Plato")
	elif action == "tenedor":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tenedor")
	elif action == "cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cuchara")
	elif action == "basura":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Basura")
	elif action == "camisa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Camisa")
	elif action == "ojos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Ojos")
	elif action == "zapatos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Zapatos")
	elif action == "botones":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Botones")

	elif action == "underwear":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_calzoncillos")
	elif action == "shirt":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_camisa")
	elif action == "scrap":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_correa")
	elif action == "socks":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_medias")
	elif action == "pants":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_pantalon")
	elif action == "toiletpaper":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_papel")
	elif action == "sack":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_saco")


	elif action == "show_vaca":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_vaca")
	elif action == "show_caballo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_caballo")
	elif action == "show_chancho":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_chancho")
	elif action == "show_oveja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_oveja")
	elif action == "show_pollito":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_pollito")
	elif action == "show_leon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_leon")
	elif action == "show_mono":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_mono")
	elif action == "show_elefante":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_elefante")
	elif action == "show_serpiente":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_serpiente")
	elif action == "show_sapo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_sapo")

	elif action == "show_cabeza_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cabeza_nino")
	elif action == "show_brazos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_brazos_nino")
	elif action == "show_piernas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_piernas_nino")
	elif action == "show_manos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_manos_nino")
	elif action == "show_pies_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_pies_nino")

	elif action == "show_ojos_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_ojos_carapapa")
	elif action == "show_nariz_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_nariz_carapapa")
	elif action == "show_boca_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_boca_carapapa")
	elif action == "show_orejas_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_orejas_carapapa")
	elif action == "show_manos_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_manos_carapapa")


	elif action == "show_ojos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_ojos_nino")
	elif action == "show_boca_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_boca_nino")
	elif action == "show_nariz_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_nariz_nino")
	elif action == "show_orejas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_orejas_nino")
	elif action == "show_cejas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cejas_nino")

	elif action == "show_cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cepillo_dientes")
	elif action == "show_ducha":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_ducha")
	elif action == "show_secador_pelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_secador_pelo")
	elif action == "show_lavamanos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_lavamanos")
	elif action == "show_toalla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_toalla")
	elif action == "show_taza_bano":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_taza_bano")

	elif action == "show_refrigerador":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_refrigerador")
	elif action == "show_olla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_olla")
	elif action == "show_cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cuchara")
	elif action == "show_vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_vaso")
	elif action == "show_cuchillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cuchillo")

	elif action == "show_amarillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_amarillo")
	elif action == "show_azul":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_azul")
	elif action == "show_rojo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_rojo")
	elif action == "show_negro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_negro")
	elif action == "show_blanco":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_blanco")

	elif action == "show_verde":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_verde")
	elif action == "show_morado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_morado")
	elif action == "show_naranja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_naranjo")
	elif action == "show_cafe":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_cafe")
	elif action == "show_rosado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_rosado")


	elif action == "where_auto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_auto")
	elif action == "where_moto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_moto")
	elif action == "where_tren":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_tren")
	elif action == "where_bicicleta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_bicicleta")
	elif action == "where_ambulancia":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_ambulancia")

	elif action == "where_helicoptero":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_helicoptero")
	elif action == "where_avion":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_avion")
	elif action == "where_parapente":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_parapente")
	elif action == "where_globo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_globo")

	elif action == "show_mama":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_mama")
	elif action == "show_papa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_papa")
	elif action == "show_abuela":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_abuela")
	elif action == "show_abuelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_abuelo")
	elif action == "show_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_nino")
	elif action == "show_nina":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_nina")

	elif action == "which_huevito_triste":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cual_huevito_triste")
	elif action == "which_huevito_feliz":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cual_huevito_feliz")
	elif action == "which_huevito_enojado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cual_huevito_enojado")
	elif action == "which_huevito_preocupado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cual_huevito_preocupado")

	elif action == "sonido_vaca_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaca")
	elif action == "sonido_caballo_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_caballo")
	elif action == "sonido_chancho_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_chancho")
	elif action == "sonido_oveja_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_oveja")
	elif action == "sonido_pollito_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_pollito")
	elif action == "sonido_leon_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_leon")
	elif action == "sonido_mono_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_mono")
	elif action == "sonido_elefante_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_elefante")
	elif action == "sonido_serpiente_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_serpiente")
	elif action == "sonido_sapo_af":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_sapo")

	elif action == "sonido_cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cepillo_dientes")
	elif action == "sonido_ducha":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ducha")
	elif action == "sonido_secador_pelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_secador_pelo")
	elif action == "sonido_jabon_manos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_jabon")
	elif action == "sonido_taza_bano":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_taza_bano")

	elif action == "sonido_refrigerador":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_refrigerador")
	elif action == "sonido_estufa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_estufa")
	elif action == "sonido_cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchara")
	elif action == "sonido_vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaso")
	elif action == "sonido_cuchillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchillo")

	elif action == "sonido_auto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_auto")
	elif action == "sonido_moto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_moto")
	elif action == "sonido_tren":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_tren")
	elif action == "sonido_bicicleta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_bicicleta")
	elif action == "sonido_ambulancia":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ambulancia")

	elif action == "sonido_helicoptero":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_helicoptero")
	elif action == "sonido_avion":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_avion")


	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")


	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "lookAtMe":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")

	templateData = {
		'title' : 'Focal Attention',
	}
	return render_template(template, **templateData)

##########################################################
################ LVL 1 Follow Instructions ###############
##########################################################
@app.route("/L1/FI/<action>")
def actionL1_FI(action):
	template = 'largo_plazo/level1Instructions.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_n1_si")
	elif action == "traer":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Traelo")
	elif action == "trae":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae")

	elif action == "one":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("uno")
	elif action == "two":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dos")
	elif action == "tree":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("tres")
	elif action == "four":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cuatro")
	elif action == "five":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cinco")
	elif action == "six":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("seis")
	elif action == "seven":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("siete")
	elif action == "eight":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ocho")


	elif action == "animals":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("animales")
	elif action == "rings":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("aros")
	elif action == "fruits":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frutas")
	elif action == "balls":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pelotas")
	elif action == "transport":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("transporte")

	elif action == "please":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("porfavor")


	elif action == "trae_amarillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_amarillo")
	elif action == "trae_azul":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_azul")
	elif action == "trae_rojo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_rojo")
	elif action == "trae_negro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_negro")
	elif action == "trae_blanco":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_blanco")
	elif action == "trae_verde":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_verde")
	elif action == "trae_morado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_morado")
	elif action == "trae_naranja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_naranjo")
	elif action == "trae_cafe":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_cafe")
	elif action == "trae_rosado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_un_objeto_rosado")



	elif action == "lcow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_vaca")
	elif action == "lhorse":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_caballo")
	elif action == "lplane":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_avion")
	elif action == "lhelicopter":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_helicoptero")
	elif action == "lcar":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_carro")
	elif action == "lball":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_pelota")
	elif action == "lapple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("levanta_manzana")

	elif action == "mcow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_vaca")
	elif action == "mhorse":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_caballo")
	elif action == "mplane":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_avion")
	elif action == "mhelicopter":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_helicoptero")
	elif action == "mcar":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_carro")
	elif action == "mball":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_pelota")
	elif action == "mapple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mueve_manzana")

	elif action == "pcow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_vaca")
	elif action == "phorse":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_caballo")
	elif action == "ptable":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_mesa")
	elif action == "pchair":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_silla")
	elif action == "pplane":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_avion")
	elif action == "phelicopter":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_helicoptero")
	elif action == "pcar":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_carro")
	elif action == "pball":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_pelota")
	elif action == "papple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_manzana")
	elif action == "pred":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_rojo")
	elif action == "pgreen":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_verde")
	elif action == "pblue":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_azul")
	elif action == "pgray":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_gris")
	elif action == "porange":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_naranja")
	elif action == "ppink":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_rosado")
	elif action == "pviolet":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_morado")
	elif action == "pwhite":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("senala_blanco")

	elif action == "asa_cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_con_que_te_lavas_dientes")
	elif action == "asa_ducha":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_donde_te_banas")
	elif action == "asa_secador_pelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_con_que_se_seca_el_pelo")
	elif action == "asa_lavamanos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_donde_lavas_tus_manos")
	elif action == "asa_toalla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_con_que_te_secas")
	elif action == "asa_taza_bano":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_donde_haces_pipi")

	elif action == "asa_refrigerador":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_donde_guardamos_la_leche")
	elif action == "asa_olla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_en_que_cocina_mama")
	elif action == "asa_cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_con_que_tomamos_la_sopa")
	elif action == "asa_vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_que_usas_para_tomar_agua")
	elif action == "asa_cuchillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("asa_que_usamos_para_cortar_la_carne")



	elif action == "muestrameCabeza":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tu_cabeza")
	elif action == "muestrameBrazos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_brazos")
	elif action == "muestramePiernas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_piernas")
	elif action == "muestrameManos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_manos")
	elif action == "muestramePies":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_pies")

	elif action == "muestrameOjos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_ojos")
	elif action == "muestrameBoca":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tu_boca")
	elif action == "muestrameNariz":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tu_nariz")
	elif action == "muestrameOrejas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_orejas")
	elif action == "muestrameCejas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muestrame_tus_cejas")


	elif action == "cabezaCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_cabeza")
	elif action == "brazosCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_brazos")
	elif action == "piernasCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_piernas")
	elif action == "manosCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_manos")
	elif action == "piesCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_pies")

	elif action == "ojosCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_ojos")
	elif action == "bocaCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_boca")
	elif action == "narizCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_esta_mi_nariz")
	elif action == "cejasCASTOR":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("donde_estan_mis_cejas")




	elif action == "p1Pregunta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_cual_animal_hace")
	elif action == "p1Cow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_mu")
	elif action == "p1Dog":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_guau")
	elif action == "p1Cat":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_miau")
	elif action == "p1Duck":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_cuac")
	elif action == "p1Sheep":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_veee")
	elif action == "p1Pig":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cual_animal_hace_oing")
	elif action == "p1Pollito":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_pollito")
	elif action == "p1Caballo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_caballo")

	elif action == "p1Leon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_leon")
	elif action == "p1Mono":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_mono")
	elif action == "p1Elefante":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_elefante")
	elif action == "p1Serpiente":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_serpiente")
	elif action == "p1Sapo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_sapo")

	elif action == "p2Pregunta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_cual_es_el_mt_que suena")
	elif action == "sonido_auto_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_auto")
	elif action == "sonido_moto_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_moto")
	elif action == "sonido_tren_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_tren")
	elif action == "sonido_bicicleta_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_bicicleta")
	elif action == "sonido_ambulancia_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ambulancia") 

	elif action == "sonido_helicoptero_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_helicoptero")
	elif action == "sonido_avion_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_avion")
	elif action == "trae_el_mt_redondo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_el_mt_redondo")
	elif action == "pregunta_cual_es_amarillo_rojo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_cual_es_amarillo_rojo")

	elif action == "trae_mama_triste":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_mama_triste")
	elif action == "trae_papa_asustado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_papa_asustado")
	elif action == "trae_bebes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_bebes")
	elif action == "trae_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_nino")
	elif action == "trae_nina":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_nina")

	elif action == "trae_huevito_triste":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_huevito_triste")
	elif action == "toca_huevito_feliz":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_huevito_feliz")
	elif action == "trae_huevito_enojado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_huevito_enojado")
	elif action == "toca_huevito_preocupado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_huevito_preocupado")

	elif action == "sonido_cepillo_dientes_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cepillo_dientes")
	elif action == "sonido_ducha_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ducha")
	elif action == "sonido_secador_pelo_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_secador_pelo")
	elif action == "sonido_jabon_manos_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_jabon")
	elif action == "sonido_taza_bano_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_taza_bano")

	elif action == "sonido_refrigerador_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_refrigerador")
	elif action == "sonido_estufa_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_estufa")
	elif action == "sonido_cuchara_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchara")
	elif action == "sonido_vaso_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaso")
	elif action == "sonido_cuchillo_fi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchillo")


	
	elif action == "phrase17":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_hace_vaca")
	elif action == "phrase18":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_hace_perro")
	elif action == "phrase19":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_hace_gato")
	elif action == "phrase20":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("como_hace_oveja")
	elif action == "phrase21":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_hace_pato")
	elif action == "phrase22":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Como_hace_tren")
	elif action == "phrase26":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ambulancia")
	elif action == "phrase27":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("carros")


	elif action == "phrase23":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Camina_como_cangrejo")
	elif action == "phrase24":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Has_como_gorila")
	elif action == "phrase25":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Salta_como_sapo")



	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
###Nombres
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Follow Instructions',
	}
	return render_template(template, **templateData)

###################################################################
################ LVL 1 Working Memory and Procedure ###############
###################################################################
@app.route("/L1/WMP/<action>")
def actionL1_WMP(action):
	template = 'largo_plazo/level1Memory.html'
	if action == "cow":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_vaca")
	elif action == "llevar":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("llevalo")
	elif action == "explain1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion1_n1_mt")
	elif action == "horse":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_caballo")
	elif action == "plane":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_avion")
	elif action == "helicopter":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_helicoptero")
	elif action == "car":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_carro")
	elif action == "ball":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_pelota")
	elif action == "apple":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_manzana")
	elif action == "banana":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_banano")
	elif action == "pera":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_pera")
	elif action == "frutilla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_frutilla")
	elif action == "limon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_limon")
	elif action == "naranja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_naranja")
	elif action == "zanahoria":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_zanahoria")
	elif action == "perro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_perro")
	elif action == "conejo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_conejo")
	elif action == "mono":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_mono")
	elif action == "tigre":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_tigre")
	elif action == "leon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_leon")
	elif action == "jirafa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_jirafa")
	elif action == "canguro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_canguro")
	elif action == "gato":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_gato")
	elif action == "oso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_oso")



	elif action == "cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_cepillo_dientes")
	elif action == "cepillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_cepillo")
	elif action == "cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_cuchara")
	elif action == "tenedor":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_tenedor")
	elif action == "vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_vaso")
	elif action == "plato":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Donde_encontraste_plato")


	elif action == "pregunta_donde_encontraste":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_encontraste")
	elif action == "el_chancho":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_chancho")
	elif action == "la_oveja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_oveja")
	elif action == "el_pollito":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_pollito")

	elif action == "el_leon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_leon")
	elif action == "el_mono":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_mono")
	elif action == "el_elefante":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_elefante")
	elif action == "la_serpiente":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_serpiente")
	elif action == "el_sapo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_sapo")

	elif action == "dv_cabeza_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_cabeza_nino")
	elif action == "dv_brazos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_brazos_nino")
	elif action == "dv_piernas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_piernas_nino")
	elif action == "dv_manos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_manos_nino")
	elif action == "dv_pies_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_pies_nino")

	elif action == "dv_ojos_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_ojos_carapapa")
	elif action == "dv_nariz_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_nariz_carapapa")
	elif action == "dv_boca_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_boca_carapapa")
	elif action == "dv_orejas_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_orejas_carapapa")
	elif action == "dv_manos_carapapa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_manos_carapapa")

	elif action == "dv_ojos_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_ojos_nino")
	elif action == "dv_boca_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_boca_nino")
	elif action == "dv_nariz_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_nariz_nino")
	elif action == "dv_orejas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_orejas_nino")
	elif action == "dv_cejas_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_van_cejas_nino")

	elif action == "dv_cepillo_dientes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_cepillo_dientes")
	elif action == "dv_ducha":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_ducha")
	elif action == "dv_secador_pelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_secador_pelo")
	elif action == "dv_lavamanos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_lavamanos")
	elif action == "dv_toalla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_toalla")
	elif action == "dv_taza_bano":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_taza_bano")

	elif action == "dv_refrigerador":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_refrigerador")
	elif action == "dv_olla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_olla")
	elif action == "dv_cuchara":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_cuchara")
	elif action == "dv_vaso":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_vaso")
	elif action == "dv_cuchillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_cuchillo")

	elif action == "dv_amarillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_amarillo")
	elif action == "dv_azul":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_azul")
	elif action == "dv_rojo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_rojo")
	elif action == "dv_negro":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_negro")
	elif action == "dv_blanco":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_blanco")

	elif action == "dv_verde":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_verde")
	elif action == "dv_morado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_morado")
	elif action == "dv_naranja":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_naranjo")
	elif action == "dv_cafe":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_cafe")
	elif action == "dv_rosado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_rosado")

	elif action == "dv_auto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_auto")
	elif action == "dv_moto":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_moto")
	elif action == "dv_tren":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_tren")
	elif action == "dv_bicicleta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_bicicleta")
	elif action == "dv_ambulancia":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_ambulancia")

	elif action == "dv_helicoptero":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_helicoptero")
	elif action == "dv_avion":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_avion")
	elif action == "dv_parapente":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_parapente")
	elif action == "dv_globo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_globo")

	elif action == "dv_mama":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_mama")
	elif action == "dv_papa":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_papa")
	elif action == "dv_abuela":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_abuela")
	elif action == "dv_abuelo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_abuelo")
	elif action == "dv_nino":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_nino")	   
	elif action == "dv_nina":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_estaba_nina")

	elif action == "dv_huevito_triste":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_huevito_triste")
	elif action == "dv_huevito_feliz":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_huevito_feliz")
	elif action == "dv_huevito_enojado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_huevito_enojado")		  
	elif action == "dv_huevito_preocupado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_donde_va_huevito_preocupado")


	elif action == "sonido_vaca_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaca")
	elif action == "sonido_chancho_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_chancho")
	elif action == "sonido_oveja_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_oveja")
	elif action == "sonido_caballo_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_caballo")
	elif action == "sonido_pollito_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_pollito")

	elif action == "sonido_leon_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_leon")
	elif action == "sonido_mono_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_mono")
	elif action == "sonido_elefante_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_elefante")
	elif action == "sonido_serpiente_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_serpiente")
	elif action == "sonido_sapo_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_sapo")

	elif action == "sonido_cepillo_dientes_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cepillo_dientes")
	elif action == "sonido_ducha_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ducha")
	elif action == "sonido_secador_pelo_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_secador_pelo")
	elif action == "sonido_jabon_manos_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_jabon")
	elif action == "sonido_taza_bano_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_taza_bano")

	elif action == "sonido_refrigerador_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_refrigerador")
	elif action == "sonido_estufa_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_estufa")
	elif action == "sonido_cuchara_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchara")
	elif action == "sonido_vaso_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaso")
	elif action == "sonido_cuchillo_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchillo")

	elif action == "sonido_auto_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_auto")
	elif action == "sonido_moto_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_moto")
	elif action == "sonido_tren_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_tren")
	elif action == "sonido_bicicleta_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_bicicleta")
	elif action == "sonido_ambulancia_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ambulancia")

	elif action == "sonido_helicoptero_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_helicoptero")
	elif action == "sonido_avion_m":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_avion")


	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
#Nombre
	if action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)


#########################################################
################ LVL 1 Physical Imitation ###############
#########################################################
@app.route("/L1/PI/<action>")
def actionL1_PI(action):
	template = 'largo_plazo/level1Physical.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_nv1_if")
	elif action == "explain_2_physical":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("imita_los_movimientos_Priscilla")


	elif action == "rArm1":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl1Movement1")
	elif action == "rArm2":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl1Movement2")
	elif action == "rArm3":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("rightShoulderP")
	elif action == "lArm1":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl1Movement3")
	elif action == "lArm2":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl1Movement4")
	elif action == "lArm3":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("leftShoulderP")
	elif action == "head1":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("rightHead")
	elif action == "head2":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("leftHead")


	elif action == "sonido_pollito_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_pollito")
	elif action == "sonido_leon_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_leon")
	elif action == "sonido_mono_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_mono")
	elif action == "sonido_elefante_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_elefante")
	elif action == "sonido_serpiente_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_serpiente")
	elif action == "sonido_sapo_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_sapo")

	elif action == "cabeza_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cabeza")
	elif action == "brazos_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_brazos")
	elif action == "piernas_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_piernas")
	elif action == "manos_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_manos")
	elif action == "pies_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_pies")

	elif action == "ojos_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_ojos")
	elif action == "boca_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_boca")
	elif action == "nariz_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_nariz")
	elif action == "orejas_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_orejas")
	elif action == "cejas_l1p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cejas")

	elif action == "sonido_cepillo_dientes_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cepillo_dientes")
	elif action == "sonido_ducha_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_ducha")
	elif action == "sonido_secador_pelo_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_secador_pelo")
	elif action == "sonido_jabon_manos_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_jabon")
	elif action == "sonido_taza_bano_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_taza_bano")

	elif action == "sonido_refrigerador_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_refrigerador")
	elif action == "sonido_estufa_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_estufa")
	elif action == "sonido_cuchara_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchara")
	elif action == "sonido_vaso_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_vaso")
	elif action == "sonido_cuchillo_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_cuchillo")

	elif action == "sonido_helicoptero_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_helicoptero")
	elif action == "sonido_avion_p":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sonido_avion")

	elif action == "imita_huevito_azul":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("imita_huevito_azul")
	elif action == "imita_huevito_amarillo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("imita_huevito_amarillo")
	elif action == "imita_huevito_rojo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("imita_huevito_rojo")
	elif action == "imita_huevito_verde":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("imita_huevito_verde")


	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
##Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	templateData = {
		'title' : 'Physical Imitation',
	}
	return render_template(template, **templateData)


#######################################################
################ LVL 1 Verbal Imitation ###############
#######################################################
@app.route("/L1/VI/<action>")
def actionL1_VI(action):
	template = 'largo_plazo/level1Verbal.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("repite_despues_de_mi")
	elif action == "escribem":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mayuscula")
	elif action == "escribem2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("minuscula")

	elif action == "phrase1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action == "phrase2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("rojo")
	elif action == "phrase3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("azul")
	elif action == "phrase4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("amarillo")
	elif action == "phrase5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("verde")
	elif action == "phrase6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("naranja")
	elif action == "phrase7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("morado")
	elif action == "phrase8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mama")
	elif action == "phrase9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("papa")
	elif action == "phrase10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("casa")
	elif action == "phrase11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("libro")
	elif action == "phrase12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("lapiz")
	elif action == "phrase13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("plato")
	elif action == "phrase14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avion")
	elif action == "phrase15":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("tren")
	elif action == "phrase16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("carro")
	elif action == "phrase17":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("agua")
	elif action == "phrase18":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("camisa")
	elif action == "phrase19":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cepillo")
	elif action == "phrase20":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("chaqueta")
	elif action == "phrase21":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("elefante")
	elif action == "phrase22":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("galleta")
	elif action == "phrase23":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jabon")
	elif action == "phrase24":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("limon")
	elif action == "phrase25":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mango")
	elif action == "phrase26":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pantalon")
	elif action == "phrase27":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pescado")
	elif action == "phrase28":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("shampoo")
	elif action == "phrase29":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sopa")


	elif action == "vaca_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_vaca")
	elif action == "caballo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_caballo")
	elif action == "chancho_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_chancho")
	elif action == "oveja_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_oveja")
	elif action == "pollito_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_pollito")

	elif action == "el_leon_vi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_leon")
	elif action == "el_mono_vi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_mono")
	elif action == "el_elefante_vi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_elefante")
	elif action == "la_serpiente_vi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_serpiente")
	elif action == "el_sapo_vi":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_sapo")
	
	elif action == "cabeza_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cabeza")
	elif action == "brazos_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_brazos")
	elif action == "piernas_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_piernas")
	elif action == "manos_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_manos")
	elif action == "pies_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_pies")

	elif action == "ojos_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_ojos")
	elif action == "boca_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_boca")
	elif action == "nariz_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_nariz")
	elif action == "orejas_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_orejas")
	elif action == "cejas_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cejas")

	elif action == "cepillo_dientes_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cepillo_dientes")
	elif action == "ducha_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_ducha")
	elif action == "secador_pelo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_secador_pelo")
	elif action == "jabon_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_jabon")
	elif action == "lavamanos_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_lavamanos")
	elif action == "toalla_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_toalla")
	elif action == "taza_bano_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_taza_bano")

	elif action == "refrigerador_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_refrigerador")
	elif action == "olla_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_olla")
	elif action == "cuchara_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cuchara")
	elif action == "vaso_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_vaso")
	elif action == "cuchillo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cuchillo")

	elif action == "amarillo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_amarillo")
	elif action == "azul_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_azul")
	elif action == "rojo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_rojo")
	elif action == "negro_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_negro")
	elif action == "blanco_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_blanco")
	elif action == "verde_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_verde")
	elif action == "morado_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_morado")
	elif action == "naranja_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_naranjo")
	elif action == "cafe_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_cafe")
	elif action == "rosado_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_rosado")

	elif action == "auto_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_auto")
	elif action == "moto_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_moto")
	elif action == "tren_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_tren")
	elif action == "bicicleta_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_bicicleta")
	elif action == "ambulancia_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_ambulancia")

	elif action == "helicoptero_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_helicoptero")
	elif action == "avion_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_avion")
	elif action == "parapente_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_parapente")
	elif action == "globo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_globo")

	elif action == "mama_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_mama")
	elif action == "papa_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_papa")
	elif action == "abuela_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_abuela")
	elif action == "abuelo_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_abuelo")
	elif action == "nino_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_nino")
	elif action == "nina_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_nina")

	elif action == "triste_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_triste")
	elif action == "feliz_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_feliz")
	elif action == "enojado_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_enojado")
	elif action == "preocupado_l1v":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("palabra_preocupado")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("una_vez_mas")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Verbal Imitation',
	}
	return render_template(template, **templateData)

######################################
############### Imitación Verbal Menu ################
######################################

@app.route("/L2")
def L2():
	templateData = {
		'title' : 'Nivel 2',
	}
	return render_template('largo_plazo/VerbalMenu.html', **templateData)

##############################################
################ LVL 2 Actions ###############
##############################################
@app.route("/L2/<action>")
def actionL2(action):
	
	if action == "FI_FA":
		print(action)
		template = 'largo_plazo/level2IaA.html'
	elif action == "WMP":
		print(action)
		template = 'largo_plazo/level2Memory.html'
	elif action == "PI":
		print(action)
		template = 'largo_plazo/level2Physical.html'
	elif action == "VI":
		print(action)
		template = 'largo_plazo/level2Verbal.html'

	templateData = {
		'title' : 'Nivel 2',
	}
	return render_template(template, **templateData)

##############################################################################
################ LVL 2 Follow Instructions and Focal Attention ###############
##############################################################################
@app.route("/L2/FI_FA/<action>")
def actionL2_FI_FA(action):
	template = 'largo_plazo/level2IaA.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sigue_indicaciones_cancion")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "round1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Cabeza_hombros_rodillas_pies")
	elif action == "round2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("partes_del_cuerpo")
	elif action == "round3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si_estas_feliz_y_lo_sabes")
	elif action == "round4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Chuchuwa")
	elif action == "round5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Brinca_y_para")
	elif action == "round6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baile_animales")
	elif action == "round7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mueve_cuerpo_corto")
	elif action == "round8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baile_gorila")
	elif action == "round9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Soy_una_taza")
	elif action == "round10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Josefina_la_gallina")
	elif action == "round11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Saco_la_manita")
	elif action == "round12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_osito_esta_enojado")
	elif action == "round13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_baile_del_sapito")
	elif action == "round14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Congelao_Cachureos")


	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	templateData = {
		'title' : 'Follow Instrucction and Focal Attention',
	}
	return render_template(template, **templateData)


###########################################################################
################ LVL 2 Working Memory and Procedure #######################
###########################################################################
@app.route("/L2/WMP/<action>")
def actionL2_WMP(action):
	template = 'largo_plazo/level2Memory.html'
	if action == "explain1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_escuchar_cancion")
	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_responder_preguntas")
	elif action == "attention":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("tienes_que_estar_atento")
	elif action == "ready":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_estas_listo")
	elif action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("genial_iniciemos")


	elif action == "round1":
		print(action)
		template = 'largo_plazo/level2Memory1.html'
	elif action == "round2":
		print(action)
		template = 'largo_plazo/level2Memory2.html'
	elif action == "round3":
		print(action)
		template = 'largo_plazo/level2Memory3.html'
	elif action == "round4":
		print(action)
		template = 'largo_plazo/level2Memory4.html'
	elif action == "round5":
		print(action)
		template = 'largo_plazo/level2Memory5.html'
	elif action == "round6":
		print(action)
		template = 'largo_plazo/level2Memory6.html'
	elif action == "round7":
		print(action)
		template = 'largo_plazo/level2Memory7.html'
	elif action == "round8":
		print(action)
		template = 'largo_plazo/level2Memory8.html'
	elif action == "round9":
		print(action)
		template = 'largo_plazo/level2Memory9.html'
	elif action == "round10":
		print(action)
		template = 'largo_plazo/level2Memory10.html'
	elif action == "round11":
		print(action)
		template = 'largo_plazo/level2Memory11.html'
	elif action == "round12":
		print(action)
		template = 'largo_plazo/level2Memory12.html'
	elif action == "round13":
		print(action)
		template = 'largo_plazo/level2Memory13.html'
	elif action == "round14":
		print(action)
		template = 'largo_plazo/level2Memory14.html'
	elif action == "round15":
		print(action)	
		template = 'largo_plazo/level2Memory15.html'
	elif action == "round16":
		print(action)	
		template = 'largo_plazo/level2Memory16.html'
	elif action == "round17":
		print(action)	
		template = 'largo_plazo/level2Memory17.html'

	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 1 ###############
###########################################################################
@app.route("/L2/WMP/round1/<action>")
def actionL2_WMP1(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vocales")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_vocales_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_vocales_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_ronda_vocales")
		#pubSpeaker.publish("Vocales_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory1.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 1',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 2 ###############
###########################################################################
@app.route("/L2/WMP/round2/<action>")
def actionL2_WMP2(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_colores_voy_a_decir")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")
	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Memory2.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 2',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 3 ###############
###########################################################################
@app.route("/L2/WMP/round3/<action>")
def actionL2_WMP3(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_medios_de_transporte")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_transporte_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_transporte_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_transporte_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
	template = 'largo_plazo/level2Memory3.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 3',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 4 ###############
###########################################################################

@app.route("/L2/WMP/round4/<action>")
def actionL2_WMP4(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Un_elefante")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Elefante_1")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Elefante_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory4.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 4',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 5 ###############
###########################################################################

@app.route("/L2/WMP/round5/<action>")
def actionL2_WMP5(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("A_mi_burro")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Burro_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Burro_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Burro_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory5.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 5',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 6 ###############
###########################################################################

@app.route("/L2/WMP/round6/<action>")
def actionL2_WMP6(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("La_vaca_Lola")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vaca_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vaca_2")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory6.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 6',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 7 ###############
###########################################################################

@app.route("/L2/WMP/round7/<action>")
def actionL2_WMP7(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Dias_semana")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Semana_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Semana_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Semana_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory7.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 7',
	}
	return render_template(template, **templateData)
###########################################################################
################ LVL 2 Working Memory and Procedure Round 8 ###############
###########################################################################
@app.route("/L2/WMP/round8/<action>")
def actionL2_WMP8(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Colores_2")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores2_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores2_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_colores2_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory8.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 8',
	}
	return render_template(template, **templateData)
###########################################################################
################ LVL 2 Working Memory and Procedure Round 9 ###############
###########################################################################
@app.route("/L2/WMP/round9/<action>")
def actionL2_WMP9(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Numeros")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_numeros_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_numeros_2_1")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_numeros_3_1")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory9.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 9',
	}
	return render_template(template, **templateData)
###########################################################################
################ LVL 2 Working Memory and Procedure Round 10 ###############
###########################################################################
@app.route("/L2/WMP/round10/<action>")
def actionL2_WMP10(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Meses")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_meses_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_meses_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_meses_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'level2Memory10.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 10',
	}
	return render_template(template, **templateData)


###########################################################################
################ LVL 2 Working Memory and Procedure Round 11 ###############
###########################################################################
@app.route("/L2/WMP/round11/<action>")
def actionL2_WMP11(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sammy_heladero")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_sammy_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_sammy_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_sammy_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory11.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 11',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 12 ###############
###########################################################################
@app.route("/L2/WMP/round12/<action>")
def actionL2_WMP12(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Figuras_Geometricas_Perro_Chocolo")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_figuras_geometricas")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_figuras_geometricas")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_figuras_geometricas")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'level2Memory12.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 12',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 13 ###############
###########################################################################
@app.route("/L2/WMP/round13/<action>")
def actionL2_WMP13(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_Hipopotamo")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_mi_hipopotamo")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_mi_hipopotamo")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_mi_hipopotamo")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory13.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 13',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 14 ###############
###########################################################################
@app.route("/L2/WMP/round14/<action>")
def actionL2_WMP14(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pin_Pon")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_pin_pon")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_pin_pon")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_pin_pon")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory14.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 14',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 15 ###############
###########################################################################
@app.route("/L2/WMP/round15/<action>")
def actionL2_WMP15(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_auto_de_papa")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_el_auto_de_papa")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_el_auto_de_papa")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_el_auto_de_papa")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory15.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 15',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Working Memory and Procedure Round 16 ###############
###########################################################################
@app.route("/L2/WMP/round16/<action>")
def actionL2_WMP16(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Colores") 
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_colores")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_colores")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_colores")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory16.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 16',
	}
	return render_template(template, **templateData)


###########################################################################
################ LVL 2 Working Memory and Procedure Round 17 ###############
###########################################################################
@app.route("/L2/WMP/round17/<action>")
def actionL2_WMP17(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Sentimientos")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_sentimientos")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_sentimientos")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_sentimientos")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	template = 'largo_plazo/level2Memory17.html'
	templateData = {
		'title' : 'Working Memory and Procedure Round 17',
	}
	return render_template(template, **templateData)


#########################################################
################ LVL 2 Physical Imitation ###############
#########################################################
@app.route("/L2/PI/<action>")
def actionL2_PI(action):
	template = 'largo_plazo/level2Physical.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_nv2_if")
	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Aerobicos")
	elif action == "explain3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explain_physical_lv2")

	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_bailar_cancion_fav")
	elif action == "dancePriscilla":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muevete_como_priscilla")
	

	


	elif action == "song1":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_pop")
	elif action == "song2":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_electronica")
	elif action == "song3":
		print(action)
		#pubMovements.publish("dance2")
		#pubSpeaker.publish("pista_mapale")
	elif action == "song4":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("pista_de_salsa")
	elif action == "song5":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("pista_de_merengue")
	elif action == "song6":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_Reggaeton_1")
	elif action == "song7":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_llanera")
	elif action == "song8":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_aerobicos")
	elif action == "song9":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Cancion_paw_patrol")
	elif action == "song10":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Cancion_sonic")
	elif action == "song11":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_cumbia_monstruo_laguna")
	elif action == "song12":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_bate_con_la_cucharita")
	elif action == "song13":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_Cumbia")
	elif action == "song14":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("El_baile_de_Chocolo")
	elif action == "song15":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Medios_de_transporte_Joy")
	elif action == "song16":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Pista_echa_pa_alla")
	elif action == "song17":
		print(action)
		#pubMovements.publish("dance")
		#pubSpeaker.publish("Soy_una_taza")








	elif action == "movement1":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl2Movement1")
	elif action == "movement2":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl2Movement2")
	elif action == "movement3":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl2Movement3")
	elif action == "movement4":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl2Movement4")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

   
	templateData = {
		'title' : 'Physical Imitation',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation #######################
###########################################################################
@app.route("/L2/VI/<action>")
def actionL2_VI(action):
	template = 'largo_plazo/level2Verbal.html'
	if action == "explain1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_escuchar_cancion")
	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_responder_preguntas")
	elif action == "explain3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("repite_despues_de_mi")
	elif action == "round1":
		print(action)
		template = 'largo_plazo/level2Verbal1.html'
	elif action == "round2":
		print(action)
		template = 'largo_plazo/level2Verbal2.html'
	elif action == "round3":
		print(action)
		template = 'largo_plazo/level2Verbal3.html'
	elif action == "round4":
		print(action)
		template = 'largo_plazo/level2Verbal4.html'
	elif action == "round5":
		print(action)
		template = 'largo_plazo/level2Verbal5.html'
	elif action == "round6":
		print(action)
		template = 'largo_plazo/level2Verbal6.html'
	elif action == "round7":
		print(action)
		template = 'largo_plazo/level2Verbal7.html'
	elif action == "round8":
		print(action)
		template = 'largo_plazo/level2Verbal8.html'
	##Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	elif action == "polisilabica_cabeza":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_cabeza")

	elif action == "polisilabica_estomago":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_estomago")

	elif action == "polisilabica_garganta":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_garganta")

	elif action == "polisilabica_musculos":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_musculos")

	elif action == "polisilabica_corazon":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_corazon")


	elif action == "polisilabica_dieciseis":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_dieciseis")

	elif action == "polisilabica_diecisiete":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_diecisiete")

	elif action == "polisilabica_dieciocho":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_dieciocho")

	elif action == "polisilabica_diecinueve":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_diecinueve")


	elif action == "polisilabica_triangulo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_triangulo")

	elif action == "polisilabica_cuadrado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_cuadrado")

	elif action == "polisilabica_rectangulo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_rectangulo")

	elif action == "polisilabica_rombo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_rombo")

	elif action == "polisilabica_circulo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_circulo")


	elif action == "polisilabica_hipopotamo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_hipopotamo")

	elif action == "polisilabica_zarigueya":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_zarigueya")

	elif action == "polisilabica_saltamontes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_saltamontes")

	elif action == "polisilabica_murcielago":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_murcielago")

	elif action == "polisilabica_rinoceronte":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_rinoceronte")


	elif action == "polisilabica_miercoles":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_miercoles")

	elif action == "polisilabica_jueves":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_jueves")

	elif action == "polisilabica_sabado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_sabado")

	elif action == "polisilabica_domingo":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_domingo")


	elif action == "polisilabica_morado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_morado")

	elif action == "polisilabica_fucsia":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_fucsia")

	elif action == "polisilabica_dorado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_dorado")

	elif action == "polisilabica_plateado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_plateado")


	elif action == "polisilabica_sorprendido":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_sorprendido")

	elif action == "polisilabica_angustiado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_angustiado")

	elif action == "polisilabica_preocupado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_preocupado")

	elif action == "polisilabica_emocionado":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("polisilabica_emocionado")



	elif action == "pregunta_que_son_las_palabras":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_que_son_las_palabras")

	elif action == "tu_puedes":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("tu_puedes")

	elif action == "intentamos_otra_palabra":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("intentamos_otra_palabra")

	elif action == "una_vez_mas":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("una_vez_mas")

	elif action == "ahora_dilo_mas_fuerte":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ahora_dilo_mas_fuerte")

	elif action == "ahora_dilo_mas_bajito":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ahora_dilo_mas_bajito")

	elif action == "ahora_mas_rapido":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ahora_mas_rapido")

	
	
	



	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")

	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")

	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")

	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")

	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")

	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")

	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")

	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")

	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")




	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")

	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")

	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")

	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")

	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")

	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")

	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")

	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")

	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")

	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")

	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")

	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")

	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")

	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")

	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")


	elif action=="t1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("todo_esta_bien")

	elif action=="t2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no_pasa_nada")

	elif action=="t3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("no")

	elif action=="t4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mirame")

	elif action=="t5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_grites")

	elif action=="t6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("No_llores")

	elif action=="t7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("si")

	elif action=="t8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Gracias")

	elif action=="t9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("alegra_escuchar")

	elif action=="t10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Se_dice_porfavor")

	


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")

	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")

	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")

	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")	



	template = template

	templateData = {
		'title' : 'Verbal Imitation 2',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 1 ###########################
###########################################################################
@app.route("/L2/VI/round1/<action>")
def actionL2_VI1(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_marcha_de_mi_tia_clementina")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_tia_clementina_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_tia_clementina_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_tia_clementina_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal1.html'
	templateData = {
		'title' : 'Verbal Imitation Round 1',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 2 ###########################
###########################################################################
@app.route("/L2/VI/round2/<action>")
def actionL2_VI2(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_sonido_de_los_animales")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_animales_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_animales_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_animales_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal2.html'
	templateData = {
		'title' : 'Verbal Imitation Round 2',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 3 ###########################
###########################################################################
@app.route("/L2/VI/round3/<action>")
def actionL2_VI3(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Los_pollitos")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_los_pollitos_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_los_pollitos_2")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal3.html'
	templateData = {
		'title' : 'Verbal Imitation Round 3',
	}
	return render_template(template, **templateData)
###########################################################################
################ LVL 2 Verbal Imitation Round 4 ###########################
###########################################################################
@app.route("/L2/VI/round4/<action>")
def actionL2_VI4(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pollito_pio")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_pollitopio_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_pollitopio_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta_pollitopio_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal4.html'
	templateData = {
		'title' : 'Verbal Imitation Round 4',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 5 ###########################
###########################################################################
@app.route("/L2/VI/round5/<action>")
def actionL2_VI5(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Las_ruedas_del_autobus")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_ruedas_autobus")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_ruedas_autobus")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_ruedas_autobus")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal5.html'
	templateData = {
		'title' : 'Verbal Imitation Round 5',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 6 ###########################
###########################################################################
@app.route("/L2/VI/round6/<action>")
def actionL2_VI6(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("La_risa_de_las_vocales")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_risa_vocales")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_risa_vocales")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_risa_vocales")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal6.html'
	templateData = {
		'title' : 'Verbal Imitation Round 6',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 7 ###########################
###########################################################################
@app.route("/L2/VI/round7/<action>")
def actionL2_VI7(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mi_cuerpo_hace_musica")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_mi_cuerpo_hace_musica")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_mi_cuerpo_hace_musica")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_mi_cuerpo_hace_musica")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal7.html'
	templateData = {
		'title' : 'Verbal Imitation Round 7',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 2 Verbal Imitation Round 8 ###########################
###########################################################################
@app.route("/L2/VI/round8/<action>")
def actionL2_VI8(action):
	if action == "start":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Viaja_por_el_mundo")
	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "dance":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")


	elif action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta1_viaja_por_el_mundo")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta2_viaja_por_el_mundo")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Pregunta3_viaja_por_el_mundo")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")
	elif action == "gj9":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("bailaste_bien")



	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level2Verbal8.html'
	templateData = {
		'title' : 'Verbal Imitation Round 8',
	}
	return render_template(template, **templateData)

######################################
############### Memory Menu ################
######################################

@app.route("/L3")
def L3():
	templateData = {
		'title' : 'Nivel 3',
	}
	return render_template('largo_plazo/MemoryMenu.html', **templateData)

##############################################
################ LVL 3 Actions ###############
##############################################
@app.route("/L3/<action>")
def actionL3(action):
	if action == "FI_FA":
		print(action)
		template = 'largo_plazo/level3IaA.html'
	elif action == "WMP":
		print(action)
		template = 'largo_plazo/level3Memory.html'
	elif action == "PI":
		print(action)
		template = 'largo_plazo/level3Physical.html'
	elif action == "VI":
		print(action)
		template = 'largo_plazo/level3Verbal.html'

	templateData = {
		'title' : 'Nivel 3',
	}
	return render_template(template, **templateData)

##############################################################################
################ LVL 3 Follow Instructions and Focal Attention ###############
##############################################################################
@app.route("/L3/FI_FA/<action>")
def actionL3_FI_FA(action):
	template = 'largo_plazo/level3IaA.html'
	if action == "songBattle":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_batalla_del_calentamiento")
	elif action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Seguir_indicaciones_sargento")


	elif action == "indication2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("dame_la_mano")
	elif action == "indication3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("salta")
	elif action == "indication4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_mi_cabeza")
	elif action == "indication5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_mis_pies")
	elif action == "indication6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_el_carro")
	elif action == "indication7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_la_oveja")
	elif action == "indication8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_la_vaca")
	elif action == "indication14a":
		print(action)
		#pubMovements.publish("talk_")
		#pubSpeaker.publish("choca_los_cinco")
	elif action == "indication13a":
		print(action)
		#pubMovements.publish("neutral")


	elif action == "indication9":
		print(action)
		#pubMovements.publish("highfive")
	elif action == "indication10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Aplaude_2")
	elif action == "indication11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Una_vuelta")
	elif action == "indication12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tocar_botones")
	elif action == "indication13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("agachar")
	elif action == "indication14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_asombro")
	elif action == "indication15":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_enojo")
	elif action == "indication16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_felicidad")
	elif action == "indication17":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_miedo")
	elif action == "indication18":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cara_tristeza")
	elif action == "indication19":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_boca")
	elif action == "indication20":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_codos")
	elif action == "indication21":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_cola")
	elif action == "indication22":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_nariz")
	elif action == "indication23":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_pies")
	elif action == "indication24":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avion_izquierda")
	elif action == "indication25":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mano_derecha")
	elif action == "indication26":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("mano_izquierda")
	elif action == "indication27":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("manzana_derecha")
	elif action == "indication28":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nariz_derecha")
	elif action == "indication29":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nariz_izquierda")
	elif action == "indication30":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pie_derecho_robot")
	elif action == "indication31":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pie_izquierdo_robot")
	elif action == "indication33":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("vaca_izquierda")

	elif action == "indication34":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_rojo")
	elif action == "indication35":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_verde")
	elif action == "indication36":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_amarillo")
	elif action == "indication37":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_blanco")
	elif action == "indication38":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_legos_rosado")
	elif action == "indication39":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_carapapa")
	elif action == "indication40":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_gatobotas")
	elif action == "indication41":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_auto")
	elif action == "indication42":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_caballo")
	elif action == "indication43":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_un_elefante")
	elif action == "indication44":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_tres_lapices")
	elif action == "indication45":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("busca_dos_objetos_redondos")
	elif action == "indication46":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("toca_un_objeto_rectangular")
	elif action == "indication47":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("trae_dos_objetos_rojo")
	elif action == "indication48":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("corre_puerta_vuelve")
	elif action == "indication49":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("aplaude_cinco")
	elif action == "indication50":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("choca_cinco_Priscilla")
	elif action == "indication51":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("da_dos_vueltas")
	elif action == "indication52":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("salta_en_un_pie")
	elif action == "indication53":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("saca_la_lengua")
	elif action == "indication54":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("di_tu_nombre_lengua_afuera")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##NAMES
	if action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")
	

	
	templateData = {
		'title' : 'Follow Instrucction and Focal Attention',
	}
	return render_template(template, **templateData)


###################################################################
################ LVL 3 Working Memory and Procedure ###############
###################################################################
@app.route("/L3/WMP/<action>")
def actionL3_WMP(action):
	template = 'largo_plazo/level3Memory.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Completar_frase")
	elif action == "songBattle":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_batalla_del_calentamiento")

	elif action == "phrase1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_cielo_es_de_color")
	elif action == "phrase2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("El_tren_hace")

	elif action == "phrase3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("eso_redondo_amarillo_cielo_dia")

	elif action == "phrase4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("hay_columpios_en_el")

	elif action == "phrase5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_zapatos_van_en_los")


	elif action == "phrase6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("a_los_conejos_les_gusta")

	elif action == "phrase7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("hay_que_lavarse_los")

	elif action == "phrase8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("eso_redondo_futbol")

	elif action == "phrase9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_gorro_va_en_la")

	elif action == "phrase10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_barcos_navegan_en_el")

	elif action == "phrase11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_doctores_trabajan_en_el")

	elif action == "phrase12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("junto_a_la_luna_salen_las")


	elif action == "write1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_guantes_van_en_las")

	elif action == "write2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_peces_viven_en_el")

	elif action == "write3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_aviones_van_por_el")

	elif action == "write4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("a_los_ratones_les_gusta")

	elif action == "write5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("las_frutillas_son_de_color")

	elif action == "write6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("vive_en_selva_cuello_largo")


	elif action == "explain2Write":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Completa_la_frase_escribe")



	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_ver_pictograma")

	elif action == "explain3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Responder_pictogramas")

	elif action == "explain4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Escribir")



	elif action == "jose1":
		print(action)
		template = 'largo_plazo/level3Memory1.html'
	elif action == "jose2":
		print(action)
		template = 'largo_plazo/level3Memory2.html'
	elif action == "jose3":
		print(action)
		template = 'largo_plazo/level3Memory3.html'
	elif action == "jose4":
		print(action)
		template = 'largo_plazo/level3Memory4.html'
	elif action == "jose5":
		print(action)
		template = 'largo_plazo/level3Memory5.html'
	elif action == "jose6":
		print(action)
		template = 'largo_plazo/level3Memory6.html'
	elif action == "jose7":
		print(action)
		template = 'largo_plazo/level3Memory7.html'
	elif action == "jose8":
		print(action)
		template = 'largo_plazo/level3Memory8.html'
	elif action == "jose9":
		print(action)
		template = 'largo_plazo/level3Memory9.html'
	elif action == "jose10":
		print(action)
		template = 'largo_plazo/level3Memory10.html'
	elif action == "jose11":
		print(action)
		template = 'largo_plazo/level3Memory11.html'
	elif action == "jose12":
		print(action)
		template = 'largo_plazo/level3Memory12.html'

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")

	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")

	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")

	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")

	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")

	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")

	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")

	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")




	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")

	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")

	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")

	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")

	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")

	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")

	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")

	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")

	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")

	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")

	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")

	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")

	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")

	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")

	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")


	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")
	elif action=="t7":
		print(action)
		#pubSpeaker.publish("si")
	elif action=="t8":
		print(action)
		#pubSpeaker.publish("Gracias")
	elif action=="t9":
		print(action)
		#pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		print(action)
		#pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")

	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")

	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")

	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")

	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

###Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)



#############################################################################
################ LVL 3 Working Memory and Procedure History 1 ###############
#############################################################################
@app.route("/L3/WMP/history1/<action>")
def actionL3_WMP1(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_calle_6")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_calle_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_calle_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_calle_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory1.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 1',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 2 ###############
#############################################################################
@app.route("/L3/WMP/history2/<action>")
def actionL3_WMP2(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_cumpleanios_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_cumpleanios_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_cumpleanios_3.2")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_cumpleanios_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_5_cumpleanos")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_6_cumpleanos")
	elif action == "segment7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_7_cumpleanos")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_cumpleanios_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_cumpleanios_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_cumpleanios_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory2.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 2',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 3 ###############
#############################################################################
@app.route("/L3/WMP/history3/<action>")
def actionL3_WMP3(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_5.2")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_6")
	elif action == "segment7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_dientes_7")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_dientes_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_dientes_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_dientes_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory3.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 3',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 4 ###############
#############################################################################
@app.route("/L3/WMP/history4/<action>")
def actionL3_WMP4(action):
	template = 'largo_plazo/level3Memory4.html'
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_1_banera")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_banera_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_banera_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_banera_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_banera_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_6_banera")

	if action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("bastian")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cristobal")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avril")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("damarys")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ainhoa")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("giselle")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")


	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_banera_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_banera_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_banera_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
	
	templateData = {
		'title' : 'Working Memory and Procedure History 4',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 5 ###############
#############################################################################
@app.route("/L3/WMP/history5/<action>")
def actionL3_WMP5(action):
	template = 'largo_plazo/level3Memory5.html'
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_asustado_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_asustado_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_3_asustado")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_asustado_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_5_asustado")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_asustado_6")
#Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("bastian")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cristobal")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avril")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("damarys")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ainhoa")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("giselle")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")



	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_asustado_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("Pregunta_2_asustado")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_asustado_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")


	templateData = {
		'title' : 'Working Memory and Procedure History 5',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 6 ###############
#############################################################################
@app.route("/L3/WMP/history6/<action>")
def actionL3_WMP6(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_enojado_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_enojado_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_enfadado_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_enfadado_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_5_enfadado")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_enojado_6")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_enfadado_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_enfadado_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_enfadado_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory6.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 6',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 7 ###############
#############################################################################
@app.route("/L3/WMP/history7/<action>")
def actionL3_WMP7(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_sorprendido_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_sorprendido_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_3_sorprendido")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_4_sorprendido")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_sorprendido_5.2")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_sorprendido_6")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("Pregunta_1_asombrado")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_sorprendido_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_sorprendido_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory7.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 7',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 8 ###############
#############################################################################
@app.route("/L3/WMP/history8/<action>")
def actionL3_WMP8(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_triste_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_triste_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_triste_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_4_triste")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_triste_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_triste_6")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_triste_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_triste_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("Pregunta_3_triste")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory8.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 8',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 9 ###############
#############################################################################
@app.route("/L3/WMP/history9/<action>")
def actionL3_WMP9(action):
	template = 'largo_plazo/level3Memory9.html'
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_feliz_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Segmento_2_contento")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_contento_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_contento_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_contento_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_feliz_6")

#NAMES
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("bastian")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cristobal")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avril")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("damarys")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ainhoa")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("giselle")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_contento_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_contento_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_contento_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")


	templateData = {
		'title' : 'Working Memory and Procedure History 9',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 10 ##############
#############################################################################
@app.route("/L3/WMP/history10/<action>")
def actionL3_WMP10(action):
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_manos_6")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_manos_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_manos_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_manos_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level3Memory10.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 10',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 11 ##############
#############################################################################
@app.route("/L3/WMP/history11/<action>")
def actionL3_WMP11(action):
	template = 'largo_plazo/level3Memory11.html'
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_6")
	elif action == "segment7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_ropa_7")

	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("bastian")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cristobal")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avril")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("damarys")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ainhoa")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("giselle")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")


	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_ropa_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_ropa_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_ropa_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")


	templateData = {
		'title' : 'Working Memory and Procedure History 11',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 12 ##############
#############################################################################
@app.route("/L3/WMP/history12/<action>")
def actionL3_WMP12(action):
	template = 'largo_plazo/level3Memory12.html'
	if action == "segment1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_1")
	elif action == "segment2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_2")
	elif action == "segment3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_3")
	elif action == "segment4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_4")
	elif action == "segment5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_5")
	elif action == "segment6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_6")
	elif action == "segment7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("jose_comida_7")
#Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("bastian")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("cristobal")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("avril")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("damarys")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ainhoa")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("giselle")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")


	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "question1":
		print(action)
		#pubSpeaker.publish("jose_comida_p1")
	elif action == "question2":
		print(action)
		#pubSpeaker.publish("jose_comida_p2")
	elif action == "question3":
		print(action)
		#pubSpeaker.publish("jose_comida_p3")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")


	templateData = {
		'title' : 'Working Memory and Procedure History 12',
	}
	return render_template(template, **templateData)

#########################################################
################ LVL 3 Physical Imitation ###############
#########################################################
@app.route("/L3/PI/<action>")
def actionL3_PI(action):
	template = 'largo_plazo/level3Physical.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_n3_if")
	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Baila_conmigo")
	elif action == "explain3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Vamos_a_bailar")
	elif action == "explain4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("muevete_como_priscilla")
	elif action == "songBattle":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_batalla_del_calentamiento")

	elif action == "movement1":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl3Movement1")
	elif action == "movement2":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl3Movement2")
	elif action == "movement3":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl3Movement3")
	elif action == "movement4":
		print(action)
		#pubEmotions.publish("happy")
		#pubMovements.publish("lvl3Movement4")

	elif action == "dance1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Congelao_Cachureos")
	elif action == "dance2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Josefina_la_gallina")
	elif action == "dance3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Soy_una_taza")
	elif action == "dance4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Chuchuwa")
	elif action == "dance5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Brinca_y_para")
	elif action == "dance6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Uptown Funk")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")


	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")
	
	templateData = {
		'title' : 'Physical Imitation',
	}
	return render_template(template, **templateData)

#########################################################
################ LVL 3 Verbal Imitation ###############
#########################################################
@app.route("/L3/VI/<action>")
def actionL3_VI(action):
	template = 'largo_plazo/level3Verbal.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_nv3_iv")
	elif action == "songBattle":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_batalla_del_calentamiento")

	elif action == "phrase1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_hielo_es_muy_frio")
	elif action == "phrase2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("en_el_parque_se_juega")
	elif action == "phrase3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("las_bicicletas_tienen_dos_ruedas")
	elif action == "phrase4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("los_pinguinos_son_lindos")
	elif action == "phrase5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("me_gustan_los_perros")
	elif action == "phrase6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase6.2")
	elif action == "phrase7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase7")
	elif action == "phrase8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase8")
	elif action == "phrase9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase9.2")
	elif action == "phrase10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase10")

	elif action == "phrase11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase11")
	elif action == "phrase12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase12")
	elif action == "phrase13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase13")
	elif action == "phrase14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase14")
	elif action == "phrase15":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase15")
	elif action == "phrase16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase16")
	elif action == "phrase17":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase17")
	elif action == "phrase18":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("frase18")



	elif action == "explain2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("canta_conmigo")


	elif action == "song1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("iguana")
	elif action == "song2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("ranita")
	elif action == "song3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sammy")
	elif action == "song4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("serpiente")

	elif action == "song5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentVacaLola")
	elif action == "song6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentUnPocoLoco")
	elif action == "song7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentPinPon")
	elif action == "song8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentMiHipopotamo")
	elif action == "song9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentGranjaZenon")
	elif action == "song10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentBaileGorila")
	elif action == "song11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("fragmentBaileAnimales")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##NAmes
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	templateData = {
		'title' : 'Verbal Imitation',
	}
	return render_template(template, **templateData)

######################################
###############  instrucciones Menu ################
######################################

@app.route("/L4")
def L4():
	templateData = {
		'title' : 'Nivel 4',
	}
	return render_template('largo_plazo/InstructionsMenu.html', **templateData)

##############################################
################ LVL 4 Actions ###############
##############################################
@app.route("/L4/<action>")
def actionL4(action):
	
	if action == "FA":
		print(action)
		template = 'largo_plazo/level4Attention.html'
	elif action == "WMP":
		print(action)
		template = 'largo_plazo/level4Memory.html'
	elif action == "PI":
		print(action)
		template = 'largo_plazo/level4Physical.html'
	elif action == "VI":
		print(action)
		template = 'largo_plazo/level4Verbal.html'
	elif action == "FI":
		print(action)
		template = 'largo_plazo/level4Instructions.html'

	templateData = {
		'title' : 'Nivel 4',
	}
	return render_template(template, **templateData)

######################################################
################ LVL 4 Focal Attention ###############
######################################################
@app.route("/L4/FA/<action>")
def actionL4_FA(action):
	template = 'largo_plazo/level4Attention.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_nv4_a")

	elif action == "story1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("aladdin")
	elif action == "story2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_aguila_y_la_zorra")
	elif action == "story3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_arbol_magico")
	elif action == "story4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_burro_magico")
	elif action == "story6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_gato_con_botas")
	elif action == "story7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_leon_y_el_raton")
	elif action == "story8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_nino_y_el_cohete")
	elif action == "story9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_oro_y_las_ratas")
	elif action == "story10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_patito_feo")
	elif action == "story12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("hansel_y_gretel")
	elif action == "story13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_casita_de_chocolate")
	elif action == "story14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_gallinita_roja")
	elif action == "story16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("simbad_el_marino")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")

	elif action=="t1":
		print(action)
		#pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		print(action)
		#pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		print(action)
		#pubSpeaker.publish("no")
	elif action=="t4":
		print(action)
		#pubSpeaker.publish("mirame")
	elif action=="t5":
		print(action)
		#pubSpeaker.publish("No_grites")
	elif action=="t6":
		print(action)
		#pubSpeaker.publish("No_llores")


	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##Names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")
	templateData = {
		'title' : 'Focal Attention',
	}
	return render_template(template, **templateData)

###################################################################
################ LVL 4 Working Memory and Procedure ###############
###################################################################
@app.route("/L4/WMP/<action>")
def actionL4_WMP(action):
	template = 'largo_plazo/level4Memory.html'
	if action == "story1":
		print(action)
		template = 'largo_plazo/level4Memory1.html'
	elif action == "story2":
		print(action)
		template = 'largo_plazo/level4Memory2.html'
	elif action == "story3":
		print(action)
		template = 'largo_plazo/level4Memory3.html'
	elif action == "story4":
		print(action)
		template = 'largo_plazo/level4Memory4.html'
	elif action == "story5":
		print(action)
		template = 'largo_plazo/level4Memory5.html'
	elif action == "story6":
		print(action)
		template = 'largo_plazo/level4Memory6.html'
	elif action == "story7":
		print(action)
		template = 'largo_plazo/level4Memory7.html'
	elif action == "story8":
		print(action)
		template = 'largo_plazo/level4Memory8.html'
	elif action == "story9":
		print(action)
		template = 'largo_plazo/level4Memory9.html'
	elif action == "story10":
		print(action)
		template = 'largo_plazo/level4Memory10.html'
	elif action == "story12":
		print(action)
		template = 'largo_plazo/level4Memory12.html'
	elif action == "story13":
		print(action)
		template = 'largo_plazo/level4Memory13.html'
	elif action == "story14":
		print(action)
		template = 'largo_plazo/level4Memory14.html'
	elif action == "story15":
		print(action)
		template = 'largo_plazo/level4Memory15.html'
	elif action == "story16":
		print(action)
		template = 'largo_plazo/level4Memory16.html'
  ##nAMES
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 1 ###############
###########################################################################
@app.route("/L4/WMP/story1/<action>")
def actionL4_WMP1(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aladdin_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aladdin_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aladdin_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory1.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 2 ###############
###########################################################################
@app.route("/L4/WMP/story2/<action>")
def actionL4_WMP2(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aguila_y_zorra_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aguila_y_zorra_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_aguila_y_zorra_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory2.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 3 ###############
###########################################################################
@app.route("/L4/WMP/story3/<action>")
def actionL4_WMP3(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_arbol_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_arbol_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_arbol_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
	template = 'largo_plazo/level4Memory3.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 4 ###############
###########################################################################
@app.route("/L4/WMP/story4/<action>")
def actionL4_WMP4(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_burro_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_burro_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_burro_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory4.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 6 ###############
###########################################################################
@app.route("/L4/WMP/story6/<action>")
def actionL4_WMP6(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gato_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gato_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gato_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory6.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 7 ###############
###########################################################################
@app.route("/L4/WMP/story7/<action>")
def actionL4_WMP7(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_leon_y_raton_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_leon_y_raton_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_leon_y_raton_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory7.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 8 ###############
###########################################################################
@app.route("/L4/WMP/story8/<action>")
def actionL4_WMP8(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_ninio_y_cohete_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_ninio_y_cohete_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_ninio_y_cohete_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory8.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

###########################################################################
################ LVL 4 Working Memory and Procedure Story 9 ###############
###########################################################################
@app.route("/L4/WMP/story9/<action>")
def actionL4_WMP9(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_oro_y_ratas_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_oro_y_ratas_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_oro_y_ratas_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
	template = 'largo_plazo/level4Memory9.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

############################################################################
################ LVL 4 Working Memory and Procedure Story 10 ###############
############################################################################
@app.route("/L4/WMP/story10/<action>")
def actionL4_WMP10(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_patito_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_patito_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_patito_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory10.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

############################################################################
################ LVL 4 Working Memory and Procedure Story 12 ###############
############################################################################
@app.route("/L4/WMP/story12/<action>")
def actionL4_WMP12(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_hansel_y_gretel_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_hansel_y_gretel_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_hansel_y_gretel_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory12.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

############################################################################
################ LVL 4 Working Memory and Procedure Story 13 ###############
############################################################################
@app.route("/L4/WMP/story13/<action>")
def actionL4_WMP13(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_casa_chocolate1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_casa_chocolate2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_casa_chocolate3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory13.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

############################################################################
################ LVL 4 Working Memory and Procedure Story 14 ###############
############################################################################
@app.route("/L4/WMP/story14/<action>")
def actionL4_WMP14(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gallinita_roja_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gallinita_roja_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_gallinita_roja_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory14.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

############################################################################
################ LVL 4 Working Memory and Procedure Story 16 ###############
############################################################################
@app.route("/L4/WMP/story16/<action>")
def actionL4_WMP16(action):
	if action == "question1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_simbad_1")
	elif action == "question2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_simbad_2")
	elif action == "question3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("pregunta_simbad_3")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")

	template = 'largo_plazo/level4Memory16.html'
	templateData = {
		'title' : 'Working Memory and Procedure',
	}
	return render_template(template, **templateData)

#########################################################
################ LVL 4 Physical Imitation ###############
#########################################################
@app.route("/L4/PI/<action>")
def actionL4_PI(action):
	template = 'largo_plazo/level4Physical.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_n4_if")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##NAMES
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	templateData = {
		'title' : 'Physical Imitation',
	}
	return render_template(template, **templateData)

######################################################
################ LVL 4 Verbal Imitation ###############
######################################################
@app.route("/L4/VI/<action>")
def actionL4_VI(action):
	template = 'largo_plazo/level4Verbal.html'
	if action == "symphony":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("sinfonia_inconclusa_en_el_mar")
	elif action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Identificar_sinfonia")
	elif action == "story1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("aladdin")
	elif action == "story2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_aguila_y_la_zorra")
	elif action == "story3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_arbol_magico")
	elif action == "story4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_burro_magico")
	elif action == "story6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_gato_con_botas")
	elif action == "story7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_leon_y_el_raton")
	elif action == "story8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_nino_y_el_cohete")
	elif action == "story9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_oro_y_las_ratas")
	elif action == "story10":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_patito_feo")
	elif action == "story11":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("el_sapito")
	elif action == "story12":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("hansel_y_gretel")
	elif action == "story13":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_casita_de_chocolate")
	elif action == "story14":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("la_gallinita_roja")
	elif action == "story16":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("simbad_el_marino")

	elif action == "stop":
		print(action)
		##pubSpeakerAction.publish("stop")
	elif action == "pause":
		print(action)
		##pubSpeakerAction.publish("pause")
	elif action == "play":
		print(action)
		##pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##NAMES
	if action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")

	
	templateData = {
		'title' : 'Verbal Imitation',
	}
	return render_template(template, **templateData)

##########################################################
################ LVL 4 Follow Instructions ###############
##########################################################
@app.route("/L4/FI/<action>")
def actionL4_FI(action):
	template = 'largo_plazo/level4Instructions.html'
	if action == "explain":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("explicacion_nv4_si")

	elif action == "place1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nv_4_playa")
	elif action == "place2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nv_4_cueva")
	elif action == "place3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nv_4_parque_de_diversiones")
	elif action == "object1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nv_4_balon")
	elif action == "object2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("nv_4_lapiz")
	elif action == "object3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Maleta")

	elif action == "gj1":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("te_felicito")
	elif action == "gj3":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("que_bien")
	elif action == "gj4":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_lograste")
	elif action == "gj5":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("lo_hiciste_bien")
	elif action == "gj6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("excelente")
	elif action == "gj8":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("intenta_otra_vez")
	elif action == "nt2":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("casi_lo_logras")
	elif action == "nt4":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sigue_asi")
	elif action == "nt5":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("asi_es")
	elif action == "nt6":
		print(action)
		#pubEmotions.publish("happy")
		#pubSpeaker.publish("sigue_bailando")
	elif action=="nt7":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("no_te_escucho")
	elif action=="nt8":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("puedes_hablar_fuerte")
	elif action=="nt9":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("de_nada")
	elif action=="nt10":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("sientate")
	elif action=="nt11":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ven")
	elif action=="nt12":
		print(action)
		#pubEmotions.publish("sad")
		#pubSpeaker.publish("ponme_atencion")
	elif action == "me_duele":
		print(action)
		#pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "no_pegar":
		print(action)
		#pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		#pubEmotions.publish("angry")
	elif action == "lastimar":
		print(action)
		#pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		#pubEmotions.publish("sad")



	elif action == "happy":
		print(action)
		#pubEmotions.publish("happy")
	elif action == "sad":
		print(action)
		#pubEmotions.publish("sad")
	elif action == "angry":
		print(action)
		#pubEmotions.publish("angry")
	elif action == "surprise":
		print(action)
		#pubEmotions.publish("surprise")
	elif action == "neutral":
		print(action)
		#pubEmotions.publish("neutral")
  ##names
	elif action == "name1":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Jose_emilio")
	elif action == "name2":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Belen")
	elif action == "name3":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Italo")
	elif action == "name4":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Tahiel")
	elif action == "name5":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Yamir")
	elif action == "name6":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Enzo")
	elif action == "name7":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Rafel")
	elif action == "name8":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Antonella")
	elif action == "name9":
		print(action)
		#pubEmotions.publish("talk")
		#pubSpeaker.publish("Mateo")


	
	templateData = {
		'title' : 'Follow Instructions',
	}
	return render_template(template, **templateData)

if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)
