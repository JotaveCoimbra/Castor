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
    elif action == "lets_go":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Vamos_a_jugar")
    elif action == "presentation1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("presen1")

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
    elif action == "happyday":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Tengan_un_lindo_dia")

    elif action == "hifiveinstruction":
    	pubEmotions.publish("talk")
        pubSpeaker.publish("choca_los_cinco")
    elif action == "highfive":
    	pubEmotions.publish("talk")
        pubMovements.publish("highfive")
    elif action == "bajar_brazo":
        pubMovements.publish("neutral")
        
    elif action == "Activities":
        template = "Actividades.html"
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
################# Actividades ################
##############################################
@app.route("/Activities/<action>")
def actionAct(action):
    template = 'Actividades.html'
    if action == "Act1":
        template = 'Act1_sargento.html'
    elif action == "Act2":
        template = 'Act2_cuenJose.html'
    elif action == "Act3":
        template = 'Act3_bailar.html'
    elif action == "Act4":
        template = 'Act4_cantar.html'
    elif action == "Act5":
        template = 'Act5_cuenNarra.html'
    elif action == "Act6":
        template = 'Conversacion.html'
    elif action == "Act7":
        template = 'ActivitiesHug.html'

    templateData = {
        'title' : 'Activities',
    }
    return render_template(template, **templateData)

##############################################
################# Conversacion ###############
##############################################
@app.route("/Activities/Conv/<action>")
def Conversacion(action):
    template = "Conversacion.html"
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
        pubSpeaker.publish("Como_estas")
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
        
    elif action == "imGood":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Yo_muy_bien")
    elif action == "name2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Mi_nombre")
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
    elif action == "DogSound":
        time.sleep(0.5)
        pubEmotions.publish("talk")
        pubSpeaker.publish("El_perro_hace")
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt6":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sigue_bailando")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con_gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
    	pubEmotions.publish("talk")
        pubSpeaker.publish("mirame")
    elif action=="t5":
    	pubEmotions.publish("talk")
        pubSpeaker.publish("No_grites")
    elif action=="t6":
    	pubEmotions.publish("talk")
        pubSpeaker.publish("No_llores")
    elif action=="t10":
    	pubEmotions.publish("talk")
        pubSpeaker.publish("Se_dice_porfavor")

    templateData = {
        'title' : 'Conversation Menu',
    }
    return render_template(template, **templateData)

#################################################
##################### Act1 ######################
#################################################
@app.route("/Activities/A1/<action>")
def actionL1_A1(action):
    template = 'Act1_sargento.html'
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
    elif action == "indication52":
        pubEmotions.publish("talk")
        pubSpeaker.publish("salta_en_un_pie")
    elif action == "indication53":
        pubEmotions.publish("talk")
        pubSpeaker.publish("saca_la_lengua")

    elif action == "gj1":
        pubEmotions.publish("happy")
        pubSpeaker.publish("muy_bien")
    elif action == "gj2":
        pubEmotions.publish("happy")
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A1',
    }
    return render_template(template, **templateData)

###########################################
################### Act 2 #################
###########################################

@app.route("/Activities/A2/<action>")
def actionL1_A2(action):
    template = 'Act2_cuenJose.html'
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A2',
    }
    return render_template(template, **templateData)

#############################################################################
############################# Act2 History 1 ###########################
#############################################################################
@app.route("/Activities/A2/history1/<action>")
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A2 History 1',
    }
    return render_template(template, **templateData)

#############################################################################
############################# Act 2 History 2 ###########################
#############################################################################
@app.route("/Activities/A2/history2/<action>")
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A2 History 2',
    }
    return render_template(template, **templateData)

###############################################
################ Act2 History 4 ###############
###############################################
@app.route("/Activities/A2/history4/<action>")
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A3 History 4',
    }
    return render_template(template, **templateData)

################################################
################ Act 2 History 5 ###############
################################################
@app.route("/Activities/A2/history5/<action>")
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A2 History 5',
    }
    return render_template(template, **templateData)

