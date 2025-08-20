#! /usr/bin/env python
import time
import rospy
import subprocess

from flask import Flask, render_template, request
import threading

from std_msgs.msg import Float64
from std_msgs.msg import String
from std_msgs.msg import Bool

######################################
################ ROS #################
######################################
threading.Thread(target=lambda: rospy.init_node('mainMenuHTML', disable_signals=True)).start()
######################################
############# PUBLISHERS #############
######################################
pubEmotions = rospy.Publisher('/emotions', String, queue_size = 10)
pubSpeaker = rospy.Publisher('/speaker', String, queue_size = 10)
pubSpeakerAction = rospy.Publisher('/speakerAction', String, queue_size = 15)
pubMovements = rospy.Publisher('/movements', String, queue_size = 5)
pubCastorSystem = rospy.Publisher('/castor_system', String, queue_size = 5)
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
		pubMovements.publish("wave")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("hola")
		
	elif action == "nombre":
		pubEmotions.publish("talk")
		pubSpeaker.publish("tu_nombre")
		
	elif action == "placer":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Placer")


	elif action == "bye":
		pubMovements.publish("wave")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("chao_amigo")

	elif action == "bye2":
		pubMovements.publish("wave")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("chao_amiga")

	elif action == "byeamigos":
		pubMovements.publish("wave")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("chao_amigos")
	
	elif action == "final":
		pubEmotions.publish("talk")
		pubSpeaker.publish("eso_es_todo_por_hoy")
	
	elif action == "thanks":
		pubEmotions.publish("talk")
		pubSpeaker.publish("gracias_por_jugar_conmigo")

	elif action == "likeplay":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Me_gusta_jugar_hoy")


	elif action == "byeNP":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Nos_vemos_pronto")
		
	elif action == "happyday":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Tengan_un_lindo_dia")

	elif action == "lets_go":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Vamos_a_jugar")

	elif action == "Conv_grupal":
		template = "Conv_grupal.html"
		
	elif action == "L1":
		template = "mainL1.html"

	elif action == "L2":
		template = "mainL2.html"

	elif action == "hifiveinstruction":
		pubEmotions.publish("talk")
		pubSpeaker.publish("choca_los_cinco")
		
	elif action == "highfive":
		pubMovements.publish("highfive")
		
	elif action == "bajar_brazo":
		pubMovements.publish("neutral")

	elif action == "shutdown":
		template = "shutdown.html"
		
	elif action == "reboot":
		template = "reboot.html"
	templateData = {
		'title' : 'Main Menu',
	}
	return render_template(template, **templateData)

###############################################
#########################################
################ Shutdown ###############
#########################################
@app.route("/shutdown/<action>")
def action1(action):
	if action == "yes":
		pubCastorSystem.publish("shutdown")
		time.sleep(0.5)
		subprocess.call(['sudo', 'shutdown', 'now'], shell=False)
		template = "shutdown.html"

	elif action == "no":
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
		pubCastorSystem.publish("reboot")
		time.sleep(0.5)
		subprocess.call(['sudo', 'reboot', 'now'], shell=False)
		template = "reboot.html"
	elif action == "no":
		template = "mainMenu.html"
	templateData = {
		'title' : 'Reboot',
	}
	return render_template(template, **templateData)

##############################################
############# Conversacion grupal ############
##############################################
@app.route("/Conv_grupal/<action>")
def Conv_grupal(action):
	template = "Conv_grupal.html"
	#Bodyparts
	if action == "sayBody":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Actividad_Partes_del_Cuerpo")
	elif action == "pointHead":
		pubMovements.publish("pointHead")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("apunten_mi_cabeza")
	elif action == "pointEyes":
		pubMovements.publish("pointEyes")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("apunten_mis_ojos")
	elif action == "pointNose":
		pubMovements.publish("pointNose")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("apunten_mi_nariz")
	elif action == "pointMouth":
		pubMovements.publish("pointMouth")
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("apunten_mi_boca")
		
	elif action == "askHead":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_cabeza")
	elif action == "askEyes":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_ojos")
	elif action == "askNose":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_nariz")
	elif action == "askMouth":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_boca")
		
	elif action == "askFeet":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_pies")
	elif action == "askArms":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_brazos")
	elif action == "askStomatch":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_barriga")
	elif action == "askShoulders":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_hombros")
	elif action == "askKnees":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_rodillas")
	elif action == "askhair":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_cabello")
		
	elif action == "askeyebrows":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_cejas")
	elif action == "askelbow":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_codos")
	elif action == "askneck":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_cuello")
	elif action == "askfingers":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_dedos")
	elif action == "askback":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_su_espalda")
	elif action == "askears":
		pubEmotions.publish("talk")
		pubSpeaker.publish("senalen_sus_orejas")
	#Emotions
	elif action == "howifeel":
		pubEmotions.publish("talk")
		pubSpeaker.publish("como_me_siento")
	elif action == "emotion":
		pubEmotions.publish("talk")
		pubSpeaker.publish("emociones")
	elif action == "andnow":
		pubEmotions.publish("talk")
		pubSpeaker.publish("ahora_como_me_siento")
		
	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")
		
	elif action == "ifeel_happy":
		pubEmotions.publish("talk")
		pubSpeaker.publish("me_siento_feliz")
	elif action == "ifeel_sad":
		pubEmotions.publish("talk")
		pubSpeaker.publish("me_siento_triste")
	elif action == "ifeel_angry":
		pubEmotions.publish("talk")
		pubSpeaker.publish("me_siento_enojado")
	elif action == "ifeel_surprise":
		pubEmotions.publish("talk")
		pubSpeaker.publish("me_siento_sorprendido")
	
	#Maths
	elif action == "count":
		pubEmotions.publish("talk")
		pubSpeaker.publish("contar")
	elif action == "explain":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cuenten_conmigo")
	elif action == "one":
		pubEmotions.publish("talk")
		pubSpeaker.publish("uno")
	elif action == "two":
		pubEmotions.publish("talk")
		pubSpeaker.publish("dos")
	elif action == "tree":
		pubEmotions.publish("talk")
		pubSpeaker.publish("tres")
	elif action == "four":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cuatro")
	elif action == "five":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cinco")
	elif action == "six":
		pubEmotions.publish("talk")
		pubSpeaker.publish("seis")
	elif action == "seven":
		pubEmotions.publish("talk")
		pubSpeaker.publish("siete")
	elif action == "eight":
		pubEmotions.publish("talk")
		pubSpeaker.publish("ocho")
	elif action == "nine":
		pubEmotions.publish("talk")
		pubSpeaker.publish("nueve")
	elif action == "ten":
		pubEmotions.publish("talk")
		pubSpeaker.publish("diez")
	elif action == "sum":
		pubEmotions.publish("talk")
		pubSpeaker.publish("saben_sumar")
	elif action == "substraction":
		pubEmotions.publish("talk")
		pubSpeaker.publish("saben_restar")
	elif action == "howmuch":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cuanto_es")
	elif action == "plus":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mas")
	elif action == "less":
		pubEmotions.publish("talk")
		pubSpeaker.publish("menos")
		
	#Conversation
	elif action == "howRU":
		pubEmotions.publish("talk")
		pubSpeaker.publish("como_estan")
	elif action == "name1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Como_me_llamo")
	elif action == "color":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Que_color_les_gusta")
	elif action == "animalFav":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Cual_animal") 
	elif action == "cancionFav":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_cancion_fav")
	elif action == "liketoplay":
		pubEmotions.publish("talk")
		pubSpeaker.publish("gusta_jugar")
	elif action == "fav_meal":
		pubEmotions.publish("talk")
		pubSpeaker.publish("fav_comida")
	elif action == "name4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("recuerdan_nombre")
	elif action == "levante1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_helado")
	elif action == "levante2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_galletas")
	elif action == "levante3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_jugar")
	elif action == "levante4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_castor")
	elif action == "levante5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_bailar")
	elif action == "levante6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("levante_cuentos")
		
	elif action == "imGood":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Yo_muy_bien")
	elif action == "name2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Mi_nombre")
	elif action == "age":
		pubEmotions.publish("talk")
		pubSpeaker.publish("10_anos")
	elif action == "Metoo":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Yo_tambien")
	elif action == "Likewise":
		pubEmotions.publish("talk")
		pubSpeaker.publish("El_mio_tambien")
	elif action == "Likewise2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("la_mia_tambien")
	elif action == "lo_tendre_en_cuenta":
		pubEmotions.publish("talk")
		pubSpeaker.publish("lo_tendre_en_cuenta")
	elif action=="Hearthat":
		pubEmotions.publish("talk")
		pubSpeaker.publish("alegra_escuchar")		 
	elif action == "ColorGreen":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Mi_color_favorito")
	elif action == "MianimalFav":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Mi_animal_favorito")
	elif action == "MigalletaFav":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mi_galleta_favorita_oreo")
	elif action == "DogSound":
		time.sleep(0.5)
		pubEmotions.publish("talk")
		pubSpeaker.publish("El_perro_hace")
	elif action == "deli":
		pubEmotions.publish("talk")
		pubSpeaker.publish("delicioso")
	elif action == "deli2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("rta_son_deliciosas")
	elif action == "aloneplay":
		pubEmotions.publish("sad")
		pubSpeaker.publish("solo_sin_jugar")
	elif action == "Favthings":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Me_gusta_jugar_hoy")
	elif action=="si":
		pubEmotions.publish("talk")
		pubSpeaker.publish("si")
	elif action=="no":
		pubEmotions.publish("talk")
		pubSpeaker.publish("no")
	elif action=="nose":
		pubEmotions.publish("talk")
		pubSpeaker.publish("no_se")
	elif action=="thanks":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Gracias")
	elif action=="yourwelcome":
		pubEmotions.publish("talk")
		pubSpeaker.publish("de_nada")
		
	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")
	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")
	elif action=="t1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("no")
	elif action=="t4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubEmotions.publish("talk")
		pubSpeaker.publish("si")
	elif action=="t8":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubEmotions.publish("talk")
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Se_dice_porfavor")

	templateData = {
		'title' : 'Conversation Menu',
	}
	return render_template(template, **templateData)