############################################
################## Act 3 ###################
############################################
@app.route("/Act/A3/<action>")
def actionL2_A2(action):
    template = 'Act3_bailar.html'
    if action == "explain":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Sigue_indicaciones_cancion")
    elif action == "dance1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Baila_conmigo")
    elif action == "dance":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Vamos_a_bailar")


    elif action == "round1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("musica1")
    elif action == "round2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("musica2")
    elif action == "round3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("musica3")
    elif action == "song1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Pista_pop")
    elif action == "song2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Pista_electronica")
    elif action == "song3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pista_mapale")
    elif action == "song4":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pista_de_salsa")
    elif action == "song5":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pista_de_merengue")
    elif action == "song6":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Pista_Reggaeton_1")
    elif action == "song8":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Pista_aerobicos")
    elif action == "song13":
        pubEmotions.publish("talk")
        pubSpeaker.publish("Pista_Cumbia")
    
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A3',
    }
    return render_template(template, **templateData)
    
    
############################################
################## Act 4 ###################
############################################
@app.route("/Activities/A4/<action>")
def actionL2_A4(action):
    template = 'Act4_cantar.html'
    elif action == "explain2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("canta_conmigo")


    elif action == "song1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("canta1")
    elif action == "song2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("canta2")
    elif action == "song3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("canta3")
        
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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A4',
    }
    return render_template(template, **templateData)
    
    
    
    
############################################
################## Act 5 ###################
############################################
@app.route("/Activities/A5/<action>")
def actionL2_A5(action):
    template = 'Act5_cuenNarra.html'
    if action == "explain":
        pubEmotions.publish("talk")
        pubSpeaker.publish("explicacion_nv4_a")

    elif action == "story1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("story1")

    elif action == "question1_1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story1_1")
    elif action == "question2_1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story1_2")
    elif action == "question3_1":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story1_3")
    
    elif action == "story2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("story2")

    elif action == "question1_2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story2_1")
    elif action == "question2_2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story2_2")
    elif action == "question3_2":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story2_3")
        
    elif action == "story3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("story3")

    elif action == "question1_3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story3_1")
    elif action == "question2_3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story3_2")
    elif action == "question3_3":
        pubEmotions.publish("talk")
        pubSpeaker.publish("pregunta_story3_3")
        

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
        pubSpeaker.publish("te_felicito")
    elif action == "gj3":
        pubEmotions.publish("happy")
        pubSpeaker.publish("que_bien")
    elif action == "gj4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_lograste")
    elif action == "gj5":
        pubEmotions.publish("happy")
        pubSpeaker.publish("lo_hiciste_bien")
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
        pubSpeaker.publish("intenta_otra_vez")
    elif action == "nt2":
        pubEmotions.publish("sad")
        pubSpeaker.publish("estuvo_cerca")
    elif action == "nt3":
        pubEmotions.publish("sad")
        pubSpeaker.publish("casi_lo_logras")
    elif action == "nt4":
        pubEmotions.publish("happy")
        pubSpeaker.publish("sigue_asi")
    elif action=="nt7":
        pubEmotions.publish("sad")
        pubSpeaker.publish("no_te_escucho")
    elif action=="nt9":
        pubEmotions.publish("sad")
        pubSpeaker.publish("con gusto")
    elif action=="nt10":
        pubEmotions.publish("sad")
        pubSpeaker.publish("sientate")
    elif action=="nt11":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ven")
    elif action=="nt12":
        pubEmotions.publish("sad")
        pubSpeaker.publish("ponme_atencion")
    elif action == "me_duele":
        pubSpeaker.publish("Me_duele")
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
    elif action=="t4":
        pubSpeaker.publish("mirame")
    elif action=="t5":
        pubSpeaker.publish("No_grites")
    elif action=="t6":
        pubSpeaker.publish("No_llores")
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
        'title' : 'A5',
    }
    return render_template(template, **templateData)
    
    
##############################################
################ Action_Hug ###############
##############################################
@app.route("/Activities/hug/<action>")
def Hug(action):
    template = "ActivitiesHug.html"
    if action == "sayHug":        #Abrazos
        pubEmotions.publish("talk")
        pubSpeaker.publish("Dame_un_abrazo")
    elif action == "hugOpen":
        pubMovements.publish("hugOpen1")
    elif action == "hugClose":
        pubMovements.publish("hugClose")
    elif action == "hugEnd":
        pubMovements.publish("neutral")
    elif action == "thanks":
        pubEmotions.publish("happy")
        pubSpeaker.publish("Gracias")


    templateData = {
        'title' : 'Abrazos',
    }
    return render_template(template, **templateData)


if __name__ == "__main__":
   app.run(host='0.0.0.0', port=5000, debug=True)