##############################################
################ GRP 1 Actions ###############
##############################################
@app.route("/L1/<action>")
def actionL1(action):
	template = 'menuL1.html'
	if action == "A1":
		template = 'L1Act1.html'
	elif action == "A2":
		template = 'L1Act2.html'

	templateData = {
		'title' : 'Nivel 1',
	}
	return render_template(template, **templateData)

##############################################
################ GRP 2 Actions ###############
##############################################
@app.route("/L2/<action>")
def actionL2(action):
	template = 'menuL2.html'
	if action == "A1":
		template = 'L2Act1.html'
	elif action == "A2":
		template = 'L2Act2.html'

	templateData = {
		'title' : 'Nivel 2',
	}
	return render_template(template, **templateData)

#########################################################
######################## LVL 1 A 1 ######################
#########################################################
@app.route("/L1/A1/<action>")
def actionL1_A1(action):
	template = 'L1Act1.html'
	if action == "songBattle":
		pubEmotions.publish("talk")
		pubSpeaker.publish("la_batalla_del_calentamiento")
	elif action == "explain":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Seguir_indicaciones_sargento")

	elif action == "indication3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("salta")
	elif action == "indication10":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Aplaude_2")
	elif action == "indication11":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Una_vuelta")
	elif action == "indication13":
		pubEmotions.publish("talk")
		pubSpeaker.publish("agachar")
	elif action == "indication14":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_asombro")
	elif action == "indication15":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_enojo")
	elif action == "indication16":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_felicidad")
	elif action == "indication17":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_miedo")
	elif action == "indication18":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_tristeza")
	elif action == "indication19":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_boca")
	elif action == "indication20":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_codos")
	elif action == "indication21":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_cola")
	elif action == "indication22":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_nariz")
	elif action == "indication23":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_pies")
	elif action == "indication25":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mano_derecha")
	elif action == "indication26":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mano_izquierda")
	elif action == "indication28":
		pubEmotions.publish("talk")
		pubSpeaker.publish("nariz_derecha")
	elif action == "indication29":
		pubEmotions.publish("talk")
		pubSpeaker.publish("nariz_izquierda")
	elif action == "indication49":
		pubEmotions.publish("talk")
		pubSpeaker.publish("aplaude_cinco")
	elif action == "indication51":
		pubEmotions.publish("talk")
		pubSpeaker.publish("da_dos_vueltas")
	elif action == "indication52":
		pubEmotions.publish("talk")
		pubSpeaker.publish("salta_en_un_pie")
	elif action == "indication53":
		pubEmotions.publish("talk")
		pubSpeaker.publish("saca_la_lengua")
	elif action == "indication54":
		pubEmotions.publish("talk")
		pubSpeaker.publish("di_tu_nombre_lengua_afuera")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")
	
	
	templateData = {
		'title' : 'L1 A1',
	}
	return render_template(template, **templateData)

##############################################################################
################################## L2 Act 1 ##################################
##############################################################################
@app.route("/L2/A1/<action>")
def actionL2_A1(action):
	template = 'L2Act1.html'
	if action == "songBattle":
		pubEmotions.publish("talk")
		pubSpeaker.publish("la_batalla_del_calentamiento")
	elif action == "explain":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Seguir_indicaciones_sargento")


	elif action == "indication1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("salta")
	elif action == "indication2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Aplaude_2")
	elif action == "indication3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Una_vuelta")
	elif action == "indication4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("agachar")
	elif action == "indication5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_asombro")
	elif action == "indication6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_enojo")
	elif action == "indication7":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_felicidad")
	elif action == "indication8":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_miedo")
	elif action == "indication9":
		pubEmotions.publish("talk")
		pubSpeaker.publish("cara_tristeza")
	elif action == "indication10":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_boca")
	elif action == "indication11":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_codos")
	elif action == "indication12":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_cola")
	elif action == "indication13":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_nariz")
	elif action == "indication14":
		pubEmotions.publish("talk")
		pubSpeaker.publish("toca_pies")
	elif action == "indication15":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mano_derecha")
	elif action == "indication16":
		pubEmotions.publish("talk")
		pubSpeaker.publish("mano_izquierda")
	elif action == "indication17":
		pubEmotions.publish("talk")
		pubSpeaker.publish("nariz_derecha")
	elif action == "indication18":
		pubEmotions.publish("talk")
		pubSpeaker.publish("nariz_izquierda")

	
	elif action == "indication19":
		pubEmotions.publish("talk")
		pubSpeaker.publish("aplaude_cinco")
	elif action == "indication20":
		pubEmotions.publish("talk")
		pubSpeaker.publish("da_dos_vueltas")
	elif action == "indication21":
		pubEmotions.publish("talk")
		pubSpeaker.publish("salta_en_un_pie")
	elif action == "indication22":
		pubEmotions.publish("talk")
		pubSpeaker.publish("saca_la_lengua")
	elif action == "indication23":
		pubEmotions.publish("talk")
		pubSpeaker.publish("di_tu_nombre_lengua_afuera")
		
		
		
	#Canciones
	elif action == "indication24":
		pubEmotions.publish("talk")
		pubSpeaker.publish("adivina_nombre_cancion")
	elif action == "indication25":
		pubEmotions.publish("talk")
		pubSpeaker.publish("adivina_cantante_cancion")
	elif action == "indication26":
		pubEmotions.publish("talk")
		pubSpeaker.publish("canta_conmigo")
	elif action == "can1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can1")
	elif action == "can2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can2")
	elif action == "can3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can3")
	elif action == "can4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can4")
	elif action == "can5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can5")
	elif action == "can6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can6")
	elif action == "can7":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can7")
	elif action == "can8":
		pubEmotions.publish("talk")
		pubSpeaker.publish("can8")
	elif action == "canx1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX1")
	elif action == "canx2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX2")
	elif action == "canx3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX3")
	elif action == "canx4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX4")
	elif action == "canx5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX5")
	elif action == "canx6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX6")
	elif action == "canx7":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX7")
	elif action == "canx8":
		pubEmotions.publish("talk")
		pubSpeaker.publish("CancionX8")

		
		
		
	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")
		
		
		

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")
	#elif action == "names":
	#	 template = 'level3AttentionNames.html'

	template = 'L2Act1.html'
	templateData = {
		'title' : 'L2 act 1',
	}
	return render_template(template, **templateData)

###################################################################
############################# LVL 1 A2 ############################
###################################################################
@app.route("/L1/A2/<action>")
def actionL1_A2(action):
	template = 'L1Act2.html'
	if action == "explain2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Vamos_a_ver_pictograma")
	elif action == "explain3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Responder_pictogramas")

	elif action == "jose1":
		template = 'level3Memory1.html'
	elif action == "jose2":
		template = 'level3Memory2.html'
	elif action == "jose4":
		template = 'level3Memory4.html'
	elif action == "jose5":
		template = 'level3Memory5.html'

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	#template = 'L1Act2.html'
	templateData = {
		'title' : 'L1 Act2',
	}
	return render_template(template, **templateData)

#############################################################################
############################# LVL 2 A 2 History 1 ###########################
#############################################################################
@app.route("/L1/A2/history1/<action>")
def actionL1_A2_1(action):
	template = 'level3Memory1.html'
	if action == "segment1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_1")
	elif action == "segment2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_2")
	elif action == "segment3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_3")
	elif action == "segment4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_4")
	elif action == "segment5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_5")
	elif action == "segment6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_calle_6")

	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")

	elif action == "question1":
		pubSpeaker.publish("jose_calle_p1")
	elif action == "question2":
		pubSpeaker.publish("jose_calle_p2")
	elif action == "question3":
		pubSpeaker.publish("jose_calle_p3")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	template = 'level3Memory1.html'
	templateData = {
		'title' : 'L1 Act2 History 1',
	}
	return render_template(template, **templateData)

#############################################################################
############################# LVL 2 A 2 History 2 ###########################
#############################################################################
@app.route("/L2/A2/history2/<action>")
def actionL2_A2_2(action):
	template = 'level3Memory2.html'
	if action == "segment1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_cumpleanios_1")
	elif action == "segment2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_cumpleanios_2")
	elif action == "segment3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_cumpleanios_3.2")
	elif action == "segment4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_cumpleanios_4")
	elif action == "segment5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_5_cumpleanos")
	elif action == "segment6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_6_cumpleanos")
	elif action == "segment7":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_7_cumpleanos")

	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")

	elif action == "question1":
		pubSpeaker.publish("jose_cumpleanios_p1")
	elif action == "question2":
		pubSpeaker.publish("jose_cumpleanios_p2")
	elif action == "question3":
		pubSpeaker.publish("jose_cumpleanios_p3")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	template = 'level3Memory2.html'
	templateData = {
		'title' : 'L2A2 History 2',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 4 ###############
#############################################################################
@app.route("/L1/A2/history4/<action>")
def actionL1_A2_4(action):
	template = 'level3Memory4.html'
	if action == "segment1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_1_banera")
	elif action == "segment2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_banera_2")
	elif action == "segment3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_banera_3")
	elif action == "segment4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_banera_4")
	elif action == "segment5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_banera_5")
	elif action == "segment6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_6_banera")

	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")

	elif action == "question1":
		pubSpeaker.publish("jose_banera_p1")
	elif action == "question2":
		pubSpeaker.publish("jose_banera_p2")
	elif action == "question3":
		pubSpeaker.publish("jose_banera_p3")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	template = 'level3Memory4.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 4',
	}
	return render_template(template, **templateData)

#############################################################################
################ LVL 3 Working Memory and Procedure History 5 ###############
#############################################################################
@app.route("/L1/A2/history5/<action>")
def actionL1_A2_5(action):
	template = 'level3Memory5.html'
	if action == "segment1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_asustado_1")
	elif action == "segment2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_asustado_2")
	elif action == "segment3":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_3_asustado")
	elif action == "segment4":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_asustado_4")
	elif action == "segment5":
		pubEmotions.publish("talk")
		pubSpeaker.publish("Segmento_5_asustado")
	elif action == "segment6":
		pubEmotions.publish("talk")
		pubSpeaker.publish("jose_asustado_6")

	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")

	elif action == "question1":
		pubSpeaker.publish("jose_asustado_p1")
	elif action == "question2":
		pubSpeaker.publish("Pregunta_2_asustado")
	elif action == "question3":
		pubSpeaker.publish("jose_asustado_p3")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	template = 'level3Memory5.html'
	templateData = {
		'title' : 'Working Memory and Procedure History 5',
	}
	return render_template(template, **templateData)

######################################################
###################### L2 Act 2 ######################
######################################################
@app.route("/L2/A2/<action>")
def actionL2_A2(action):
	template = 'L2Act2.html'
	if action == "explain":
		pubEmotions.publish("talk")
		pubSpeaker.publish("explicacion_nv4_a")

	elif action == "story1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("la_gallinita_roja")
		
	elif action == "question1_1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_gallinita_roja_1")
	elif action == "question2_1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_gallinita_roja_2")
	elif action == "question3_1":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_gallinita_roja_3")
		
	elif action == "story2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("el_oro_y_las_ratas")
		
	elif action == "question1_2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_oro_y_ratas_1")
	elif action == "question2_2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_oro_y_ratas_2")
	elif action == "question3_2":
		pubEmotions.publish("talk")
		pubSpeaker.publish("pregunta_oro_y_ratas_3")
		

	elif action == "stop":
		pubSpeakerAction.publish("stop")
	elif action == "pause":
		pubSpeakerAction.publish("pause")
	elif action == "play":
		pubSpeakerAction.publish("unpause")

	elif action == "gj1":
		pubEmotions.publish("happy")
		pubSpeaker.publish("muy_bien")
	elif action == "gj2":
		pubEmotions.publish("happy")
		pubSpeaker.publish("los_felicito")
	elif action == "gj3":
		pubEmotions.publish("happy")
		pubSpeaker.publish("que_bien")
	elif action == "gj4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_lograron")
	elif action == "gj5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("lo_hicieron_bien")
	elif action == "gj6":
		pubEmotions.publish("happy")
		pubSpeaker.publish("felicitaciones")
	elif action == "gj7":
		pubEmotions.publish("happy")
		pubSpeaker.publish("excelente")
	elif action == "gj8":
		pubEmotions.publish("happy")
		pubSpeaker.publish("Sigamos_jugando")


	elif action == "nt1":
		pubEmotions.publish("sad")
		pubSpeaker.publish("intenten_otra_vez")
	elif action == "nt2":
		pubEmotions.publish("sad")
		pubSpeaker.publish("estuvo_cerca")
	elif action == "nt3":
		pubEmotions.publish("sad")
		pubSpeaker.publish("casi_lo_logran")
	elif action == "nt4":
		pubEmotions.publish("happy")
		pubSpeaker.publish("sigan_asi")
	elif action == "nt5":
		pubEmotions.publish("happy")
		pubSpeaker.publish("asi_es")
	elif action=="nt7":
		pubEmotions.publish("sad")
		pubSpeaker.publish("no_escucho")
	elif action=="nt8":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_fuerte")
	elif action=="nt6":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pueden_hablar_suave")
	elif action=="nt9":
		pubEmotions.publish("sad")
		pubSpeaker.publish("de_nada")
	elif action=="nt10":
		pubEmotions.publish("sad")
		pubSpeaker.publish("sientense")
	elif action=="nt11":
		pubEmotions.publish("sad")
		pubSpeaker.publish("vengan")
	elif action=="nt12":
		pubEmotions.publish("sad")
		pubSpeaker.publish("pongan_atencion")
	elif action == "me_duele":
		pubSpeaker.publish("Me_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "no_pegar":
		pubSpeaker.publish("No_me_pegues_duele")
		time.sleep(0.5)
		pubEmotions.publish("angry")
	elif action == "lastimar":
		pubSpeaker.publish("Me_estas_lastimando")
		time.sleep(0.5)
		pubEmotions.publish("sad")

	elif action=="t1":
		pubSpeaker.publish("todo_esta_bien")
	elif action=="t2":
		pubSpeaker.publish("no_pasa_nada")
	elif action=="t3":
		pubSpeaker.publish("no")
	elif action=="t4":
		pubSpeaker.publish("mirenme")
	elif action=="t5":
		pubSpeaker.publish("No_griten")
	elif action=="t6":
		pubSpeaker.publish("No_lloren")
	elif action=="t7":
		pubSpeaker.publish("si")
	elif action=="t8":
		pubSpeaker.publish("Gracias")
	elif action=="t9":
		pubSpeaker.publish("alegra_escuchar")
	elif action=="t10":
		pubSpeaker.publish("Se_dice_porfavor")


	elif action == "happy":
		pubEmotions.publish("happy")
	elif action == "sad":
		pubEmotions.publish("sad")
	elif action == "angry":
		pubEmotions.publish("angry")
	elif action == "surprise":
		pubEmotions.publish("surprise")
	elif action == "neutral":
		pubEmotions.publish("neutral")

	template = 'L2Act2.html'
	templateData = {
		'title' : 'L2 Act2',
	}
	return render_template(template, **templateData)


if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)
